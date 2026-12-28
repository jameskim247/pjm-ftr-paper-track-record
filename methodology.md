# PJM FTR | Historical methodology

Version 2026.12-r2 covers 47 calendar months from January 2023 through November 2026. This is a retrospective simulation. No forward result enters the figures.

## December 28 correction

The [prior method](https://github.com/jameskim247/pjm-ftr-paper-track-record/tree/425f7aff21c20b4de201929d1d0889c4159619dd) let an auction's own price availability affect some selections. Later records could also change tied rankings and the assignment of simulated values. We excluded current auction outcomes from decisions, broke ties within each auction by product class, source and sink, and limited the simulation input to records available at each cutoff. We kept the strategy, risk parameters, calendar, account and scoring rules fixed.

The SHA-256 digest of the private evaluation plan is `ac9905f9b3ab2ce23ccceecf8c4956f1a6161ac50a04c548560d202320918e48`. We timestamped it before computing the corrected results. Internal runs on two systems matched for all 48 auction decisions, including the opening auction in December 2022, later deliveries and the open positions carried between auctions. The first paper auction starts with no earlier positions. A digest alone cannot demonstrate that source files were available historically or validate actual execution.

## Trading results

A model estimates awards and the resulting auction costs. It allows partial awards and changes to prices. These are estimates of execution. The model cannot prove simultaneous network feasibility. For each delivery we multiply awards by congestion settlement less modeled auction price, the recorded payout reduction and applicable per-unit fees. We subtract recorded bid charges including those on unfilled orders. No second impact charge is added. The charges follow the frozen ledger. Any later fee, funding or settlement revision needs a new reconciliation and release. No corporate overhead or return on idle cash is included.

Calendar months with no exposure remain in the sample. Annualized trading P&L is 12 times average monthly P&L. Sharpe uses monthly sample deviation, a zero trading hurdle and the square root of 12. Monthly drawdown measures the fall from the highest cumulative month-end close, starting at zero. Annual drawdowns reset in January. Partial-year returns are unannualized. Download amounts retain extra decimals to support aggregation.

Some auctions lack a usable bid file. We estimated competition from earlier observations for eight of the 48 auctions. For 37 modeled awards without direct settlement values we retained the earlier proxy method. Published prices do not establish the volume an entrant would win. Per-order exports use six significant digits. We aggregate these ledgers and retain six decimal places in the monthly file. The weakest rolling twelve months earned $200,729. Setting the best month to zero leaves $969,205 per year.

## Capital and stress

We report trading ROC on the fixed $3,900,000 study budget for comparability. The budget fails the historical loss check. Applying January 2026 congestion to January 2025 positions gives a modeled loss of $2,258,298, or 57.91% of that budget. The limit was 50%. This is a hypothetical shock. The positions and that congestion occurred a year apart.

The study calls for covering twice the worst replayed loss, rounded up to the next $100,000, as well as collateral and drawdown reserves. This calls for $4,600,000 and implies 24.00% annual ROC, below the 25% objective. Counting only half the gains that offset losses increases the indicated budget to $5,300,000 and reduces ROC to 20.83%. These are research estimates. PJM has not determined this account's credit requirement.

In the thinner market simulation, we reduce positive monthly net results by 20% after estimating the effect of less liquidity. This produces annualized P&L of $741,623, Sharpe of 1.54 and ROC of 19.02% on the original budget. The weakest twelve months earned $49,740. More severe losses are possible.

A separate timing reconstruction estimates a decline of -$710,947 from January 23 through February 9, 2026. It estimates a decline of -$793,344 from October 30, 2025 through February 9, 2026 under stress. It uses observed delivery profiles where available and aligns each profile to the frozen monthly settlement. For unresolved profiles it allocates the monthly amount by product hours. All modeled awarded energy in these two intervals has timing data. Missing profiles elsewhere can conceal a deeper loss. The thinner market estimate exceeds 20% of the original budget. The public drawdown series uses month ends only.

## Selection uncertainty

We applied the same three-month block sign test to 47 months, including all 65,536 combinations of signs. We compared the corrected series with the maximum standardized result across the previous 484 trials plus the corrected one. The adjusted result was 3,702 of 65,536, or **5.65%**, above the 5% limit. Replacing the previous series gives the same percentage. The previous result was 4.75%. This test depends on the recorded trials and block assumptions. It cannot establish the probability of future profit.

## Record policy

The strategy was selected using the same history. The replay checks accounting and decision timing. It does not provide independent out-of-sample evidence.

Only this version is eligible for future observations. A prospective result requires a timely commitment for the same decision rule, independently verified inputs, a matching order digest and a reconciled delivery ledger. A missed decision stays missing. Any revised settlement needs a dated correction. [Commitments](commitments.csv) has only its header until publishable evidence exists.

[Data guide](data/README.md) · [All markets](https://github.com/jameskim247/currentiq-ftr-trading)
