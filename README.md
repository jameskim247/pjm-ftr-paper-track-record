# CurrentIQ · PJM FTR Trading

> **Under review · December 28, 2026.** Part of the historical order selection used information not available at bid time. A corrected replay is in progress.

The strategy takes selected congestion exposures while limiting losses from geographically related positions.

**Simulated results · January 1, 2023 – November 30, 2026 · 47 months**  
After modeled auction execution and settlement charges. We selected this strategy after reviewing the historical period.

[One-page brief](investor-brief.pdf) · [Records and CSV guide](data/README.md) · [Methodology](methodology.md) · [All markets](https://github.com/jameskim247/currentiq-ftr-trading)

**Record change · December 27, 2026.** This simulation replaces the [previous report](https://github.com/jameskim247/pjm-ftr-paper-track-record/tree/3d08f2ca1283a3aae773180d72e3eafaa9b0db8a). Its results stand alone. Earlier figures and paper decisions are excluded.

The [superseded January 2027 receipt](proof/receipts/4603d738910bdfcf730cbbae5a8daa2dd5a366e3af23ab0658a921a8b9c49e7a.tsr) timestamps the previous paper decision on December 14, 2026 at 23:34:38 UTC. It verifies the timing of a digest. It does not establish an award, profit or loss for this version.

The execution assumption was revised after earlier tests. The result is sensitive to that choice. Daily observations cover only part of the portfolio, so the drawdown shown here uses month-end balances.

## Results

| Strategy | P&L / year | Sharpe | ROC | Max drawdown | Worst month | Positive months |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **[Core](data/strategies/core/monthly.csv)** | $1,141,248 | 1.98 | 29.26% | -12.58% | -$371,491 | 34 / 47 |

P&L, Sharpe and return on capital (ROC) are annualized. The largest month-end drawdown was -$490,593 on $3,900,000 of modeled funding. Intramonth losses can be larger.

![Cumulative simulated P&L and month-end drawdown](assets/performance.png)

## Trading P&L by year

| Strategy | 2023 | 2024 | 2025 | 2026 to Nov | Total |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Core | $1,521,684 | $496,321 | $1,020,303 | $1,431,581 | $4,469,890 |

Each year shows the actual period covered. The 2026 column is a partial year.

[Monthly](data/strategies/core/monthly.csv) · [Annual](data/strategies/core/annual.csv) · [Capital](data/strategies/core/capital.csv)

## Risks and coverage

Only 78.34% of awarded energy has independently reconstructed delivery timing. The chart and drawdowns use month-end observations. Unobserved intramonth losses may be larger.

Historical simulations cannot establish executable volume or future returns. Only independently verified observations from this same strategy may extend the record. No prospective results are included.

[Contact CurrentIQ](mailto:info@currentiq.app) · [CurrentIQ](https://currentiq.app/)
