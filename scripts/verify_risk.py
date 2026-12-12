"""Check the aggregate historical risk tables against the core track record."""

import csv
from datetime import date, timedelta
from math import fsum, isclose, isfinite
from pathlib import Path

from verify import (ACQUISITION, BRIDGE, DRAWDOWN, FEES, FILLED, FUNDING, IMPACT, MONTHLY_COLUMNS,
                    PNL, SETTLEMENT, SUMMARY_COLUMNS, VIEW_COLUMNS, verify_row_proof)


CASE_COLUMNS = ("case_id", "time_axis", "window_start", "window_end", "display_start", "display_end",
                "observations", PNL, "max_window_drawdown_usd", "worst_period", "worst_period_pnl_usd",
                *BRIDGE, "december_delivery_net_trading_pnl_usd", "december_delivery_modeled_filled_mwh", "proof_id")
DETAIL_COLUMNS = ("case_id", "time_axis", "period", "in_case_window", "modeled_submitted_mwh",
                  "raw_congestion_pnl_usd", "bid_fees_usd", "holder_fees_usd", "modeled_cumulative_pnl_usd",
                  "submitted_order_count", "modeled_filled_mwh_on_matching_public_award_products",
                  "modeled_pnl_usd_on_matching_public_award_products", "endpoint_price_coverage", "proof_id")
FUNDING_COLUMNS = ("date", "reserved", "loss", "mta", "settled", "requirement", "equity_shortfall", "proof_id")
WINDOWS = {"elliott": ("delivery_day_ept", "2022-12-23", "2022-12-26"),
           "oct_nov_2025": ("auction_month", "2025-10", "2025-11")}
WINDOW_COUNTS = {"elliott": 4, "oct_nov_2025": 2}


def read(path, columns):
    with path.open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        rows = list(reader)
        if tuple(reader.fieldnames or ()) != columns or any(None in row or None in row.values() for row in rows):
            raise ValueError(f"Unexpected columns or row width in {path.name}")
        for line, row in enumerate(rows, start=2):
            verify_row_proof(row, f"{path.name} row {line}")
        return rows


def matches(value, expected, tolerance=0.0002):
    return isclose(float(value), expected, rel_tol=0, abs_tol=tolerance)


def check_case(summary, panel, details, dates, axis):
    case_id = summary["case_id"]
    expected_axis, start, end = WINDOWS[case_id]
    if (expected_axis != axis or summary["time_axis"] != axis
            or (summary["window_start"], summary["window_end"]) != (start, end)):
        raise ValueError(f"Unexpected risk window for {case_id}")
    active = []
    for row in panel:
        period = row[dates]
        included = start <= period <= end
        detail = details[(case_id, period)]
        if (detail["time_axis"] != axis or detail["in_case_window"] != str(included)
                or any(not isfinite(float(row[key])) for key in VIEW_COLUMNS)
                or not matches(row[PNL], fsum(float(row[key]) for key in (SETTLEMENT, ACQUISITION))
                               - float(row[FEES]))
                or float(row[IMPACT]) != 0
                or not matches(row[FEES], fsum(float(detail[key]) for key in ("bid_fees_usd", "holder_fees_usd")))):
            raise ValueError(f"Risk observation does not reconcile for {case_id} {period}")
        if included:
            active.append(row)
    periods = [row[dates] for row in panel]
    if (periods != sorted(set(periods)) or len(active) != WINDOW_COUNTS[case_id]
            or (active[0][dates], active[-1][dates]) != (start, end)
            or int(summary["observations"]) != len(active)
            or (summary["display_start"], summary["display_end"]) != (periods[0], periods[-1])):
        raise ValueError(f"Risk period coverage differs for {case_id}")
    equity = peak = drawdown = 0.0
    for row in active:
        equity += float(row[PNL])
        peak = max(peak, equity)
        drawdown = min(drawdown, equity - peak)
    worst = min(active, key=lambda row: float(row[PNL]))
    if (any(not matches(summary[key], fsum(float(r[key]) for r in active)) for key in (PNL, *BRIDGE))
            or not matches(summary["max_window_drawdown_usd"], drawdown)
            or summary["worst_period"] != worst[dates] or not matches(summary["worst_period_pnl_usd"], float(worst[PNL]))):
        raise ValueError(f"Risk summary does not reconcile for {case_id}")


def verify(root):
    core = root / "data/core"
    risk = root / "data/risk"
    monthly = {row["auction_month"]: row for row in read(core / "monthly.csv", MONTHLY_COLUMNS)}
    benchmark = read(core / "summary.csv", SUMMARY_COLUMNS)[0]
    cases = read(risk / "stress.csv", CASE_COLUMNS)
    vintage = read(risk / "stress_monthly.csv", MONTHLY_COLUMNS)
    daily = read(risk / "stress_daily.csv", ("delivery_date_ept", *VIEW_COLUMNS, "proof_id"))
    detail_rows = read(risk / "stress_details.csv", DETAIL_COLUMNS)
    details = {(row["case_id"], row["period"]): row for row in detail_rows}
    funding = read(risk / "funding.csv", FUNDING_COLUMNS)
    expected_details = ({("elliott", row["delivery_date_ept"]) for row in daily}
                        | {("oct_nov_2025", row["auction_month"]) for row in vintage})
    if (len(cases) != len(WINDOWS) or {row["case_id"] for row in cases} != WINDOWS.keys()
            or len(details) != len(detail_rows) or details.keys() != expected_details):
        raise ValueError("Missing or duplicate historical stress case")
    equity = peak = 0.0
    checkpoints = {}
    for auction, row in sorted(monthly.items()):
        equity += float(row[PNL])
        peak = max(peak, equity)
        checkpoints[auction] = (equity, equity - peak)
    # Core P&L is rounded to cents independently of the aggregate risk tape.
    tolerance = (len(monthly) + 1) * 0.005 + 1e-6
    for row in vintage:
        auction = row["auction_month"]
        cumulative, drawdown = checkpoints[auction]
        detail = details[("oct_nov_2025", auction)]
        core_row = monthly[auction]
        if (not matches(row[PNL], float(core_row[PNL]), 0.005001)
                or any(row[key] != core_row[key] for key in (DRAWDOWN, *BRIDGE))
                or not matches(detail["modeled_cumulative_pnl_usd"], cumulative, tolerance)
                or not matches(row[DRAWDOWN], drawdown, tolerance)):
            raise ValueError("Vintage P&L differs from the core record")
    unique_days = [date.fromisoformat(row["delivery_date_ept"]) for row in daily]
    if unique_days != [date(2022, 12, 1) + timedelta(days=i) for i in range(31)]:
        raise ValueError("Elliott daily coverage is incomplete")
    equity = peak = 0.0
    for row in daily:
        detail = details[("elliott", row["delivery_date_ept"])]
        equity += float(row[PNL])
        peak = max(peak, equity)
        if (float(detail["endpoint_price_coverage"]) != 1
                or not matches(detail["modeled_cumulative_pnl_usd"], equity)
                or not matches(row[DRAWDOWN], equity - peak)):
            raise ValueError("Elliott coverage, cumulative P&L or drawdown does not reconcile")
    for case in cases:
        if case["case_id"] == "elliott":
            check_case(case, daily, details, "delivery_date_ept", "delivery_day_ept")
            if (not matches(case["december_delivery_net_trading_pnl_usd"], fsum(float(row[PNL]) for row in daily), 0.0051)
                    or not matches(case["december_delivery_modeled_filled_mwh"], fsum(float(row[FILLED]) for row in daily))):
                raise ValueError("December delivery totals differ from the monthly benchmark")
        else:
            check_case(case, vintage, details, "auction_month", "auction_month")
    components = ("reserved", "loss", "mta", "equity_shortfall")
    funding_days = [date.fromisoformat(row["date"]) for row in funding]
    if (not funding_days
            or funding_days != [funding_days[0] + timedelta(days=i) for i in range(len(funding))]
            or any(not matches(row["requirement"], fsum(float(row[key]) for key in components)) for row in funding)
            or not matches(benchmark[FUNDING], max(float(row["requirement"]) for row in funding), 0.005001)):
        raise ValueError("Funding components or peak differ from the core record")
    print(f"Verified {len(cases)} stress cases, {len(daily)} delivery days and {len(funding)} funding observations")


if __name__ == "__main__":
    verify(Path(__file__).resolve().parents[1])
