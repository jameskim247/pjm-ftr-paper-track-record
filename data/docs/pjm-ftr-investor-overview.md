# CurrentIQ | PJM FTR Trading

**Systematic electricity-market trading research for capital and execution partners.**

[Investor brief (PDF)](../../data/docs/currentiq-pjm-ftr-investor-brief.pdf) · [Record](../../README.md)

> **H2 restatement.** January 2023 through November 2026 is a retrospective simulation. The rule was selected after reviewing these months, including a major loss. It assumes full awards at published prices on strict bid crossings. Executable capacity is unverified. The superseded January 2027 receipt is retained for audit only. Only H2 decisions sealed before auction close qualify for subsequent paper results, beginning no earlier than February 2027.

## Performance

January 2023 – November 2026 · 47 delivery months · Simulated results in USD

| Net P&L | Annualized Sharpe | Maximum daily drawdown |
|---:|---:|---:|
| **$6,794,004** | **2.040** | **-$398,356** |

## Cumulative P&L and drawdown

![Daily cumulative P&L and drawdown](../../data/docs/assets/performance.svg)

## Annual results

| Period | Net P&L | Sharpe | Maximum daily drawdown |
|---|---:|---:|---:|
| 2023 | $2,593,093 | 2.094 | -$147,655 |
| 2024 | $463,989 | 1.442 | -$248,937 |
| 2025 | $1,335,947 | 1.725 | -$398,356 |
| 2026 to Nov | $2,400,976 | 3.551 | -$336,616 |
| Total | $6,794,004 | 2.040 | -$398,356 |

## Risk

The worst day was November 11, 2025 (-$246,572). The weakest month was November 2026 (-$213,060). [Annual risk breakdown](../../data/risk/stress.csv)

P&L includes modeled fees and settlement adjustments. Financing, price impact and overhead are excluded.

## How to read the figures

Sharpe uses mean monthly net P&L divided by its sample standard deviation, annualized with √12. Drawdown measures the decline from the previous cumulative P&L peak. Annual rows reset each January. The daily ledger groups Financial Transmission Rights by delivery date. Weekly and monthly results sum those same daily amounts. Reported periods include scheduled idle days. Daily P&L uses hourly congestion. Differences from monthly settlements enter on the last applicable delivery day and can affect daily drawdown.

## Data

[Daily](../../data/core/daily.csv) · [Weekly](../../data/core/weekly.csv) · [Monthly](../../data/core/monthly.csv) · [Summary](../../data/core/summary.csv)
