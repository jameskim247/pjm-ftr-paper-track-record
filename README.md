# CurrentIQ | PJM monthly FTRs

**Paper trading · C3 · One modeled account**

C3 allocates financial transmission rights using previous purchases, historical congestion losses and groups of nodes affected by the same transmission constraint. All returns are hypothetical. No exchange orders were submitted.

[Performance](data/core/monthly.csv) · [Risk](data/risk) · [Investor brief](docs/currentiq-pjm-ftr-investor-brief.pdf) · [Decision evidence](proof) · [Status](STATUS.md)

## Historical results

From January 2022 through November 2026, **C3 ×4 earned a modeled $7.002M** over 59 originating auctions. Four times the base MW went through a single account with shared capacity. Recomputing awards raised annual profit from $393,335 to $1,424,189.

| Assumption | Annual net | Sharpe | Auction drawdown | Delivery drawdown | Peak funding |
|---|---:|---:|---:|---:|---:|
| Median, primary | $1,424,189 | 1.880 | −$105,943 | −$183,539 | $4,114,343 |
| Lower quartile | $1,228,575 | 1.933 | −$101,822 | −$174,253 | $3,827,407 |

![Cumulative modeled profit and drawdown](docs/assets/pjm-ftr-performance.png)

**Capacity is uncertain.** The model awards 6.81M of 10.55M submitted MWh. About 58% of net profit comes from paths without an exact public purchase award in that round. Removing those fills reduces annual net to $602,503. Net includes bid and holder fees. Price impact, financing, additional size penalties and overhead are excluded. The estimated funding exceeds $2M.

## Paper decisions

The January 2027 auction uses **C3 ×5** as a one-auction exception. A fresh build from archived inputs was timestamped after the original strategy cutoff and before bidding closed. The earlier decision was withdrawn. The policy returns to **C3 ×4** with the February auction. Only settled results enter the core CSVs.

This December 14, 2026 restatement replaces the prior history. The same historical period informed development and model selection. There is no independent live performance history.

[Annual results and method](docs/pjm-ftr-investor-overview.md) · [Calculation notes](data/core) · [Verification](proof/README.md)
