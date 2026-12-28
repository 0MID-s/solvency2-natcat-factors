"""Check the data files against numbers that were typed separately. Needs no network.

python3 -m unittest discover -s tests
"""
import csv
import unittest
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# Each entry is: code, old factor, new factor, in per cent. "none" means that the old law
# did not list the region.

# The 24 changes found in a first check, before the law itself was read
CHANGES = {
    "windstorm": "PL 0.04 0.03, IS 0.03 0.06, GU 2.74 6, MA 3.19 5, SM 5.16 10",
    "earthquake": "RO 1.70 1.00",
    "flood": """NL none 0.035, IE none 0.17, LU none 0.13, NO none 0.05, SE none 0.045,
        FI none 0.04, DK none 0.04, BE 0.10 0.12, CZ 0.30 0.25, RO 0.30 0.13""",
    "hail": "FR 0.01 0.02, DE 0.02 0.03, NL 0.02 0.03, BE 0.03 0.035, LU 0.03 0.10, PL none 0.02",
    "subsidence": "FR 0.05 0.06, BE none 0.02",
}

# All 78 pairs, in the order of the tables in the 2026 act
ALL = {
    "windstorm": """AT 0.06 0.06, BE 0.16 0.16, CZ 0.04 0.04, CH 0.09 0.09, DK 0.25 0.25,
        FI 0.04 0.04, FR 0.12 0.12, DE 0.07 0.07, HU 0.02 0.02, IS 0.03 0.06, IE 0.22 0.22,
        LU 0.12 0.12, NL 0.18 0.18, NO 0.08 0.08, PL 0.04 0.03, SI 0.04 0.04, ES 0.01 0.01,
        SE 0.085 0.085, UK 0.17 0.17, GU 2.74 6.00, MA 3.19 5.00, SM 5.16 10.00, RE 2.50 2.50""",
    "earthquake": """AT 0.10 0.10, BE 0.02 0.02, BG 1.60 1.60, CR 1.60 1.60, CY 2.12 2.12,
        CZ 0.10 0.10, CH 0.25 0.25, FR 0.06 0.06, DE 0.10 0.10, HE 1.75 1.75, HU 0.20 0.20,
        IT 0.77 0.77, MT 1.00 1.00, PT 1.20 1.20, RO 1.70 1.00, SK 0.16 0.16, SI 1.00 1.00,
        GU 4.09 4.09, MA 4.71 4.71, SM 5.00 5.00""",
    "flood": """AT 0.13 0.13, BE 0.10 0.12, BG 0.15 0.15, CZ 0.30 0.25, CH 0.30 0.30,
        DE 0.20 0.20, FR 0.12 0.12, HU 0.25 0.25, IT 0.15 0.15, PL 0.16 0.16, RO 0.30 0.13,
        SI 0.30 0.30, SK 0.35 0.35, UK 0.12 0.12, LU none 0.13, IE none 0.17, NL none 0.035,
        NO none 0.05, SE none 0.045, FI none 0.04, DK none 0.04""",
    "hail": """AT 0.08 0.08, BE 0.03 0.035, CZ 0.045 0.045, CH 0.06 0.06, FR 0.01 0.02,
        DE 0.02 0.03, IT 0.05 0.05, LU 0.03 0.10, NL 0.02 0.03, ES 0.01 0.01, SI 0.08 0.08,
        PL none 0.02""",
    "subsidence": "FR 0.05 0.06, BE none 0.02",
}

# Where the factors of each peril stand in the old act and in the new act
PLACES = {
    "windstorm": ("Annex III", "Annex II"),
    "earthquake": ("Annex IV", "Annex III"),
    "flood": ("Annex V", "Annex IV"),
    "hail": ("Annex VI", "Annex V"),
    "subsidence": ("Article 1(27)", "Annex VI"),
}


def read(name):
    with (ROOT / "data" / name).open(encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def number(text):
    return Decimal(text) if text not in ("", "none") else None


def typed(table):
    """Turn the text above into a list like [("flood", "NL", None, Decimal("0.035")), ...]."""
    entries = [(peril, *entry.split()) for peril in table for entry in table[peril].split(",")]
    return [(peril, code, number(old), number(new)) for peril, code, old, new in entries]


def pairs(rows):
    return [(row["peril"], row["code"], number(row["old_factor_pct"]), number(row["new_factor_pct"]))
            for row in rows]


def sections():
    """Split the check sheet at its headings, for example {"Flood": "...", "Hail": "..."}."""
    sheet = (ROOT / "docs" / "check-sheet.md").read_text(encoding="utf-8")
    return dict(part.split("\n", 1) for part in sheet.split("\n## ")[1:])


def table(text):
    """Return the rows of the table in one section, without its header and its tick column."""
    lines = [line.split("|")[1:-2] for line in text.splitlines() if line.startswith("| ")]
    return [tuple(cell.strip() for cell in cells) for cells in lines[1:]]


class FactorTests(unittest.TestCase):
    def setUp(self):
        self.rows = read("factors.csv")
        self.cars = read("car_multipliers.csv")

    def test_the_changes_are_the_known_ones_and_no_others(self):
        changed = [pair for pair in pairs(self.rows) if pair[2] != pair[3]]
        self.assertCountEqual(changed, typed(CHANGES))

    def test_all_pairs_match_in_the_order_of_the_law(self):
        self.assertEqual(pairs(self.rows), typed(ALL))

    def test_counts(self):
        found = pairs(self.rows)
        self.assertEqual([sum(pair[0] == peril for pair in found) for peril in PLACES],
                         [23, 20, 21, 12, 2])
        listed = [(old, new) for peril, code, old, new in found if old is not None]
        self.assertEqual(len(found) - len(listed), 9)
        self.assertEqual(sum(new > old for old, new in listed), 11)
        self.assertEqual(sum(new < old for old, new in listed), 4)
        self.assertEqual(sum(new == old for old, new in listed), 54)

    def test_any_single_altered_factor_is_noticed(self):
        tried = 0
        for row in self.rows:
            for column in ("old_factor_pct", "new_factor_pct"):
                original = row[column]
                row[column] = str((number(original) or 0) + Decimal("0.001"))
                self.assertNotEqual(pairs(self.rows), typed(ALL))
                row[column] = original
                tried += 1
        self.assertEqual(tried, 156)

    def test_every_row_is_complete(self):
        self.assertEqual(len({(row["peril"], row["code"]) for row in self.rows}), 78)
        for row in self.rows:
            old_place, new_place = PLACES[row["peril"]]
            ending = "" if row["old_factor_pct"] else ": not listed"
            self.assertEqual(row["old_source"], f"Regulation (EU) 2019/981 {old_place}{ending}")
            self.assertEqual(row["new_source"], f"Regulation (EU) 2026/269 {new_place}")
            self.assertTrue(row["country"])
            self.assertIn(row["checked"], ("yes", "no"))

    def test_car_multipliers(self):
        found = [tuple(row.values()) for row in self.cars]
        self.assertEqual([row[:5] for row in found], [
            ("hail", "5", "10", "Regulation (EU) 2015/35 Article 124(7)", "Regulation (EU) 2026/269 Article 1(32)"),
            ("flood", "1.5", "1.5", "Regulation (EU) 2015/35 Article 123(7)", "Regulation (EU) 2026/269 Article 1(31)"),
        ])
        self.assertTrue(all(row[5] in ("yes", "no") for row in found))

    def test_check_sheet_shows_the_same_numbers(self):
        shown = [(peril, *row) for peril in PLACES for row in table(sections()[peril.capitalize()])]
        self.assertEqual(shown, [(row["peril"], row["code"], row["country"], row["old_factor_pct"] or "not listed",
                                  row["new_factor_pct"]) for row in self.rows])
        self.assertEqual(table(sections()["Car multipliers"]),
                         [(row["peril"], row["old_multiplier"], row["new_multiplier"]) for row in self.cars])

    def test_each_command_in_the_check_sheet_marks_only_its_own_table(self):
        found = [(title, line) for title, text in sections().items()
                 for line in text.splitlines() if line.startswith("sed ")]
        expected = [(peril.capitalize(), f"sed -i '' '/^{peril},/s/,no$/,yes/' data/factors.csv") for peril in PLACES]
        expected.append(("Car multipliers", "sed -i '' 's/,no$/,yes/' data/car_multipliers.csv"))
        self.assertEqual(found, expected)
