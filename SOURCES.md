# Sources and terms

This page shows where every number comes from, which terms allow its use and which credit is needed.

## Where the numbers come from

All numbers come from three EU regulations, published in the Official Journal of the European Union:

- [Commission Delegated Regulation (EU) 2015/35](https://eur-lex.europa.eu/eli/reg_del/2015/35/oj) of 10 October 2014 holds the detailed rules of Solvency II. The other two regulations change it.
- [Commission Delegated Regulation (EU) 2019/981](https://eur-lex.europa.eu/eli/reg_del/2019/981/oj) of 8 March 2019 holds the old factors.
- [Commission Delegated Regulation (EU) 2026/269](https://eur-lex.europa.eu/eli/reg_del/2026/269/oj) of 29 October 2025 holds the new factors. It applies from 30 January 2027.

| Number | Old | New | Place in Regulation 2015/35 |
|---|---|---|---|
| Windstorm factors | 2019/981, Annex III | 2026/269, Annex II | Annex V |
| Earthquake factors | 2019/981, Annex IV | 2026/269, Annex III | Annex VI |
| Flood factors | 2019/981, Annex V | 2026/269, Annex IV | Annex VII |
| Hail factors | 2019/981, Annex VI | 2026/269, Annex V | Annex VIII |
| Subsidence factors | 2019/981, Article 1(27), France only | 2026/269, Annex VI | old: Article 125(2), new: Annex VIIIa |
| Motor multiplier for hail | 2015/35, Article 124(7) | 2026/269, Article 1(32) | Article 124(7) |
| Motor multiplier for flood | 2015/35, Article 123(7) | 2026/269, Article 1(31) | Article 123(7) |

How the numbers were checked:

1. The script `scripts/read_law.py` read the factors from the two acts on the website of the EU Publications Office.
2. The same script read them again from two other official texts: the consolidated Regulation 2015/35, in the versions of 14 November 2024 and 30 January 2027. Both ways gave the same 78 pairs on 28 and 29 December 2026.
3. A script cannot read the two old motor multipliers, because they are pictures in the law. Claude, an AI model, read them from the pictures. The new ones are in the text of the 2026 act.
4. The tests compare the data files with numbers that were typed separately.
5. The column `checked` says how a row was compared with the law: `script` (by the script), `by eye` (Claude read a picture) or `yes` (a person compared it too). So far no row says `yes`.

Only the Official Journal is legally binding. The consolidated texts are for reference.

## Terms and credit

| Source | Used for | Terms | Credit line |
|---|---|---|---|
| EU law | All factors and multipliers, and the rules explained in `LEARNING.md` and `docs/dutch-flood.md` | [Commission Decision 2011/833/EU](https://publications.europa.eu/resource/celex/32011D0833), Articles 4 and 6. Reuse is allowed, also for commercial purposes, if the source is named and the meaning is not distorted. | Source: Commission Delegated Regulations (EU) 2015/35, (EU) 2019/981 and (EU) 2026/269, © European Union, https://eur-lex.europa.eu |
| [EIOPA's opinion of 30 January 2025](https://www.eiopa.europa.eu/document/download/13ce6bf5-44ce-41b1-bbb5-5ddddf81b6ac_en?filename=Opinion+on+the+2023+2024+Reassessment+exercise+of+the+nat+cat+standard+formula.pdf) (EIOPA-BoS-24/462) | `docs/dutch-flood.md`, in own words | [Legal notice of EIOPA](https://www.eiopa.europa.eu/legal-notice_en). Reproduction is allowed if EIOPA is named. This does not cover material that belongs to others. | Source: EIOPA - European Insurance and Occupational Pensions Authority, https://eiopa.europa.eu/ |
| [EIOPA and ECB paper of December 2024](https://www.ecb.europa.eu/pub/pdf/other/ecb.climateinsuranceprotectiongap_EIOPA202412~6403e0de2b.en.pdf), "Towards a European system for natural catastrophe risk management" | Moral hazard and adverse selection in `docs/dutch-flood.md` and `LEARNING.md`, in own words | The paper's own notice: reproduction is allowed for educational and non-commercial purposes if the source is named. | Source: EIOPA and ECB, Towards a European system for natural catastrophe risk management, December 2024 |
| Eurostat country borders | A flood map that is not in this repository | [Eurostat's page on the borders](https://ec.europa.eu/eurostat/web/gisco/geodata/administrative-units). Use is allowed for non-commercial purposes only. The credit line belongs in the legend of the map and on the opening page of the publication. Commercial users need a licence from EuroGeographics. | © EuroGeographics for the administrative boundaries |
| [Natural Earth](https://www.naturalearthdata.com), country borders at 1:10m | The map on the front page | [Public domain](https://www.naturalearthdata.com/about/terms-of-use/) | Borders: Natural Earth |
| UK government's copy of Regulations 2015/35 and 2019/981 | A reading aid in the check sheet | [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/) | None needed, because nothing was copied from it |

Nothing from Eurostat is in this repository.

EUR-Lex has [its own legal notice](https://eur-lex.europa.eu/content/legal-notice/legal-notice.html). That page could not be read by a script, so its text was not checked for this table.

## Three points that were open

**The correction of 16 June 2026.** It exists only in German. The Publications Office lists three corrections of Regulation 2026/269: Romanian (5 March 2026), Estonian (6 March 2026) and German (16 June 2026). None of them is in English, so the English numbers stand. Source: the public query service of the Publications Office, asked on 28 December 2026, and [the correction itself](https://eur-lex.europa.eu/eli/reg_del/2026/269/corrigendum/2026-06-16/oj).

**The motor multiplier for hail.** It goes from 5 to 10. Source: Article 124(7) of Regulation 2015/35 and Article 1(32) of Regulation 2026/269. For flood it stays at 1.5. Source: Article 123(7) of Regulation 2015/35 and Article 1(31) of Regulation 2026/269.

**The zone weights.** The law also gives every zone inside a country a weight. The old and new weights for windstorm, earthquake, flood and hail were compared on 28 December 2026. Among the countries that already had a factor, only Romania's weights change: in 39 of 47 zones for earthquake and in 33 of 47 zones for flood. Romania's factors for these two perils change as well. So for these four perils, an unchanged factor also means unchanged zone weights. Source: Annex X in the two consolidated texts. The script for this comparison is not in this repository.

## What was not compared

- The correlations between zones inside a country.
- The zone weights for subsidence.

## Missing numbers

"Not listed" in the data file means that the old law had no factor for that country and peril. "Not found" would mean that a number should be in the law but could not be found. Such a number would stay empty in the data file and be listed here.

No number is missing: every one was found in the law.
