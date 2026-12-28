# PJM FTR · Methodology

The historical simulation covers 47 delivery months from January 2023 through November 2026. It fails the return, loss and statistical requirements for deployment.

## Auctions and settlement

The simulation includes 48 auction decisions starting in December 2022 and covers prompt delivery and the following two months. It uses dated location sets and buyer information. Product class, source and sink resolve ties within each auction. Two calculations agreed on all 29,929 orders with delivery in the reporting period. Tests for June through November 2026 separately withheld the auction outcomes and later observations. These tests cannot establish when each source file and each update became public.

The model estimates partial awards and changes in clearing prices. For 4,632 submissions without usable bid data it estimates competition. It uses proxies for 37 modeled awards without a direct settlement value. Actual execution at the simulated quantities remains unverified.

Monthly P&L sums congestion settlements less auction costs, payout reductions and fees across modeled awards. The calculation deducts bid charges on all submitted orders, including unfilled bids. It excludes corporate overhead and interest on idle cash.

## Performance measures

Annualized trading P&L equals 12 times average monthly P&L. Sharpe divides that average by the sample standard deviation of monthly P&L and multiplies by the square root of 12. Months with no exposure count as zero. Drawdown measures the decline from the highest cumulative balance, starting at zero. Each annual row resets drawdown in January and reports the return earned over the months shown.

The weakest twelve consecutive months earned $168,790. Giving the strongest month zero profit leaves $951,264 a year.

## Capital and stress

The largest repeated congestion loss was $2,258,298. The test applies January 2026 congestion to the positions for January 2025. This hypothetical loss equals 57.91% of the $3.9M study budget, exceeding the 50% limit.

The model requires enough funding for collateral and drawdown reserves and at least twice the largest repeated loss, rounded up to the next $100,000. The resulting $4,600,000 is the denominator in [capital.csv](data/strategies/core/capital.csv), the chart and the return figures. Annualized ROC of 23.67% misses the 25% target. At half the offsetting gains, the model requires $5.3M and ROC falls to 20.54%. Actual credit requirements depend on the account.

A thinner market increases execution costs and reduces positive monthly results by an additional 20%. Under this assumption annualized profit is $725,054, Sharpe is 1.48 and ROC is 15.76%. The weakest twelve consecutive months lost $553.

The main record measures drawdown at month-end. A separate daily estimate shows a $712,685 decline from January 23 to February 9, 2026 and a $794,801 decline from October 30, 2025 to February 9, 2026 under stress. Observed daily profiles cover 93.1% of modeled energy in the primary case and all modeled exposure in both drawdown intervals. We align daily profiles with monthly settlements and allocate the remaining amounts by delivery hours. Incomplete profiles elsewhere could conceal a deeper drawdown.

## Statistical check

We grouped the 47 months into three-month blocks, with a shorter final block, and applied all 65,536 combinations of positive and negative signs. We compared the observed performance with the strongest standardized outcome across 485 trials. In 4,751 combinations the maximum met or exceeded the observed statistic. The adjusted result of **7.25%** exceeds the 5% limit. It depends on the trial set and block length and does not give the probability of a future loss.

[CSV guide](data/README.md) · [All markets](https://github.com/jameskim247/currentiq-ftr-trading)
