# Old Perils, New Numbers

**The EU's natural catastrophe factors for insurers, before and after 30 January 2027**

<p><img src="docs/images/cover.png" width="100%" alt="Seven more countries get a flood factor. Map of Europe: Ireland, Luxembourg, Norway, Sweden, Finland, Denmark and the Netherlands in gold, with their factors from 0.17% to 0.035%. In grey, the 14 countries that already had one."></p>

**From 30 January 2027, the EU's standard formula for insurers counts flood in seven more countries. In all, 24 of 78 factors change.** A factor is an input, not a capital charge, and a low factor does not mean a low hazard.

New EU rules on how much capital insurers need for natural disasters apply from 30 January 2027. This project compares every old and new country factor, taken from the law itself. The factors cover five perils, the insurers' word for causes of loss: windstorm, earthquake, flood, hail and subsidence.

A factor is the 1-in-200-year loss as a share of the sum insured in a country. It is part of the Solvency II standard formula, which insurers use if they have no approved internal model.

![Of the EU's 78 natural catastrophe factors, 24 change. Flood: 10 of 21. Hail: 6 of 12. Windstorm: 5 of 23. Subsidence: 2 of 2. Earthquake: 1 of 20.](docs/overview.png)

## Findings

**Almost a third of the factors change.** Of 78 factors, 24 change on 30 January 2027.

| Peril | New | Up | Down | Unchanged |
|---|---|---|---|---|
| Windstorm | 0 | 4 | 1 | 18 |
| Earthquake | 0 | 0 | 1 | 19 |
| Flood | 7 | 1 | 2 | 11 |
| Hail | 1 | 5 | 0 | 6 |
| Subsidence | 1 | 1 | 0 | 0 |
| Total | 9 | 11 | 4 | 54 |

Flood is new in Ireland, Luxembourg, Norway, Sweden, Finland, Denmark and the Netherlands.

**The lowest flood factor is Dutch, and it excludes primary dike failure.** It is 0.035%, the lowest of 21. Dutch insurers do not cover property against the failure of a primary dike, so owners retain that risk. See [what the Dutch flood factor leaves out](docs/dutch-flood.md).

**Romania's flood factor falls from 0.30% to 0.13%.** The new factor leaves out what the national pool for compulsory home insurance carries. The old one did not.

**For motor, the hail input at least doubles** in every country that already had a factor. The law counts motor sums insured 10 times from 30 January 2027, and 5 times before.

**In percentage points, windstorm in the French Caribbean rises most.** Saint Martin goes from 5.16% to 10%, Guadeloupe from 2.74% to 6% and Martinique from 3.19% to 5%. Relative to the old factor, hail in Luxembourg rises most, from 0.03% to 0.10%.

This project does not claim that a low factor means a low hazard. A factor only counts insured risk.

## What is in this folder

| File | What it is |
|---|---|
| [solvency2-natcat-factors.xlsx](solvency2-natcat-factors.xlsx) | The workbook: a summary, one sheet for each peril, and notes. Changes and euro amounts are live formulas |
| [data/factors.csv](data/factors.csv) | All 78 old and new factors, each with its place in the law |
| [data/motor_multipliers.csv](data/motor_multipliers.csv) | How many times the law counts motor sums insured, for hail and flood |
| [docs/dutch-flood.md](docs/dutch-flood.md) | What the Dutch flood factor leaves out, and why |
| [docs/check-sheet.md](docs/check-sheet.md) | Links to the law, to look up any number |
| [SOURCES.md](SOURCES.md) | Sources, terms of use, and what was not compared |

## Limits

- A factor is not a capital charge. The law adds zone weights, correlations between zones and countries, event scenarios and reinsurance. The euro amounts are per EUR 1 million of sum insured, before all of that, for a portfolio spread like the whole country.
- This covers the standard formula only. Insurers with an approved internal model calculate this differently.
- Climate change is one of several reasons for the changes. The law also names new data and models (recital 56 of Regulation 2026/269).
- The old and new factors do not always count the same things. Romania's new factors leave out what the national catastrophe pool for homes covers.
- A peril can include more than its name says. The old rules did not define the perils. From 30 January 2027, Article 120(1a) does ([Regulation 2026/269, Article 1(30)](https://eur-lex.europa.eu/eli/reg_del/2026/269/oj)): hail includes tornadoes and lightning, and storm surge counts under windstorm where it is material, not under flood.
- The UK sets its own rules. The EU table only has a factor for risks located there.

## How the numbers were checked

A script read all 78 factors from two official versions of the law and found no differences with the data file. The two old motor multipliers are pictures in the law, so they were read by eye. No person has compared every row by hand.

```
python3 scripts/read_law.py                    # compare with the law, needs internet
python3 scripts/read_law.py --consolidated     # compare with the EU's consolidated texts
python3 -m unittest discover -s tests          # run the tests, needs Python 3.10 or newer
```

The workbook is built with `scripts/build_workbook.py`. It needs one package, listed in `requirements.txt` with its hash.

## Credits

Source: Commission Delegated Regulations (EU) 2015/35, (EU) 2019/981 and (EU) 2026/269, © European Union, https://eur-lex.europa.eu. Only the Official Journal is legally binding.

Source: EIOPA - European Insurance and Occupational Pensions Authority, https://eiopa.europa.eu/

Source: EIOPA and ECB, Towards a European system for natural catastrophe risk management, December 2024

**Use of AI:** Claude, an AI model, wrote the code and the first drafts of the texts, and read the two pictures in the law. The author chose the question and set the rules for data and sources.

## Licence

Code and compiled tables: [MIT](LICENSE). The sources keep their own terms, listed in [SOURCES.md](SOURCES.md).
