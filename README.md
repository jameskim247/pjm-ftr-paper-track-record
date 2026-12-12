# CurrentIQ | PJM FTR Trading

**Systematic electricity-market trading research for capital and execution partners.**

CurrentIQ develops research and proposed portfolios for PJM monthly Financial Transmission Rights (FTR) obligations. We are seeking a partner with qualified market access, execution capacity, collateral and an agreed risk mandate.

**[Read the investor brief (PDF)](docs/currentiq-pjm-ftr-investor-brief.pdf)** · **[Explore the detailed overview](docs/pjm-ftr-investor-overview.md)**

The results below reflect the published ledger through November 2026. The investor materials use a dated [source snapshot](docs/README.md#source-snapshot).

## Latest published results

January 2022–November 2026 · 59 originating auctions · historical simulation

| Portfolio | Modeled P&L | Maximum modeled drawdown |
| --- | ---: | ---: |
| **50 MW non-hub endpoint cap** | **$8,406,720** | **$303,426** |

Annualized modeled P&L was **$1,709,841**. The historical peak modeled funding requirement was **$5,646,180**. [Summary](data/core/summary.csv) · [Funding and stress tests](data/risk/stress.md#funding-and-concentration)

### Annual results

| Period | Modeled P&L |
| --- | ---: |
| 2022 | $1,593,852 |
| 2023 | $2,317,231 |
| 2024 | $870,830 |
| 2025 | $1,555,197 |
| 2026 through November | $2,069,610 |
| **Total** | **$8,406,720** |

### Annualized monthly P&L Sharpe

**1.770** · January 2022–November 2026 · 59 monthly auction observations. Calculated as mean monthly dollar P&L divided by its sample standard deviation, multiplied by √12, with zero as the reference. [Calculation source](data/core/monthly.csv)

**Basis.** These results are hypothetical. The replay models awards using median endpoint participation. Net trading P&L includes variable auction fees at published clearing prices. It is measured before financing and the separate size penalty. Drawdown is based on cumulative P&L by originating auction. Actual awards, costs and losses can differ. Annual figures are rounded independently. [Accounting and fill assumptions](data/core/README.md)

## Data and verification

[Monthly](data/core/monthly.csv) · [Summary](data/core/summary.csv) · [Risk and stress tests](data/risk/stress.md) · [Auction schedule](STATUS.md) · [Proofs](proof/)

The first planned forward paper auction is **January 2027**, covering January and February delivery. The same monthly and summary files will include forward paper results after settlement. The auction schedule identifies any decision that has only a self-recorded time. Independent timestamps are included when available. [Paper auction evidence](proof/README.md)

Run `python3 scripts/verify.py` and `python3 scripts/verify_risk.py` to check row hashes, calendar coverage, calculations and timestamp evidence.

## Explore a partnership

Begin with a technical review of how the portfolio fits your execution, settlement, credit and risk limits. An execution and capital assessment can then define a constrained forward evaluation.

**James Kim, PhD · CurrentIQ LLC · [james@currentiq.app](mailto:james@currentiq.app)** · [currentiq.app](https://currentiq.app)
