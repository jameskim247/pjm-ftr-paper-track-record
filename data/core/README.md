# Auction record

The December 11, 2026 restatement replays the original 50 MW strategy bids against published prices, recomputes endpoint allocations and updates the complete funding path. The legacy cost column is fixed at zero for file compatibility.

- [monthly.csv](monthly.csv) reports modeled net trading P&L, drawdown, filled MWh, and P&L components by originating auction. The first 59 rows are the January 2022 through November 2026 historical replay. Settled forward paper auctions join the same table starting with the January 2027 program. Each row includes all ordered delivery months.
- [summary.csv](summary.csv) combines the historical and settled forward rows for P&L, annualized P&L, Sharpe and maximum drawdown. `peak_modeled_funding_usd` remains the peak of the historical funding stress series.

The [auction schedule and evidence](../../proof/schedule.json) track the seal, results reconciliation and settlement. Only finalized modeled settlements enter the performance tables. A verified stand-down contributes $0. Pending and unsealed auctions do not enter the P&L or the summary denominator. [Commitment methodology](../../proof/README.md)

The replay uses frozen historical bids for prompt and second-month delivery. The `endpoint_participation` model estimates fills from published award volume at the source and sink, with the tighter endpoint limiting the fill. The `median` calibration uses 51.5% endpoint participation for prompt delivery and 24.3% for second-month delivery.

Trading P&L deducts variable auction fees at published clearing prices, before financing and the additional size penalty. The summary annualizes mean monthly P&L over 12 auctions. `annualized_pnl_sharpe` is calculated on monthly dollar P&L using a zero reference and the sample standard deviation. `max_auction_pnl_drawdown_usd` is the largest decline from the running peak of cumulative auction P&L, reported as a negative amount. `peak_modeled_funding_usd` comes from the separate funding simulation. The historical figures are hypothetical. [Official monthly workbook archive](https://www.pjm.com/pjmfiles/pub/account/auction-user-info/historical/index.html) · [PJM Data Miner terms](https://apiportal.pjm.com/content/html_widgets/dhb6u.html)

The monthly table uses the same cost and sign conventions as the risk tables. Net P&L equals congestion settlement plus auction acquisition P&L, less auction fees. A positive acquisition amount is a credit. Monthly net P&L is rounded to cents. The drawdown path and its components use the underlying replay precision. [Risk column guide](../risk/README.md)

Each monthly and summary CSV row has a `proof_id` computed as SHA-256 of its other CSV fields, using their exact strings in compact JSON with sorted keys. For a forward row the schedule also records its settlement digest and links its row hash to the signed pre-close commitment. [Row verifier](../../scripts/verify.py) · [Commitment methodology](../../proof/README.md)

## November 2026 replay

The auction named November 2026 closed on October 19. PJM posted its results on October 26. The archived 12b-m, 12c, and 12d-x2 order books supplied zero November rows to the historical 50 MW candidate pool. The fallback used the empty 12b-m book, so the replay submitted zero orders despite roughly $1.58M of modeled funding headroom. The $0 reflects the archived candidate pool. It gives no estimate of November performance with a candidate pool rebuilt from market data. [PJM auction results archive](https://www.pjm.com/pjmfiles/pub/account/auction-user-info/historical/index.html) · [PJM 2026 auction schedule](https://www.pjm.com/-/media/DotCom/markets-ops/ftr/ftr-allocation/ftr-market-schedule/2026-ftr-arr-market-schedule.xlsx)

The November row carries forward the $68.37 drawdown from the October auction. The October auction also incurred $0.57 in bid fees for unfilled November-delivery orders, which is included in October's P&L under the originating-auction convention. [Monthly CSV](monthly.csv)
