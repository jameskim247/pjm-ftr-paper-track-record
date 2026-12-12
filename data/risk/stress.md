# Depth 50 MW | Risk and stress tests

The largest decline in the 59-auction series was **$167,489**, from the March 2024 high through May. April lost $73,764 and May lost $93,725. The portfolio recovered in August. The worst single auction was April 2023 at −$133,589.

Losses during delivery can be larger. In December 2022, daily cumulative P&L fell **$404,310** from its high within the month. The auction series combines several delivery months and can hide short-term cash needs.

![Depth 50 MW delivery results, auction outcomes and funding](stress.png)

## Winter Storm Elliott

The replay uses all 744 Eastern operating hours in December 2022 across 184 endpoints. The four-day event includes 96 hours. Fixed auction amounts and fees are spread over the applicable product hours, with each position’s monthly payout adjustment retained.

| Delivery date | Modeled P&L |
| --- | ---: |
| December 23 | −$99,822 |
| December 24 | −$79,064 |
| December 25 | −$119,548 |
| December 26 | −$25,317 |
| **Event** | **−$323,751** |

The rest of December earned $215,293, leaving **−$108,457** for December delivery. The same originating auction earned $208,118 on January delivery. Its combined result was **+$99,661** in [monthly.csv](../core/monthly.csv). The hourly reconstruction matched the December delivery result within one cent. [Daily series](stress_daily.csv) · [PJM hourly data](https://dataminer2.pjm.com/feed/da_hrl_lmps)

## October–November 2025

Both auctions gained under Depth 50 MW. October earned $936,895 and November earned $6,472, for **+$943,366** combined at full precision. The window had zero month-end drawdown. We retain this earlier portfolio’s stress window to compare the same dates across releases. [Auction series](stress_monthly.csv) · [Case summary](stress.csv) · [Details](stress_details.csv)

## Funding and concentration

The [daily funding simulation](funding.csv) spans 1,832 days from December 15, 2021 through December 20, 2026, including modeled runoff. The peak occurred on January 20, 2026.

| Peak component | USD | Meaning |
| --- | ---: | --- |
| Reserved credit | $4,439,008 | Collateral held against outstanding bids and positions |
| Delivery losses | $1,140,831 | Stress cash for losing positions in delivery, without offsetting profitable positions |
| Mark-to-auction | $1,522 | Adverse repricing on positions carried across auctions |
| Equity shortfall | $53,047 | Prior settled losses still reducing available capital |
| **Total at full precision** | **$5,634,407** | **Maximum daily modeled requirement** |

The pre-bid sizing budget was $5.9M. The funding replay includes a size stress and uses eventual losses for the delivery stress. That hindsight stress is separate from the pre-bid decision. Neither the budget nor the simulated peak limits actual collateral calls.

January 2023 earned 12.0% of total P&L. The three strongest auctions contributed 26.6%. Zeroing the best auction leaves $2,594,708 annualized. Zeroing the best three leaves $2,162,365. Both calculations retain 59 observations and leave later decisions unchanged.

## Execution sensitivity

All cases use the same 11,442 bids and prices. Only the assumed award quantities change.

| Modeled execution | Annual P&L | Sharpe | Max drawdown | Peak funding |
| --- | ---: | ---: | ---: | ---: |
| **Median participation + total directional purchases** | **$2,947,771** | **2.423** | **−$167,489** | **$5,634,407** |
| Additional largest-buyer limit | $2,149,745 | 2.322 | −$172,818 | $4,775,704 |
| Median participation alone | $3,333,361 | 1.765 | −$1,722,575 | $8,629,106 |

The directional rule limits modeled MW to total purchases at each endpoint in the same role. The largest-buyer stress tightens this to the largest single buyer at each endpoint. A different buyer can set the limit at each node. Dropping the directional rule increases fills on a large losing position in January 2026. That one change to modeled awards drives much of the difference in risk.

Requiring an exact public purchase reduces modeled P&L to $1.214M per year at Sharpe 2.272. Matching a product establishes prior trading activity only. All quantities and funding requirements remain hypothetical. Sensitivities use private order-level data. The public CSVs and verifiers cover the standard case. [Accounting](../core/README.md) · [Column guide](README.md)
