# CurrentIQ | PJM FTR Trading

**Depth 50 MW** is CurrentIQ’s standard research portfolio for PJM monthly Financial Transmission Rights (FTR) obligations. CurrentIQ is seeking a partner with qualified market access, execution capacity, collateral and an agreed risk mandate.

**[Investor brief (PDF)](docs/currentiq-pjm-ftr-investor-brief.pdf)** · [Detailed overview](docs/pjm-ftr-investor-overview.md) · [Monthly results](data/core/monthly.csv) · [Risk analysis](data/risk/stress.md)

## Historical simulation

January 2022–November 2026 · 59 originating auctions · 48 gains, 10 losses, one idle month

| Total modeled P&L | Annualized P&L | Sharpe | Max auction drawdown | Peak funding |
| ---: | ---: | ---: | ---: | ---: |
| **$14,493,209** | **$2,947,771** | **2.423** | **−$167,489** | **$5,634,407** |

The strongest auction, January 2023, earned $1,735,893. Setting that result to zero leaves **$2,594,708 per year** across all 59 months.

![Depth 50 MW cumulative modeled P&L and drawdown](docs/assets/pjm-ftr-performance.png)

### Annual results

| Period | Modeled P&L | Sharpe | Max drawdown | Peak funding |
| --- | ---: | ---: | ---: | ---: |
| 2022 | $2,634,818 | 2.628 | −$90,683 | $5,084,360 |
| 2023 | $2,977,453 | 1.741 | −$133,589 | $5,120,720 |
| 2024 | $1,540,022 | 2.682 | −$167,489 | $4,769,191 |
| 2025 | $3,501,416 | 2.982 | −$103,262 | $4,847,469 |
| Jan–Nov 2026 | $3,839,500 | 2.961 | −$79,956 | $5,634,407 |

Annual drawdown restarts at zero each January. Funding includes positions carried from earlier auctions. Annual P&L is the period total. Sharpe uses monthly dollar P&L, the sample standard deviation, a zero reference and a √12 multiplier. [Summary](data/core/summary.csv)

**Execution matters.** The standard model applies median endpoint participation and limits fills to published purchases in the same direction at each endpoint. Those volumes become known after bidding. Without this second limit, the same bids produced a **−$1.72M** drawdown and **$8.63M** peak funding. Actual awards and capital needs remain unverified. [Execution sensitivities](data/risk/stress.md#execution-sensitivity)

**Accounting.** Results are hypothetical and use published auction prices, modeled settlement and variable fees. Price impact, financing and the separate size charge are zero in trading P&L. Strategy selection used this history, so results may overstate future performance. [Method and limitations](data/core/README.md)

## Publication and verification

On December 11, 2026, Depth 50 MW replaced [the previous portfolio](https://github.com/jameskim247/pjm-ftr-paper-track-record/tree/9f908f38611ff4f7805bc90820e70376d4699fe6). All 59 months were recalculated. The change in reported P&L reflects both the strategy and the fill model. No forward results are included.

[Schedule and transition](STATUS.md) · [Proofs](proof/) · [Investor source snapshot](docs/README.md#source-snapshot)

Run `python3 scripts/verify.py` and `python3 scripts/verify_risk.py` to check row hashes, calendar coverage, arithmetic and any timestamp evidence.

## Explore a partnership

Begin with a technical review of execution, settlement, credit and risk limits. A controlled evaluation can then measure actual awards and collateral needs.

**James Kim, PhD · CurrentIQ LLC · [james@currentiq.app](mailto:james@currentiq.app)** · [currentiq.app](https://currentiq.app)
