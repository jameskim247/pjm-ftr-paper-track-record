# Depth 50 MW | Auction record

The December 11, 2026 release replaces the former buffered_core_50 series in full. [monthly.csv](monthly.csv) covers 59 originating auctions from January 2022 through November 2026. Each row combines the delivery months of orders submitted in that auction. November 2022 contributes zero. [summary.csv](summary.csv) includes all 59 rows. The [previous release](https://github.com/jameskim247/pjm-ftr-paper-track-record/tree/9f908f38611ff4f7805bc90820e70376d4699fe6) remains available for comparison.

## Standard research execution

1. The annual walk-forward procedure selects from earlier available results. Pre-bid sizing limits exposure to 50 MW per non-hub endpoint and time class. Orders can span the prompt month and the next two delivery months. The research process used this history repeatedly, including 2026.
2. A purchase qualifies at a published price at or below its bid limit. Median participation at each endpoint limits modeled awards. The prompt and second-month rates are approximately 51.5% and 24.3%. The third month uses its historical calibration.
3. For each auction, delivery month and time class, the model also totals public purchases using a node as a source or as a sink. It excludes 24-hour purchases from this directional comparison. All orders using that node in the same role share the available MW proportionally. The tighter endpoint controls each order. This calculation uses results **after** bidding. The directional limit cannot protect a submitted portfolio from larger actual awards.
4. The model permits fills without an identical public path purchase. These paths generated 58.8% of net P&L. Published awards do not establish how many additional MW could clear. [Risk analysis](../risk/stress.md)

## Accounting

Net trading P&L equals congestion settlement after historical payout adjustments plus signed auction acquisition P&L less variable bid and holder fees. A positive acquisition amount is a credit. The replay assumes unchanged clearing prices, zero financing and no separate size penalty in P&L. The legacy impact column stays zero for compatibility. The funding stress retains a size allowance. Twenty-four positive fills use settlement proxies and contributed a combined −$75,992.

Monthly net rounds to cents. Drawdown and summary statistics use underlying replay precision. Annualized P&L equals 12 times mean monthly P&L. Sharpe equals the monthly dollar mean divided by the sample standard deviation times √12. Drawdown measures the decline from the previous cumulative auction high, starting at zero. Peak funding comes from the [daily cash simulation](../risk/funding.csv).

## Verification

The record contains historical simulations only. Previous-strategy paper evidence is excluded from these tables. A future Depth release requires its own pre-close registration and verified settlement. [Transition](../../STATUS.md)

Each `proof_id` is the SHA-256 digest of the other fields as exact CSV strings in sorted compact JSON. The [verifier](../../scripts/verify.py) checks the arithmetic and row integrity. These checks do not establish actual awards or independent out-of-sample performance.

[PJM monthly auction workbooks](https://www.pjm.com/pjmfiles/pub/account/auction-user-info/historical/index.html) · [PJM Data Miner](https://dataminer2.pjm.com/feed/da_hrl_lmps) · [Data Miner terms](https://apiportal.pjm.com/content/html_widgets/dhb6u.html)
