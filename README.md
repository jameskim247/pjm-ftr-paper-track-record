# CurrentIQ · PJM FTR Trading

The strategy takes selected congestion exposures while limiting losses from geographically related positions.

**Simulated results · January 1, 2023 – November 30, 2026 · 47 months**
Results include modeled auction execution and settlement charges. We selected this strategy after reviewing this period.

[One-page brief](investor-brief.pdf) · [Records and CSV guide](data/README.md) · [Methodology](methodology.md) · [All markets](https://github.com/jameskim247/currentiq-ftr-trading)

**Historical correction · December 28, 2026.** This replay replaces the [previous simulation](https://github.com/jameskim247/pjm-ftr-paper-track-record/tree/425f7aff21c20b4de201929d1d0889c4159619dd). The previous order selection used information unavailable at bid time. Rebuilding the decisions with dated inputs reduced annualized P&L from $1,141,248 to $1,104,135. The corrected simulation fails the historical shock and multiple-testing checks.

## Results

| Strategy | P&L / year | Sharpe | ROC | Max drawdown | Worst month | Positive months |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **[Core](data/strategies/core/monthly.csv)** | $1,104,135 | 1.94 | 28.31% | -12.60% | -$390,598 | 34 / 47 |

P&L, Sharpe and return on capital (ROC) are annualized. The largest month-end drawdown was -$491,461. The fixed $3,900,000 budget is too small under the historical loss test. Sizing the budget to $4,600,000 reduces modeled ROC to **24.00%**.

![Cumulative simulated P&L and month-end drawdown](assets/performance.png)

## Trading P&L by year

| Strategy | 2023 | 2024 | 2025 | 2026 to Nov | Total |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Core | $1,499,104 | $436,385 | $1,059,125 | $1,329,914 | $4,324,528 |

Each year shows the actual period covered. The 2026 column is a partial year.

[Monthly](data/strategies/core/monthly.csv) · [Annual](data/strategies/core/annual.csv) · [Capital](data/strategies/core/capital.csv)

## Risks and coverage

The worst repeated congestion shock would have lost $2,258,298. The multiple-testing result was 5.65% against a 5% limit. [The methodology](methodology.md) describes both tests and the limitations of modeled execution.

The chart and primary drawdowns use month-end balances. The original hourly and daily archive covers 77.43% of modeled awarded energy. Additional hourly records cover the drawdown periods identified in the [timing check](methodology.md#capital-and-stress). Some delivery hours elsewhere remain unverified.

The [superseded January 2027 receipt](proof/receipts/4603d738910bdfcf730cbbae5a8daa2dd5a366e3af23ab0658a921a8b9c49e7a.tsr) timestamps the previous paper decision on December 14, 2026 at 23:34:38 UTC. It verifies the timing of a digest. It does not establish an award, profit or loss for this version.

Historical simulations cannot establish executable volume or future returns. Only independently verified observations from this same strategy may extend the record. No prospective results are included.

[Contact CurrentIQ](mailto:info@currentiq.app) · [CurrentIQ](https://currentiq.app/)
