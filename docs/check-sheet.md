# Check sheet

With this sheet, a person compares every number in `data/factors.csv` and `data/car_multipliers.csv` with the law. A script has already compared the factors. This check is by hand, because a script can repeat its own mistake.

"Old" is the law that applies until 29 January 2027. "New" is the law that applies from 30 January 2027. All factors are in per cent.

## How to check

1. Above each table are links to the old and the new law. Open one of each.
2. Search each page for the words given (Cmd+F or Ctrl+F). They lead to the table.
3. Compare from top to bottom: the country, the old factor, the new factor. Tick what matches.
4. Where this sheet says "not listed", check that the old law really does not have that country.
5. Check that the numbers stand in the annex or article named above the table.

## Three things that can confuse

- The law writes a decimal comma. `0,13 %` in the law is 0.13 in this sheet.
- The old subsidence factor for France is printed as `0,0005`. That is a share. As a percentage it is 0.05.
- The old flood table lists France before Germany, and Slovakia before Slovenia. The new one has them the other way round. This sheet follows the new one.

## How to record the check

Every row in the two data files ends with `no`, which means "not checked by a person". Under each table is one command for the Terminal on a Mac. Run it from the project folder when every row of that table matches. It changes `no` to `yes` for that table only.

If a row does not match, do not run the command for that table. Write down which row it is.

Only the person who compared the rows runs these commands, never a script or an AI. Do not edit the data files in Excel, which can change the numbers and the separators.

## Windstorm

- Old: Regulation (EU) 2019/981, Annex III. [Short page of the UK government](https://www.legislation.gov.uk/eur/2019/981/annex/III/adopted?view=plain), or the [official act](https://eur-lex.europa.eu/eli/reg_del/2019/981/oj).
- New: Regulation (EU) 2026/269, Annex II. [Official act](https://eur-lex.europa.eu/eli/reg_del/2026/269/oj).
- Search for: "windstorm risk factors".

| Code | Country | Old % | New % | Tick |
|---|---|---|---|---|
| AT | Austria | 0.06 | 0.06 | ☐ |
| BE | Belgium | 0.16 | 0.16 | ☐ |
| CZ | Czechia | 0.04 | 0.04 | ☐ |
| CH | Switzerland | 0.09 | 0.09 | ☐ |
| DK | Denmark | 0.25 | 0.25 | ☐ |
| FI | Finland | 0.04 | 0.04 | ☐ |
| FR | France | 0.12 | 0.12 | ☐ |
| DE | Germany | 0.07 | 0.07 | ☐ |
| HU | Hungary | 0.02 | 0.02 | ☐ |
| IS | Iceland | 0.03 | 0.06 | ☐ |
| IE | Ireland | 0.22 | 0.22 | ☐ |
| LU | Luxembourg | 0.12 | 0.12 | ☐ |
| NL | Netherlands | 0.18 | 0.18 | ☐ |
| NO | Norway | 0.08 | 0.08 | ☐ |
| PL | Poland | 0.04 | 0.03 | ☐ |
| SI | Slovenia | 0.04 | 0.04 | ☐ |
| ES | Spain | 0.01 | 0.01 | ☐ |
| SE | Sweden | 0.085 | 0.085 | ☐ |
| UK | United Kingdom | 0.17 | 0.17 | ☐ |
| GU | Guadeloupe | 2.74 | 6.00 | ☐ |
| MA | Martinique | 3.19 | 5.00 | ☐ |
| SM | Saint Martin | 5.16 | 10.00 | ☐ |
| RE | Réunion | 2.50 | 2.50 | ☐ |

When every row matches, run:

```
sed -i '' '/^windstorm,/s/,no$/,yes/' data/factors.csv
```

## Earthquake

- Old: Regulation (EU) 2019/981, Annex IV. [Short page of the UK government](https://www.legislation.gov.uk/eur/2019/981/annex/IV/adopted?view=plain), or the [official act](https://eur-lex.europa.eu/eli/reg_del/2019/981/oj).
- New: Regulation (EU) 2026/269, Annex III. [Official act](https://eur-lex.europa.eu/eli/reg_del/2026/269/oj).
- Search for: "earthquake risk factors".

| Code | Country | Old % | New % | Tick |
|---|---|---|---|---|
| AT | Austria | 0.10 | 0.10 | ☐ |
| BE | Belgium | 0.02 | 0.02 | ☐ |
| BG | Bulgaria | 1.60 | 1.60 | ☐ |
| CR | Croatia | 1.60 | 1.60 | ☐ |
| CY | Cyprus | 2.12 | 2.12 | ☐ |
| CZ | Czechia | 0.10 | 0.10 | ☐ |
| CH | Switzerland | 0.25 | 0.25 | ☐ |
| FR | France | 0.06 | 0.06 | ☐ |
| DE | Germany | 0.10 | 0.10 | ☐ |
| HE | Greece | 1.75 | 1.75 | ☐ |
| HU | Hungary | 0.20 | 0.20 | ☐ |
| IT | Italy | 0.77 | 0.77 | ☐ |
| MT | Malta | 1.00 | 1.00 | ☐ |
| PT | Portugal | 1.20 | 1.20 | ☐ |
| RO | Romania | 1.70 | 1.00 | ☐ |
| SK | Slovakia | 0.16 | 0.16 | ☐ |
| SI | Slovenia | 1.00 | 1.00 | ☐ |
| GU | Guadeloupe | 4.09 | 4.09 | ☐ |
| MA | Martinique | 4.71 | 4.71 | ☐ |
| SM | Saint Martin | 5.00 | 5.00 | ☐ |

When every row matches, run:

```
sed -i '' '/^earthquake,/s/,no$/,yes/' data/factors.csv
```

## Flood

- Old: Regulation (EU) 2019/981, Annex V. [Short page of the UK government](https://www.legislation.gov.uk/eur/2019/981/annex/V/adopted?view=plain), or the [official act](https://eur-lex.europa.eu/eli/reg_del/2019/981/oj).
- New: Regulation (EU) 2026/269, Annex IV. [Official act](https://eur-lex.europa.eu/eli/reg_del/2026/269/oj).
- Search for: "flood risk factors".

| Code | Country | Old % | New % | Tick |
|---|---|---|---|---|
| AT | Austria | 0.13 | 0.13 | ☐ |
| BE | Belgium | 0.10 | 0.12 | ☐ |
| BG | Bulgaria | 0.15 | 0.15 | ☐ |
| CZ | Czechia | 0.30 | 0.25 | ☐ |
| CH | Switzerland | 0.30 | 0.30 | ☐ |
| DE | Germany | 0.20 | 0.20 | ☐ |
| FR | France | 0.12 | 0.12 | ☐ |
| HU | Hungary | 0.25 | 0.25 | ☐ |
| IT | Italy | 0.15 | 0.15 | ☐ |
| PL | Poland | 0.16 | 0.16 | ☐ |
| RO | Romania | 0.30 | 0.13 | ☐ |
| SI | Slovenia | 0.30 | 0.30 | ☐ |
| SK | Slovakia | 0.35 | 0.35 | ☐ |
| UK | United Kingdom | 0.12 | 0.12 | ☐ |
| LU | Luxembourg | not listed | 0.13 | ☐ |
| IE | Ireland | not listed | 0.17 | ☐ |
| NL | Netherlands | not listed | 0.035 | ☐ |
| NO | Norway | not listed | 0.05 | ☐ |
| SE | Sweden | not listed | 0.045 | ☐ |
| FI | Finland | not listed | 0.04 | ☐ |
| DK | Denmark | not listed | 0.04 | ☐ |

When every row matches, run:

```
sed -i '' '/^flood,/s/,no$/,yes/' data/factors.csv
```

## Hail

- Old: Regulation (EU) 2019/981, Annex VI. [Short page of the UK government](https://www.legislation.gov.uk/eur/2019/981/annex/VI/adopted?view=plain), or the [official act](https://eur-lex.europa.eu/eli/reg_del/2019/981/oj).
- New: Regulation (EU) 2026/269, Annex V. [Official act](https://eur-lex.europa.eu/eli/reg_del/2026/269/oj).
- Search for: "hail risk factors".

| Code | Country | Old % | New % | Tick |
|---|---|---|---|---|
| AT | Austria | 0.08 | 0.08 | ☐ |
| BE | Belgium | 0.03 | 0.035 | ☐ |
| CZ | Czechia | 0.045 | 0.045 | ☐ |
| CH | Switzerland | 0.06 | 0.06 | ☐ |
| FR | France | 0.01 | 0.02 | ☐ |
| DE | Germany | 0.02 | 0.03 | ☐ |
| IT | Italy | 0.05 | 0.05 | ☐ |
| LU | Luxembourg | 0.03 | 0.10 | ☐ |
| NL | Netherlands | 0.02 | 0.03 | ☐ |
| ES | Spain | 0.01 | 0.01 | ☐ |
| SI | Slovenia | 0.08 | 0.08 | ☐ |
| PL | Poland | not listed | 0.02 | ☐ |

When every row matches, run:

```
sed -i '' '/^hail,/s/,no$/,yes/' data/factors.csv
```

## Subsidence

- Old: Regulation (EU) 2019/981, Article 1, point (27). [Page of the UK government](https://www.legislation.gov.uk/eur/2019/981/article/1/adopted?view=plain), or the [official act](https://eur-lex.europa.eu/eli/reg_del/2019/981/oj). Search for: "0,0005". It is a number in a formula, not a table.
- The old rule covers France only. This can be seen in Article 125 of Regulation (EU) 2015/35. [Short page of the UK government](https://www.legislation.gov.uk/eur/2015/35/article/125/adopted?view=plain), or the [official act](https://eur-lex.europa.eu/eli/reg_del/2015/35/oj). Search for: "of France".
- New: Regulation (EU) 2026/269, Annex VI. [Official act](https://eur-lex.europa.eu/eli/reg_del/2026/269/oj). Search for: "subsidence risk factors".

| Code | Country | Old % | New % | Tick |
|---|---|---|---|---|
| FR | France | 0.05 | 0.06 | ☐ |
| BE | Belgium | not listed | 0.02 | ☐ |

When every row matches, run:

```
sed -i '' '/^subsidence,/s/,no$/,yes/' data/factors.csv
```

## Car multipliers

For hail and flood, the law counts the insured value of cars more than once. This table shows how many times.

- Old: Regulation (EU) 2015/35, Article 124(7) for hail and Article 123(7) for flood. Short pages of the UK government: [hail](https://www.legislation.gov.uk/eur/2015/35/article/124/adopted?view=plain) and [flood](https://www.legislation.gov.uk/eur/2015/35/article/123/adopted?view=plain), or the [official act](https://eur-lex.europa.eu/eli/reg_del/2015/35/oj). In paragraph 7 the formula is a picture. The multiplier stands before SI(motor).
- New: Regulation (EU) 2026/269, Article 1, point (32) for hail and point (31) for flood. [Official act](https://eur-lex.europa.eu/eli/reg_del/2026/269/oj). Search for: "in Article 124(7)" and "in Article 123(7)". The multiplier stands before SI(motor): `10` for hail and `1,5` for flood.

| Peril | Old | New | Tick |
|---|---|---|---|
| hail | 5 | 10 | ☐ |
| flood | 1.5 | 1.5 | ☐ |

When every row matches, run:

```
sed -i '' 's/,no$/,yes/' data/car_multipliers.csv
```

## If an official page does not open

- Old act: https://publications.europa.eu/resource/celex/32019R0981
- New act: https://publications.europa.eu/resource/celex/32026R0269
