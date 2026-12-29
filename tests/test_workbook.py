"""Check the workbook against the data files. Needs no network and no extra package.

python3 -m unittest discover -s tests
"""
import csv
import unittest
import zipfile
from collections import Counter
from decimal import Decimal
from pathlib import Path
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parent.parent
MAIN = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
PERILS = ("Windstorm", "Earthquake", "Flood", "Hail", "Subsidence")
KINDS = ("new", "up", "down", "unchanged", "missing")


def read(name):
    with (ROOT / "data" / name).open(encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def read_workbook():
    """Return the formula and the value of each cell, for example {"Flood": {"E7": ("IF(...)", "unchanged")}}."""
    with zipfile.ZipFile(ROOT / "solvency2-natcat-factors.xlsx") as file:
        def tree(name):
            return ElementTree.fromstring(file.read("xl/" + name))
        texts = ["".join(text.itertext()) for text in tree("sharedStrings.xml")]
        names = [sheet.get("name") for sheet in tree("workbook.xml").iter(MAIN + "sheet")]
        sheets = {}
        for number, name in enumerate(names, 1):
            sheets[name] = {}
            for cell in tree(f"worksheets/sheet{number}.xml").iter(MAIN + "c"):
                value, kind = cell.findtext(MAIN + "v"), cell.get("t")
                value = texts[int(value)] if kind == "s" else value if kind == "str" else float(value)
                sheets[name][cell.get("r")] = (cell.findtext(MAIN + "f"), value)
        return sheets


def expected(row, times=(1, 1)):
    """Old, new and change in euros per EUR 1 million of sum insured, and the change in per cent, from the data file."""
    old, new = (Decimal(row[key] or 0) * 10000 * Decimal(count) for key, count in zip(("old_factor_pct", "new_factor_pct"), times))
    return [float(old), float(new), float(new - old), float(new / old - 1) if old else "new"]


def kind(row):
    old, new = row["old_factor_pct"], row["new_factor_pct"]
    return "new" if not old else "up" if Decimal(new) > Decimal(old) else "down" if Decimal(new) < Decimal(old) else "unchanged"


class WorkbookTests(unittest.TestCase):
    def setUp(self):
        self.book = read_workbook()
        self.rows = {peril: [row for row in read("factors.csv") if row["peril"] == peril.lower()] for peril in PERILS}
        self.motor = {row["peril"].capitalize(): (row["old_multiplier"], row["new_multiplier"]) for row in read("motor_multipliers.csv")}

    def same(self, found, wanted):
        for one, other in zip(found, wanted, strict=True):
            self.assertAlmostEqual(one, other, places=6) if isinstance(other, float) else self.assertEqual(one, other)

    def test_every_country_has_the_right_numbers(self):
        for peril, rows in self.rows.items():
            sheet = self.book[peril]
            for r, row in enumerate(rows, 7):
                old = float(row["old_factor_pct"]) / 100 if row["old_factor_pct"] else "not listed"
                wanted = [row["code"], row["country"], old, float(row["new_factor_pct"]) / 100, kind(row), *expected(row)]
                self.same([sheet[f"{column}{r}"][1] for column in "ABCDEFGHI"], wanted)
                if peril in self.motor:
                    self.same([sheet[f"{column}{r}"][1] for column in "JKLM"], expected(row, self.motor[peril]))
            self.assertNotIn(f"A{r + 1}", sheet)

    def test_everything_calculated_is_a_live_formula(self):
        places = [(peril, f"{column}{r}") for peril in PERILS for r in range(7, 7 + len(self.rows[peril]))
                  for column in ("EFGHIJKLM" if peril in self.motor else "EFGHI")]
        places += [("Summary", f"{column}{r}") for r in (*range(6, 12), *range(16, 36), *range(40, 44)) for column in "BCDEFG"]
        places += [("Ranking", f"{column}{r}") for r in range(4, 82) for column in "ACDEFG"]
        for sheet, cell in places:
            self.assertTrue(self.book[sheet][cell][0], f"{sheet} {cell} is not a formula")
        self.assertEqual(sum(1 for sheet in self.book.values() for formula, _ in sheet.values() if formula), len(places))

    def test_summary_counts(self):
        for r, rows in enumerate([*self.rows.values(), sum(self.rows.values(), [])], 6):
            count = Counter(kind(row) for row in rows)
            self.assertEqual([self.book["Summary"][f"{column}{r}"][1] for column in "BCDEFG"], [*(count[k] for k in KINDS), len(rows)])

    def test_summary_ranking(self):
        changes = [(peril, row["country"], expected(row)[2]) for peril in PERILS for row in self.rows[peril]]
        rises = sorted((c for c in changes if c[2] > 0), key=lambda c: -c[2])
        falls = sorted((c for c in changes if c[2] < 0), key=lambda c: c[2])
        for first, wanted in ((16, rises), (40, falls)):
            for r, change in enumerate(wanted, first):
                self.same([self.book["Summary"][f"{column}{r}"][1] for column in "BCF"], change)
        self.assertEqual((len(rises), len(falls)), (20, 4))

    def test_limits_are_next_to_the_euro_columns(self):
        limit = "per EUR 1 million of sum insured, before zone weights and diversification, for a portfolio spread like the whole country"
        for name, cells in [(peril, ["A2"]) for peril in PERILS] + [("Summary", ["A14", "A38"])]:
            for cell in cells:
                self.assertIn(limit, self.book[name][cell][1])

    def test_no_errors(self):
        values = [value for sheet in self.book.values() for _, value in sheet.values() if isinstance(value, str)]
        self.assertFalse([value for value in values if value.startswith("#")])
