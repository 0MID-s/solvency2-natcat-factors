# The ideas behind the numbers

**Solvency II** is the EU's rulebook for insurers. It asks each insurer to hold enough capital for a very bad year. That amount is the solvency capital requirement, or SCR.

**Once in 200 years.** The SCR must cover losses over the next 12 months with 99.5% certainty (Article 101(3) of Directive 2009/138/EC). The other 0.5% is 1 in 200. It is a chance for each year and not a timetable: over 30 years, the chance of at least one such year is about 14%.

**Standard formula or own model.** An insurer uses the standard formula, or its own model if the supervisor approves it. This project covers only the standard formula.

## From factor to capital: flood

1. **Zones.** For each zone in a country: factor × zone weight × value insured. Cars count 1.5 times.
2. **Country.** Zones are combined with correlations, because one flood rarely hits all of them.
3. **Events.** The insurer calculates two scenarios, each with two floods: 65% and then 45% of the country loss, or 100% and then 10%. The worse one counts, after reinsurance.
4. **All countries,** again with correlations.
5. **All perils.** Flood, windstorm, earthquake, hail and subsidence are combined.

Steps 1 to 4 are in Article 123 of Regulation (EU) 2015/35, step 5 in Article 120.

## Diversification

Bad years for different risks rarely come together, so the total is smaller than the sum. The law treats the five perils as independent: square each amount, add them up and take the square root. With 30 for flood and 40 for windstorm, the total is √(30² + 40²) = 50, not 70. The difference of 20 is the diversification benefit.

## Questions you may get

- **Does 0.035% mean that an insurer needs EUR 350 for every EUR 1 million insured?** No. That is the input in step 1, before zone weights and everything after it.
- **Why is the Dutch flood factor so low?** It leaves out failures of the main dikes, because insurers do not cover property against them. The models also see the remaining Dutch flood risk as local and controllable (EIOPA, 4.72).
- **Why does Romania fall so much?** Its new factors leave out what a national pool for homes covers. The old ones did not.
- **Is climate change the reason for the changes?** It is one reason. The law also names new data and models.
- **Why does hail for cars rise where the factor is unchanged?** The law will count the value of cars 10 times instead of 5.
- **How do you know that the numbers are right?** A script compared all 78 factors with two official versions of the law, and tests compare them with a second typed list. Two car numbers are pictures in the law and were read by eye.
- **What would you do next?** Compare each flood factor with an independent score of flood risk, to test how far insured risk and flood risk differ.
