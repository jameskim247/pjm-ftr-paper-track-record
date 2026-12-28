# PJM FTR · Methodology

The historical simulation covers 47 delivery months from January 2023 through November 2026.

## Auctions and settlement

The simulation uses 48 auction decisions, including the December 2022 opening auction. It covers prompt delivery and the following two months. Each auction uses dated inputs. Product class, source and sink determine the order of tied candidates within each auction. The simulations use separate decision and settlement steps. Two independent runs agreed on all decisions and carried positions. For eight auctions without usable bid files, the model estimates competition from data available before the auction. For 37 modeled awards without a direct settlement value, it uses a proxy. The weakest rolling twelve months earned $200,729. Setting the strongest month to zero leaves $969,205 a year.

The model estimates partial awards and changes in clearing prices. Published prices alone do not determine available volume. For each delivery, the calculation multiplies modeled awards by the congestion settlement less auction costs, payout reductions and applicable per-unit fees. It deducts bid charges even on unfilled orders where applicable. The figures exclude corporate overhead and income on idle cash.

## Performance measures

Annualized trading P&L equals 12 times average monthly P&L. Sharpe divides that average by the sample standard deviation of monthly P&L and multiplies by the square root of 12. Months with no exposure count as zero. Drawdown measures the decline from the highest cumulative balance, starting at zero. Each annual row resets drawdown in January and reports the return earned over the months shown.

The main record uses monthly balances because hourly coverage is incomplete. Larger losses can occur within a month.

## Capital and stress

Annual return on capital (ROC) divides annualized trading P&L by the unrounded modeled funding in [capital.csv](data/strategies/core/capital.csv). Actual credit requirements depend on the account.

The study budget is $3,900,000. Applying January 2026 congestion to January 2025 positions produces a modeled loss of $2,258,298, or 57.91% of the budget. The limit is 50%. The positions and congestion occurred a year apart.

Funding must cover collateral and drawdown reserves as well as twice the largest replayed loss, rounded up to the next $100,000. That calculation indicates $4,600,000 and an annual ROC of 24.00%, below the 25% objective. Recognizing only half of offsetting gains raises the indicated funding to $5,300,000 and lowers ROC to 20.83%.

In the thinner market simulation, positive monthly results receive a further 20% haircut after estimating the cost of lower liquidity. Annualized P&L is $741,623, Sharpe is 1.54 and ROC is 19.02% on the $3.9M budget. The weakest twelve months earned $49,740.

Separate delivery timing estimates show a $710,947 decline from January 23 to February 9, 2026 and a $793,344 decline from October 30, 2025 to February 9, 2026 under stress. Observed daily profiles cover modeled awards in both intervals. Profiles are aligned to monthly settlements. Elsewhere, incomplete profiles are allocated by delivery hours and could conceal a deeper loss.

## Statistical check

We grouped the 47 months into three-month blocks and applied all 65,536 combinations of positive and negative signs. The test compares the result with the strongest standardized outcome across 485 trials. In 3,702 combinations the maximum met or exceeded the observed value. The adjusted result of **5.65%** exceeds the 5% threshold. This calculation depends on which trials were recorded and the block length.

[CSV guide](data/README.md) · [All markets](https://github.com/jameskim247/currentiq-ftr-trading)
