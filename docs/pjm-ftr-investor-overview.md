# CurrentIQ | PJM monthly FTRs

**Depth 50 MW** · Standard research execution · December 11, 2026

[Investor brief](currentiq-pjm-ftr-investor-brief.pdf) · [Monthly results](../data/core/monthly.csv) · [Risk analysis](../data/risk/stress.md)

## Historical results

The January 2022–November 2026 simulation earned **$14,493,209** over 59 auctions, or **$2,947,771 annualized** at **2.423 Sharpe**. Cumulative auction P&L fell at most $167,489 from its prior peak. Modeled daily funding peaked at $5,634,407. All figures are hypothetical. The strategy was selected after repeated testing on this history.

![Modeled auction P&L and drawdown for Depth 50 MW](assets/pjm-ftr-performance.png)

| Auction year | P&L | Annualized monthly Sharpe |
| --- | ---: | ---: |
| 2022 | $2,634,818 | 2.628 |
| 2023 | $2,977,453 | 1.741 |
| 2024 | $1,540,022 | 2.682 |
| 2025 | $3,501,416 | 2.982 |
| 2026 through November | $3,839,500 | 2.961 |

Forty-eight auctions were profitable, ten lost money and one was idle. The strongest auction contributed 12.0% of total P&L. Setting it to zero leaves $2,594,708 annualized. Sharpe uses the sample standard deviation of monthly dollar P&L and a zero reference.

## How the portfolio earns and loses money

An FTR obligation settles against the difference in congestion prices between two locations. A negative auction price pays the buyer up front, but subsequent congestion can cost more than that payment. The replay models $40.326M in net auction credits, −$25.812M in congestion settlements and $20,970 in variable fees. It assumes zero price impact and financing, with no separate size deduction in trading P&L. Twenty-four fills use settlement proxies, contributing −$75,992.

Pre-bid sizing caps non-hub endpoints at 50 MW per time class. The replay estimates fills using median endpoint participation and total directional purchases. Both endpoints constrain each order. The standard model fills 10.64 million MWh out of 21.90 million submitted. The 58.8% of profit from paths without an identical public purchase deserves particular scrutiny.

## What the headline risk numbers miss

- **Execution.** Using the largest individual buyer at each endpoint reduces annual P&L to $2.150M at 2.322 Sharpe. Removing the directional limit raises drawdown to $1.723M and peak funding to $8.629M. Observed directional volume is known after bidding. It cannot guarantee a loss limit.
- **Timing.** Winter Storm Elliott lost $323,751 across four delivery days. The December 2022 auction still earned $99,661 after other days and the following delivery month. The full-month daily drawdown reached $404,310.
- **Liquidity.** Funding combines bid and position credit, stressed delivery losses, adverse repricing and capital depleted by settled losses. Actual collateral terms, clearing prices, execution and financing can materially change results.

[Stress windows and execution scenarios](../data/risk/stress.md) · [Accounting and model limitations](../data/core/README.md) · [Source snapshot](README.md#source-snapshot)

## Evaluation with a partner

CurrentIQ seeks a qualified execution and capital partner to assess award quantities, price differences and the credit required on overlapping deliveries. A controlled trial should track these before any increase in size. This release contains historical research only. [Forward status](../STATUS.md)

**James Kim, PhD · CurrentIQ LLC · [james@currentiq.app](mailto:james@currentiq.app) · [currentiq.app](https://currentiq.app)**
