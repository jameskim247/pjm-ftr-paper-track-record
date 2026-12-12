# Risk

The risk record uses the same Depth 50 MW portfolio, median endpoint participation and total directional purchase limit as the main track record.

- [Risk and stress tests](stress.md) explains the loss, recovery, storm exposure and funding results.
- [Case summary](stress.csv), [October–November 2025 comparison](stress_monthly.csv) and [December 2022 delivery days](stress_daily.csv) contain the results and cost components behind both cases.
- [Stress details](stress_details.csv) contains the cumulative P&L path, congestion before payout adjustments, separate bid and holder fees, and execution diagnostics. Match `period` to `auction_month` for the monthly case or to `delivery_date_ept` for Elliott. `in_case_window` identifies the rows included in the case totals.
- [Daily modeled funding](funding.csv) shows reserved credit, delivery loss stress, mark-to-auction, modeled equity shortfall and total requirement.

Net trading P&L equals congestion settlement plus auction acquisition P&L, less auction fees. A positive `auction_acquisition_pnl_usd` is a credit to the book. `drawdown_from_prior_peak_usd` is zero at the running peak and negative below it. For the monthly case, the peak uses the full auction history. For Elliott, the peak uses the December daily curve, starting at zero.

The matching public award columns in the detail file describe modeled fills and modeled P&L on products with a matching published buy award. They measure exposure to the fill assumption.

Each CSV row has a SHA-256 `proof_id` calculated from its other published fields using the core record's row format. The verifier checks every digest and reconciles the risk figures to the core record. [Risk verifier](../../scripts/verify_risk.py)

See the [core summary](../core/summary.csv) for the full-period benchmark and the [auction record guide](../core/README.md) for the accounting convention.
