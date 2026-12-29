# The ideas behind the numbers

**Solvency II** is the EU's rulebook for insurers. It asks each insurer to hold enough capital for a very bad year. That amount is the solvency capital requirement, or SCR.

**Once in 200 years.** The SCR must cover losses over the next 12 months with 99.5% certainty. This measure is called value at risk (Article 101(3) of Directive 2009/138/EC). The other 0.5% is 1 in 200. That is the chance in each single year. Over 30 years, the chance of at least one such year is about 14%.

**Standard formula or internal model.** An insurer uses the standard formula, or its own internal model if the supervisor approves it. This project covers only the standard formula.

## From factor to capital: flood

1. **Zones.** For each zone in a country: factor × zone weight × sum insured. Motor counts 1.5 times.
2. **Country.** Zones are combined with correlations, because one flood rarely hits all of them.
3. **Events.** The insurer calculates two scenarios, each with two floods: 65% and then 45% of the country loss, or 100% and then 10%. The worse one counts, after reinsurance.
4. **All countries,** again with correlations.
5. **All perils.** Flood, windstorm, earthquake, hail and subsidence are combined.

Steps 1 to 4 are in Article 123 of Regulation (EU) 2015/35, step 5 in Article 120.

## Diversification

Bad years for different risks rarely come together, so the total is smaller than the sum. The law treats the five perils as independent: square each amount, add them up and take the square root. With 30 for flood and 40 for windstorm, the total is √(30² + 40²) = 50, not 70. The difference of 20 is the diversification benefit.

## Insurance terms, and where they fit here

| Term | Meaning | In this project |
|---|---|---|
| Sum insured | The most an insurer pays under a policy | A factor is a share of it |
| Risk transfer | The owner pays a premium, and the insurer takes on the risk | A factor only counts risk that insurers have taken on |
| Exclusion | A loss that the policy does not cover | Primary dike failure, for Dutch property |
| Retention | Risk that is kept instead of passed on | Dutch owners retain the risk of primary dike failure |
| Government compensation | Public money after a disaster, without a premium. Do not call it state aid: in EU law that means support for companies | The Dutch government decides how much it pays, and the law applies only to uninsurable risks (EIOPA, 4.34) |
| National pool | Insurers carry one type of risk together | PAID in Romania carries most flood risk of homes |
| Protection gap | Economic losses that are not insured | It is wider where a risk is excluded |
| Accumulation | One event causes many claims at once | A primary dike failure can hit thousands of homes |
| Moral hazard | People take more risk, or buy less cover, because someone else pays for the loss | The Dutch law should limit it: skipping cover that is on sale brings no compensation |
| Adverse selection | Low-risk owners stay out, so mainly high-risk owners are insured | Compulsory cover, as in Romania, limits it |

**Be careful with the last two.** They do not explain the low Dutch factor: EIOPA left the risk out because insurers do not cover it (4.35). They describe how owners behave. The source is a [paper by EIOPA and the ECB](https://www.ecb.europa.eu/pub/pdf/other/ecb.climateinsuranceprotectiongap_EIOPA202412~6403e0de2b.en.pdf) of December 2024, pages 11 and 19. It says that compulsory cover limits adverse selection, and does not say why Romania made its cover compulsory.

## Questions you may get

- **Does 0.035% mean that an insurer needs EUR 350 for every EUR 1 million of sum insured?** No. That is the input in step 1, before zone weights and everything after it.
- **Why is the Dutch flood factor so low?** It excludes primary dike failure, because insurers do not cover property against it. The models also see the remaining Dutch flood risk as local and controllable (EIOPA, 4.72).
- **Why does Romania fall so much?** Its new factors leave out what PAID, the national pool for homes, covers. The old ones did not.
- **Is climate change the reason for the changes?** It is one reason. The law also names new data and models.
- **Why does hail for motor rise where the factor is unchanged?** The law will count motor sums insured 10 times instead of 5.
- **How do you know that the numbers are right?** A script compared all 78 factors with two official versions of the law, and tests compare them with a second typed list. Two motor numbers are pictures in the law and were read by eye.
- **What would you do next?** Compare each flood factor with an independent measure of flood hazard, to test how far insured risk and hazard differ.
