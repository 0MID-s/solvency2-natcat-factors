"""Build solvency2-natcat-factors.xlsx from the two data files.

.venv/bin/python scripts/build_workbook.py

Only the numbers from the law and the texts are fixed. Everything else is a live formula. Each
formula is stored with its result, so that a preview without a calculator shows numbers too.
"""
import csv
from datetime import datetime
from decimal import Decimal
from pathlib import Path

import xlsxwriter

ROOT = Path(__file__).resolve().parent.parent
PERILS = ("Windstorm", "Earthquake", "Flood", "Hail", "Subsidence")
FIRST = 7  # the first row with a country on each peril sheet
LIMIT = "per EUR 1 million of sum insured, before zone weights and diversification, for a portfolio spread like the whole country"

# The calculated columns: heading, formula (# stands for the row) and format
CHANGE = [("Change", '=IF(COUNT(D#)=0,"missing",IF(C#="not listed","new",IF(COUNT(C#)=0,"missing",'
           'IF(D#>C#,"up",IF(D#<C#,"down","unchanged")))))', "middle")]
PROPERTY = [("Old, EUR", '=IF(E#="missing",E#,IF(E#="new",0,C#*1000000))', "euro"),
            ("New, EUR", '=IF(E#="missing",E#,D#*1000000)', "euro"),
            ("Change, EUR", '=IF(E#="missing",E#,G#-F#)', "change"),
            ("Change, %", '=IF(OR(E#="new",E#="missing"),E#,D#/C#-1)', "percent")]
MOTOR = [("Old, EUR", '=IF(E#="missing",E#,F#*C$4)', "euro"),
         ("New, EUR", '=IF(E#="missing",E#,G#*D$4)', "euro"),
         ("Change, EUR", '=IF(E#="missing",E#,K#-J#)', "change"),
         ("Change, %", '=IF(OR(E#="new",E#="missing"),E#,K#/J#-1)', "percent")]

NOTES = """What this is|The old and new natural catastrophe factors in the EU's standard formula for insurers. The new ones apply from 30 January 2027.
Factor|The 1-in-200-year loss as a share of the sum insured in that country.
Not a charge|A factor is one input. The law adds zone weights, correlations between zones and countries, event scenarios and reinsurance. No amount here is an insurer's capital requirement.
Standard formula only|Insurers with an approved internal model calculate this in their own way.
Not listed, new|The old law had no factor for that country, so there is no change in per cent.
Country|A factor applies to the sums insured in that country, wherever in the EU the insurer is based. The codes are the law's own.
United Kingdom|The EU table has a factor for risks in the UK. The UK sets its own rules for its insurers.
Motor|For hail and flood, the law counts motor sums insured more than once. For hail this goes from 5 to 10 times, so the hail input for motor at least doubles where a factor existed.
Colours|Blue numbers come from the law. Black numbers are formulas.
Checked|A script compared every factor with two official versions of the law. The two old motor multipliers are pictures in the law and were read by eye.
Source|Commission Delegated Regulations (EU) 2015/35, (EU) 2019/981 and (EU) 2026/269, © European Union, https://eur-lex.europa.eu"""


def read(name):
    with (ROOT / "data" / name).open(encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def factor(number, source):
    """A share such as 0.0012, "not listed", or "missing" for a number that could not be found."""
    return float(Decimal(number) / 100) if number else "not listed" if source.endswith("not listed") else "missing"


def results(old, new, times):
    """The stored result of each formula, in the order of the columns."""
    if "missing" in (old, new):
        return ["missing"] * 9
    is_new = old == "not listed"
    found = ["new" if is_new else "up" if new > old else "down" if new < old else "unchanged"]
    for count_old, count_new in ((1, 1), times):  # property, then motor
        before, after = (0 if is_new else old) * 1000000 * count_old, new * 1000000 * count_new
        found += [before, after, after - before, "new" if is_new else after / before - 1]
    return found


def heading(sheet, row, words):
    for column, word in enumerate(words):
        sheet.write(row - 1, column, word, style["center" if word == "Change" else "left" if word in LEFT else "right"])


def peril_sheet(peril, rows, motor):
    """Write one peril. Return its countries for the ranking: peril, row, country, old, new and results."""
    sheet, countries = sheets[peril], []
    sheet.write("A1", f"{peril}: old and new factors", style["title"])
    sheet.write("A2", f"Euro columns: {LIMIT}.", style["text"])
    if peril == "Hail":
        sheet.write("A3", "For motor, hail rises in every country, also where the factor is unchanged, because the law counts motor sums insured 10 times instead of 5.", style["text"])
    sheet.write("F5", "Property", style["bold"])
    times = [float(motor[key]) for key in ("old_multiplier", "new_multiplier")] if motor else (1, 1)
    if motor:
        sheet.write("J5", "Motor", style["bold"])
        sheet.write("A4", "Motor multiplier", style["bold"])
        sheet.write_row("C4", times, style["times"])
    columns = CHANGE + PROPERTY + (MOTOR if motor else [])
    heading(sheet, FIRST - 1, ["Code", "Country", "Old factor", "New factor", *(c[0] for c in columns), "Old source", "New source", "Checked"])
    for r, row in enumerate(rows, FIRST):
        old, new = factor(row["old_factor_pct"], row["old_source"]), factor(row["new_factor_pct"], row["new_source"])
        sheet.write_row(r - 1, 0, [row["code"], row["country"]], style["text"])
        sheet.write_row(r - 1, 2, [old, new], style["law"])
        found = results(old, new, times)
        for column, ((_, formula, look), value) in enumerate(zip(columns, found), 4):
            sheet.write_formula(r - 1, column, formula.replace("#", str(r)), style[look], value)
        sheet.write_row(r - 1, 4 + len(columns), [row["old_source"], row["new_source"], row["checked"]], style["text"])
        countries.append((peril, r, row["country"], old, new, found))
    sheet.conditional_format(f"E{FIRST}:I{r}", {"type": "formula", "criteria": f'=$E{FIRST}="unchanged"', "format": style["grey"]})
    sheet.set_column("A:A", 7)
    sheet.set_column("B:B", 18)
    sheet.set_column(2, 3 + len(columns), 12)
    sheet.set_column(4 + len(columns), 5 + len(columns), 47)
    sheet.freeze_panes(FIRST - 1, 2)
    return countries


def ranking_sheet(countries):
    """List all factors on one sheet, so that the summary can rank them."""
    sheet = sheets["Ranking"]
    sheet.write("A1", "Helper for the Summary sheet", style["title"])
    sheet.write("A2", "The key is the change in euros, less a tiny amount for each row, so that no two are equal.", style["text"])
    heading(sheet, 3, ["Key", *RANKED])
    for r, (peril, row, country, old, new, found) in enumerate(countries, 4):
        sheet.write_formula(f"A{r}", f'=IF(ISNUMBER(F{r}),F{r}-ROW()/1000000,"")', style["text"], "" if found[3] == "missing" else found[3] - r / 1000000)
        sheet.write(f"B{r}", peril, style["text"])
        for column, source, look, value in zip("CDEFG", "BCDHI", ("text", "factor", "factor", "change", "percent"), (country, old, new, found[3], found[4])):
            sheet.write_formula(f"{column}{r}", f"={peril}!{source}{row}", style[look], value)
    sheet.set_column("A:G", 14)


def summary_sheet(countries):
    sheet, last = sheets["Summary"], 3 + len(countries)
    sheet.write("A1", "Old Perils, New Numbers", style["title"])
    sheet.write("A2", "Old and new natural catastrophe factors in the EU's standard formula for insurers. The new ones apply from 30 January 2027.", style["text"])
    sheet.write("A4", "How many factors change", style["bold"])
    kinds = ("New", "Up", "Down", "Unchanged", "Missing")
    heading(sheet, 5, ["Peril", *kinds, "Total"])
    for r, peril in enumerate((*PERILS, "Total"), 6):
        look = style["total" if peril == "Total" else "count"]
        rows = [(c[1], c[5][0]) for c in countries if peril in (c[0], "Total")]
        sheet.write(f"A{r}", peril, look)
        for column, kind in zip("BCDEF", kinds):
            formula = f"=SUM({column}6:{column}10)" if peril == "Total" else f"=COUNTIF({peril}!$E${FIRST}:$E${rows[-1][0]},{column}$5)"
            sheet.write_formula(f"{column}{r}", formula, look, sum(k == kind.lower() for _, k in rows))
        sheet.write_formula(f"G{r}", f"=SUM(B{r}:F{r})", look, len(rows))

    changed = sorted((c for c in countries if c[5][3] not in ("missing", 0)), key=lambda c: -c[5][3])
    r = 13
    for title, sign, pick, chosen in (("Rises, largest first", ">0", "LARGE", [c for c in changed if c[5][3] > 0]),
                                      ("Falls, largest first", "<0", "SMALL", [c for c in changed[::-1] if c[5][3] < 0])):
        sheet.write(f"A{r}", title, style["bold"])
        sheet.write(f"A{r + 1}", f"Property, {LIMIT}.", style["text"])
        heading(sheet, r + 2, ["Rank", *RANKED])
        r += 3
        for rank, (peril, _, country, old, new, found) in enumerate(chosen, 1):
            sheet.write(f"A{r}", rank, style["text"])
            for column, look, value in zip("BCDEFG", ("text", "text", "factor", "factor", "change", "percent"), (peril, country, old, new, found[3], found[4])):
                sheet.write_formula(f"{column}{r}", f'=IF($A{r}>COUNTIF(Ranking!$F$4:$F${last},"{sign}"),"",INDEX(Ranking!{column}$4:{column}${last},'
                                    f'MATCH({pick}(Ranking!$A$4:$A${last},$A{r}),Ranking!$A$4:$A${last},0)))', style[look], value)
            r += 1
        r += 1
    sheet.write(f"A{r}", "Motor is not ranked here. For motor, hail rises in every country: see the Hail sheet.", style["text"])
    sheet.set_column("A:G", 14)


RANKED = ["Peril", "Country", "Old factor", "New factor", "Change, EUR", "Change, %"]
LEFT = ("Code", "Country", "Old source", "New source", "Checked", "Peril", "Rank", "Key")
book = xlsxwriter.Workbook(str(ROOT / "solvency2-natcat-factors.xlsx"))
book.set_properties({"title": "Old Perils, New Numbers", "created": datetime(2026, 12, 29)})
HEAD = {"bold": True, "bg_color": "#f5f2ec", "bottom": 1}
style = {name: book.add_format({"font_name": "Arial", "font_size": 10, **extra}) for name, extra in {
    "text": {"align": "left"}, "bold": {"bold": True}, "title": {"font_name": "Georgia", "font_size": 16, "bold": True},
    "left": HEAD, "right": {**HEAD, "align": "right"}, "center": {**HEAD, "align": "center"}, "middle": {"align": "center"}, "wrap": {"text_wrap": True, "valign": "top"}, "total": {"bold": True, "top": 1}, "count": {},
    "law": {"font_color": "#0000ff", "num_format": "0.00#%", "align": "right"}, "times": {"font_color": "#0000ff", "align": "right"},
    "factor": {"num_format": "0.00#%", "align": "right"}, "euro": {"num_format": "#,##0", "align": "right"},
    "change": {"num_format": "+#,##0;-#,##0;0", "align": "right"}, "percent": {"num_format": "+0%;-0%;0%", "align": "right"}}.items()}
style["grey"] = book.add_format({"font_color": "#7a858f"})
sheets = {name: book.add_worksheet(name) for name in ("Summary", *PERILS, "Ranking", "Notes")}
for sheet in sheets.values():
    sheet.hide_gridlines(2)
    sheet.set_landscape()
    sheet.set_paper(9)  # A4
    sheet.fit_to_pages(1, 0)

factors, multipliers = read("factors.csv"), {row["peril"]: row for row in read("motor_multipliers.csv")}
everything = []
for peril in PERILS:
    everything += peril_sheet(peril, [row for row in factors if row["peril"] == peril.lower()], multipliers.get(peril.lower()))
ranking_sheet(everything)
summary_sheet(everything)
for row, line in enumerate(NOTES.splitlines()):
    sheets["Notes"].write_row(row, 0, line.split("|"), style["wrap"])
sheets["Notes"].set_column("A:A", 24)
sheets["Notes"].set_column("B:B", 100)
book.close()
print("Wrote solvency2-natcat-factors.xlsx")
