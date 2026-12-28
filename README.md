# CurrentIQ · PJM FTR Trading

The simulation selects congestion exposures and limits the risk shared by related locations.

**Simulated results · January 1, 2023 – November 30, 2026 · 47 months**

Results include modeled auction execution and settlement charges.

[One-page brief](investor-brief.pdf) · [Records and CSV guide](data/README.md) · [Methodology](methodology.md) · [All markets](https://github.com/jameskim247/currentiq-ftr-trading)

## Results

| Record | P&L / year | Sharpe | ROC | Max drawdown | Worst month | Positive months |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **[Monthly](data/strategies/core/monthly.csv)** | $1,104,135 | 1.94 | 28.31% | -12.60% | -$390,598 | 34 / 47 |

P&L, Sharpe and return on capital (ROC) are annualized. The largest month-end drawdown was -$491,461 on $3,900,000 of modeled funding.

![Cumulative simulated P&L and month-end drawdown](assets/performance.png)

## Trading P&L by year

| Record | 2023 | 2024 | 2025 | 2026 to Nov | Total |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Simulation | $1,499,104 | $436,385 | $1,059,125 | $1,329,914 | $4,324,528 |

Each year shows the actual period covered. The 2026 column is a partial year.

[Monthly](data/strategies/core/monthly.csv) · [Annual](data/strategies/core/annual.csv) · [Capital](data/strategies/core/capital.csv)

[Capital and stress tests](methodology.md#capital-and-stress) show how the funding assumption affects returns.

[Contact CurrentIQ](mailto:info@currentiq.app) · [CurrentIQ](https://currentiq.app/)
