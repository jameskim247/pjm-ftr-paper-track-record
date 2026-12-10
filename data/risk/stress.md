# Risk and stress tests

The cases use the frozen historical 50 MW book with median endpoint participation. The October–November 2025 case assigns both delivery months’ economics to the auction that originated the position. The storm case measures December delivery on Eastern operating dates. All awards and funding are modeled. [Accounting and fill assumptions](../core/README.md) · [Risk tables](README.md)

![Elliott delivery P&L, auction drawdown and funding stress](stress.png)

## Case results

| Case | Measurement window | Modeled trading P&L | Window drawdown | Worst observation |
| --- | --- | ---: | ---: | --- |
| Winter Storm Elliott | December 23–26, 2022 delivery | −$360,343 | $360,343 from daily marks | December 24, −$139,556 |
| October–November 2025 | Two originating auctions | −$352,702 | $352,702 from auction results | November 2025, −$300,058 |

Window drawdown measures the largest decline from the running peak of cumulative P&L within each selected window, including zero at the start. The auction panel also shows drawdown from the full historical record’s running peak. [Case summary](stress.csv) · [Delivery-day results](stress_daily.csv) · [Auction-month results](stress_monthly.csv)

## Winter Storm Elliott

The event window is December 23–26, 2022, following Monitoring Analytics. The replay holds the December-delivery positions that the November and December auctions would have awarded under the model. It values each hour as held MW times sink-minus-source day-ahead congestion. Auction acquisition price, price impact, bid fees and holder fees are spread over the applicable class hours. The daily P&L is an allocation to delivery days. [Monitoring Analytics Elliott window](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2022/2022-som-pjm-sec3.pdf#page=90) · [PJM FTR accounting](https://www.pjm.com/-/media/DotCom/documents/manuals/archive/m28/m28v90-operating-agreement-accounting-01-25-2023.pdf#page=80) · [PJM hourly congestion feed](https://dataminer2.pjm.com/feed/da_hrl_lmps/definition)

All 96 event hours were covered for the modeled positions, totaling **37,658 filled MWh**. Day-ahead congestion cost $515,669. Auction acquisition credits offset $160,594, and modeled impact and auction fees added $5,269. The hourly peak-to-trough decline reached **$379,728** at 5 p.m. Eastern on December 26. The worst operating day was December 24. [Daily storm results](stress_daily.csv)

The daily series covers all 744 hours of December for the held book. Cumulative P&L was **+$134,303** before the storm. Losses continued on December 27 and 28, taking daily drawdown to **$449,709** from the December 22 peak. The month closed at **−$221,200** across **335,230 modeled filled MWh**, within half a cent of the monthly settlement benchmark. The December auction’s P&L in the core record also includes its January delivery. [Full December daily series](stress_daily.csv)

| Originating auction | Modeled December awards | Elliott P&L, Dec 23–26 | Full December delivery P&L |
| --- | ---: | ---: | ---: |
| November 2022 | 23 | +$12,298 | +$70,469 |
| December 2022 | 167 | −$372,641 | −$291,669 |

## October–November 2025 drawdown

October lost $52,644 and November lost $300,058, taking cumulative P&L $352,702 below its September peak. December and January recovered $297,335, and the February 2026 auction regained the September peak. November’s $456,956 congestion settlement debit exceeded its $162,771 acquisition credit by $294,185. Modeled impact and auction fees added $5,873 of losses. [Auction-month panel](stress_monthly.csv)

## Funding and concentration

The daily funding model peaked at **$5,660,645 on January 20, 2026**. It combined $3,811,575 in reserved credit, $1,177,428 of modeled delivery-loss stress and $671,642 of modeled equity shortfall. The mark-to-auction component was $0 on that day. This was the only modeled day above the $5.5M pre-bid sizing envelope, by $160,645. The cash stress uses the execution-cost ledger with financing and the separate size penalty. The published trading P&L uses the accounting in the core guide. [Dated funding series](funding.csv) · [Trading P&L accounting](../core/README.md)

January 2023 generated 15.7% of the 59-auction net P&L. The three most profitable vintages generated 39.6%. Replacing the largest winner with zero leaves $1.31M of annualized P&L. Replacing the top three with zero leaves $941K. These comparisons retain all 59 observation months. The 18 zero-P&L vintages had no orders in the frozen tape. Prior-auction exposure can still carry into their delivery months. [Monthly P&L](../core/monthly.csv)
