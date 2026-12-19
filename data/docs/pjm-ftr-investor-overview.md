# CurrentIQ | PJM FTR Trading

**Systematic electricity-market trading research for capital and execution partners.**

[Investor brief (PDF)](../../data/docs/currentiq-pjm-ftr-investor-brief.pdf) · [Record](../../README.md)

> **Under revision (December 19, 2026).** A review of the execution assumptions behind these simulated results found that the modeled fill volumes may not be achievable under competitive auction clearing, and that losses could be materially larger under alternative reconstructions. The figures below should not be relied on as representative of expected performance. They will be replaced when the review is complete.

## Performance

January 2023 – November 2026 · 47 delivery months · Simulated results in USD

| Net P&L | Annualized Sharpe | Maximum daily drawdown |
|---:|---:|---:|
| **$5,463,327** | **2.155** | **-$317,514** |

## Cumulative P&L and drawdown

![Daily cumulative P&L and drawdown](../../data/docs/assets/performance.svg)

## Annual results

| Period | Net P&L | Sharpe | Maximum daily drawdown |
|---|---:|---:|---:|
| 2023 | $1,809,396 | 2.065 | -$134,736 |
| 2024 | $440,087 | 1.771 | -$172,646 |
| 2025 | $1,141,502 | 1.939 | -$317,514 |
| 2026 to Nov | $2,072,343 | 3.368 | -$280,032 |
| Total | $5,463,327 | 2.155 | -$317,514 |

## Risk

The worst day was November 11, 2025 (-$188,153). The weakest month was November 2025 (-$117,209). [Annual risk breakdown](../../data/risk/stress.csv)

P&L includes modeled fees and settlement adjustments. Financing, price impact and overhead are excluded.

## How to read the figures

Sharpe uses mean monthly net P&L divided by its sample standard deviation, annualized with √12. Drawdown measures the decline from the previous cumulative P&L peak. Annual rows reset each January. The daily ledger groups Financial Transmission Rights by delivery date. Weekly and monthly results sum those same daily amounts. Reported periods include scheduled idle days. Daily P&L uses hourly congestion. Differences from monthly settlements enter on the last applicable delivery day and can affect daily drawdown.

## Data

[Daily](../../data/core/daily.csv) · [Weekly](../../data/core/weekly.csv) · [Monthly](../../data/core/monthly.csv) · [Summary](../../data/core/summary.csv)
