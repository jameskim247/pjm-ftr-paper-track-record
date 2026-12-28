# CurrentIQ · PJM FTR Trading

The simulation selects congestion exposures and limits the risk shared by related locations.

**Simulated results · January 1, 2023 – November 30, 2026 · 47 months**

Results include modeled auction execution and settlement charges.

[One-page brief](investor-brief.pdf) · [Records and CSV guide](data/README.md) · [Methodology](methodology.md) · [All markets](https://github.com/jameskim247/currentiq-ftr-trading)

## Results

| Record | P&L / year | Sharpe | ROC | Max drawdown | Worst month | Positive months |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **[Monthly](data/strategies/core/monthly.csv)** | $1,088,863 | 1.88 | 23.67% | -10.69% | -$391,248 | 34 / 47 |

P&L, Sharpe and return on capital (ROC) are annualized. The largest month-end drawdown was -$491,736 on $4,600,000 of modeled funding.

**The strategy does not qualify for deployment.** Return on required capital falls below the 25% target. The simulation also misses the [congestion loss and statistical limits](methodology.md#capital-and-stress).

![Cumulative simulated P&L and month-end drawdown](assets/performance.png)

## Trading P&L by year

| Record | 2023 | 2024 | 2025 | 2026 to Nov | Total |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Simulation | $1,502,405 | $425,961 | $1,004,414 | $1,331,933 | $4,264,713 |

Each year shows the actual period covered. The 2026 column is a partial year.

[Monthly](data/strategies/core/monthly.csv) · [Annual](data/strategies/core/annual.csv) · [Capital](data/strategies/core/capital.csv)

[Contact CurrentIQ](mailto:info@currentiq.app) · [CurrentIQ](https://currentiq.app/)
