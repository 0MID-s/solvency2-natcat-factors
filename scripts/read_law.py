"""Read the EU's natural catastrophe factors from the law and compare them with data/factors.csv.

python3 scripts/read_law.py                 compare with the two binding acts
python3 scripts/read_law.py --consolidated  compare with the two official consolidated texts
python3 scripts/read_law.py --create        write data/factors.csv from the binding acts, only once
"""
import argparse
import csv
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from decimal import Decimal
from pathlib import Path
from xml.etree import ElementTree

FILE = Path(__file__).resolve().parent.parent / "data" / "factors.csv"

# The EU's own numbers (CELEX) of the text with the old factors and the text with the new ones
ACTS = ("32019R0981", "32026R0269")
CONSOLIDATED = ("02015R0035-20241114", "02015R0035-20270130")

# Where the factors of each peril stand in the old act and in the new act
PLACES = {
    "windstorm": ("Annex III", "Annex II"),
    "earthquake": ("Annex IV", "Annex III"),
    "flood": ("Annex V", "Annex IV"),
    "hail": ("Annex VI", "Annex V"),
    "subsidence": ("Article 1(27)", "Annex VI"),
}

# The law's own abbreviations. CR, GU, HE, MA, SM and UK are not the ISO codes of these places.
COUNTRIES = {
    "AT": "Austria", "BE": "Belgium", "BG": "Bulgaria", "CH": "Switzerland", "CR": "Croatia",
    "CY": "Cyprus", "CZ": "Czechia", "DE": "Germany", "DK": "Denmark", "ES": "Spain",
    "FI": "Finland", "FR": "France", "GU": "Guadeloupe", "HE": "Greece", "HU": "Hungary",
    "IE": "Ireland", "IS": "Iceland", "IT": "Italy", "LU": "Luxembourg", "MA": "Martinique",
    "MT": "Malta", "NL": "Netherlands", "NO": "Norway", "PL": "Poland", "PT": "Portugal",
    "RE": "Réunion", "RO": "Romania", "SE": "Sweden", "SI": "Slovenia", "SK": "Slovakia",
    "SM": "Saint Martin", "UK": "United Kingdom",
}


def curl(*arguments):
    # The system's curl, because Python from python.org has no certificates on a Mac by default
    options = ["--silent", "--show-error", "--fail", "--compressed", "--max-time", "120", "--proto", "=https",
               "--header", "Accept: application/xhtml+xml", "--header", "Accept-Language: eng"]
    return subprocess.run(["curl", *options, *arguments], stdout=subprocess.PIPE, check=True).stdout


def read_page(celex):
    # The Publications Office redirects to an unencrypted http address. The same page exists
    # over https, so ask for the address first and then fetch it safely.
    address = curl("--output", "/dev/null", "--write-out", "%{redirect_url}",
                   "https://publications.europa.eu/resource/celex/" + celex).decode()
    return ElementTree.fromstring(curl(re.sub("^http:", "https:", address)))


def text_of(element):
    return " ".join("".join(element.itertext()).split())


def read_factors(celex):
    """Return the factors in one text, for example {("flood", "NL"): "0.035"}."""
    page = read_page(celex)
    xhtml = "{http://www.w3.org/1999/xhtml}"
    factors = {}
    for table in page.iter(xhtml + "table"):
        header, *rows = [[text_of(cell) for cell in row] for row in table.iter(xhtml + "tr")]
        if not header[0].startswith("Abbreviation of region"):
            continue
        peril = header[-1].split()[0].lower()
        for row in rows:
            if len(row) == 1:  # a footnote under the table
                continue
            code, name, factor = row
            number = re.fullmatch(r"(\d+(,\d+)?) ?%", factor)
            if not number or (peril, code) in factors:
                sys.exit(f"{celex}: cannot use '{factor}' for {peril} {code}")
            factors[peril, code] = number[1].replace(",", ".")

    # The old law has no table for subsidence. It has a formula with one number, a share, for France.
    share = re.search(r"WSI ?\( ?subsidence ?, ?i ?\) ?= ?(\d+,\d+)", text_of(page))
    if share:
        per_cent = Decimal(share[1].replace(",", ".")) * 100
        factors["subsidence", "FR"] = str(per_cent.normalize())

    missing = set(PLACES) - {peril for peril, code in factors}
    if missing:
        sys.exit(f"{celex}: no factors found for {', '.join(sorted(missing))}")
    return factors


def read_law(texts):
    """Pair old and new, for example {("flood", "BE"): ("0.10", "0.12")}. Empty means not listed."""
    with ThreadPoolExecutor() as pool:
        old, new = pool.map(read_factors, texts)
    if set(old) - set(new):
        sys.exit(f"In the old law but not in the new one: {sorted(set(old) - set(new))}")
    print("Read", " and ".join(texts))
    return {key: (old.get(key, ""), new[key]) for key in new}


def create(law):
    with FILE.open("x", encoding="utf-8", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(["peril", "code", "country", "old_factor_pct", "new_factor_pct",
                         "old_source", "new_source", "checked"])
        for (peril, code), (old, new) in law.items():
            old_place, new_place = PLACES[peril]
            old_source = f"Regulation (EU) 2019/981 {old_place}" + ("" if old else ": not listed")
            new_source = f"Regulation (EU) 2026/269 {new_place}"
            writer.writerow([peril, code, COUNTRIES[code], old, new, old_source, new_source, "script"])


def numbers(pair):
    return [Decimal(text) if text else None for text in pair]


def compare(law):
    """Print every difference between the law and the file, and return how many there are."""
    with FILE.open(encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))
    pairs = {(row["peril"], row["code"]): (row["old_factor_pct"], row["new_factor_pct"]) for row in rows}
    differences = 0
    for key in {**law, **pairs}:
        if key not in law or key not in pairs or numbers(law[key]) != numbers(pairs[key]):
            differences += 1
            print(*key, "- in the law:", law.get(key), "- in the file:", pairs.get(key))
    print(f"{len(law)} pairs in the law, {len(rows)} in the file, {differences} differences")
    return differences


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    choice = parser.add_mutually_exclusive_group()
    choice.add_argument("--consolidated", action="store_true")
    choice.add_argument("--create", action="store_true")
    options = parser.parse_args()
    if options.create and FILE.exists():
        sys.exit(f"{FILE} already exists. Nothing was changed.")
    law = read_law(CONSOLIDATED if options.consolidated else ACTS)
    if options.create:
        create(law)
    if compare(law):
        sys.exit(1)


if __name__ == "__main__":
    main()
