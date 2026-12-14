"""Independently verify tracked evidence without engine or market credentials."""

import csv
from datetime import datetime, timedelta, timezone
from hashlib import sha256
import json
from math import fsum, isclose, isfinite, sqrt
from pathlib import Path
import re
import shutil
from statistics import stdev
import subprocess
import sys


SHA = re.compile(r"[0-9a-f]{64}")
AUCTION = re.compile(r"\d{4}(0[1-9]|1[0-2])")
PJM_CALENDAR = re.compile(r"https://www\.pjm\.com/-/media/DotCom/markets-ops/ftr/ftr-allocation/"
                          r"ftr-market-schedule/\d{4}-ftr-arr-market-schedule\.xlsx")
WINDOWS_GIT = Path("C:/Program Files/Git")
WINDOWS_CA = WINDOWS_GIT / "mingw64/etc/ssl/certs/ca-bundle.crt"
PNL = "modeled_net_trading_pnl_usd"
FUNDING = "peak_modeled_funding_usd"
DRAWDOWN = "drawdown_from_prior_peak_usd"
FILLED = "modeled_filled_mwh"
SETTLEMENT = "congestion_settlement_usd"
ACQUISITION = "auction_acquisition_pnl_usd"
IMPACT = "modeled_price_impact_cost_usd"
FEES = "auction_fees_usd"
BRIDGE = (FILLED, SETTLEMENT, ACQUISITION, IMPACT, FEES)
VIEW_COLUMNS = (PNL, DRAWDOWN, *BRIDGE)
MONTHLY_COLUMNS = ("auction_month", *VIEW_COLUMNS, "proof_id")
SUMMARY_COLUMNS = ("first_auction_month", "last_auction_month", "auction_count",
                   "modeled_total_net_trading_pnl_usd", "modeled_annualized_net_trading_pnl_usd",
                   "annualized_pnl_sharpe", "max_auction_pnl_drawdown_usd", FUNDING, "proof_id")
HISTORICAL_MONTHS = tuple(f"{year}-{month:02d}" for year in range(2022, 2027)
                          for month in range(1, 12 if year == 2026 else 13))


def file_in(folder, name):
    path = folder / name
    if path.resolve().parent != folder.resolve() or not path.is_file():
        raise ValueError(f"Invalid evidence file {path}")
    return path


def timestamp(text):
    value = datetime.fromisoformat(text)
    if value.utcoffset() is None:
        raise ValueError(f"Timestamp is missing its timezone: {text}")
    return value


def verify_timestamp(digest, receipt):
    executable = shutil.which("openssl") or str(WINDOWS_GIT / "usr/bin/openssl.exe")
    trust = ["-CAfile", str(WINDOWS_CA)] if WINDOWS_CA.is_file() else ["-CApath", "/etc/ssl/certs"]
    subprocess.run([executable, "ts", "-verify", "-digest", digest, "-in", str(receipt), *trust],
                   check=True, capture_output=True, timeout=30)
    result = subprocess.run([executable, "ts", "-reply", "-in", str(receipt), "-text"],
                            check=True, capture_output=True, text=True, timeout=30)
    match = re.search(r"^Time stamp: (.+) GMT$", result.stdout, re.MULTILINE)
    if not match:
        raise ValueError(f"Missing signed UTC time in {receipt}")
    pattern = "%b %d %H:%M:%S.%f %Y" if "." in match[1] else "%b %d %H:%M:%S %Y"
    return datetime.strptime(match[1], pattern).replace(tzinfo=timezone.utc)


def load_schedule(root):
    schedule = json.loads((root / "proof" / "schedule.json").read_bytes())
    fields = {"opens", "cutoff", "closes", "results", "calendar_url", "calendar_sha256"}
    for auction, event in schedule.items():
        if (not AUCTION.fullmatch(auction) or event.keys() - {"paper", "strategy"} != fields
                or event.get("strategy") != ("c3_x5" if auction == "202701" else "c3_x4")
                or not SHA.fullmatch(event["calendar_sha256"])
                or not PJM_CALENDAR.fullmatch(event["calendar_url"])):
            raise ValueError(f"Invalid PJM schedule registration for {auction}")
        opened, cutoff, closed, results = (timestamp(event[key]) for key in ("opens", "cutoff", "closes", "results"))
        if not (opened < cutoff == closed - timedelta(hours=48) < closed <= results):
            raise ValueError(f"Invalid auction schedule chronology for {auction}")
    return schedule


def verify_row_proof(row, location):
    values = {key: value for key, value in row.items() if key != "proof_id"}
    encoded = json.dumps(values, sort_keys=True, separators=(",", ":"), allow_nan=False).encode("utf-8")
    if sha256(encoded).hexdigest() != row["proof_id"]:
        raise ValueError(f"Historical row proof mismatch at {location}")


def verify_monthly(folder, settled):
    series = {}
    equity = peak = drawdown = 0.0
    with (folder / "monthly.csv").open(encoding="utf-8", newline="") as stream:
        rows = csv.DictReader(stream)
        if tuple(rows.fieldnames or ()) != MONTHLY_COLUMNS:
            raise ValueError("Unexpected monthly CSV columns")
        for row in rows:
            if None in row or any(value is None for value in row.values()):
                raise ValueError("Invalid historical P&L row width")
            auction = row["auction_month"]
            verify_row_proof(row, f"monthly.csv auction {auction}")
            metrics = {key: float(row[key]) for key in VIEW_COLUMNS}
            pnl = metrics[PNL]
            equity += pnl
            peak = max(peak, equity)
            drawdown = min(drawdown, equity - peak)
            rounding = (len(series) + 1) * 0.005 + 1e-6
            if (auction in series or (auction in settled and row["proof_id"] != settled[auction])
                    or not all(isfinite(value) for value in metrics.values())
                    or not isclose(pnl, metrics[SETTLEMENT] + metrics[ACQUISITION] - metrics[FEES],
                                   rel_tol=0, abs_tol=0.00501)
                    or not isclose(metrics[DRAWDOWN], equity - peak, rel_tol=0, abs_tol=rounding)
                    or metrics[IMPACT] != 0 or metrics[DRAWDOWN] > 0 or any(metrics[key] < 0 for key in (FILLED, FEES))):
                raise ValueError(f"Invalid historical P&L row for {auction}")
            series[auction] = pnl
    months = [*HISTORICAL_MONTHS, *sorted(settled)]
    if list(series) != months:
        raise ValueError("Monthly P&L must contain all historical and verified settled paper auctions in order")

    with (folder / "summary.csv").open(encoding="utf-8", newline="") as stream:
        rows = csv.DictReader(stream)
        if tuple(rows.fieldnames or ()) != SUMMARY_COLUMNS:
            raise ValueError("Unexpected historical summary CSV columns")
        row = next(rows, None)
        if row is None or next(rows, None) is not None:
            raise ValueError("Historical summary must contain one row")
    if (None in row or any(value is None for value in row.values())
            or row["first_auction_month"] != months[0] or row["last_auction_month"] != months[-1]
            or int(row["auction_count"]) != len(months)):
        raise ValueError("Invalid historical summary row")
    verify_row_proof(row, "summary.csv row 2")
    values = [series[auction] for auction in months]
    total = fsum(values)
    mean = total / len(values)
    funding = float(row[FUNDING])
    # Monthly P&L is rounded to cents independently of the full-precision summary.
    dollar_tolerance = (len(values) + 1) * 0.005 + 1e-6
    expected = {"modeled_total_net_trading_pnl_usd": (total, dollar_tolerance),
                "modeled_annualized_net_trading_pnl_usd": (mean * 12, dollar_tolerance * 12 / len(values) + 0.005),
                "annualized_pnl_sharpe": (mean / stdev(values) * sqrt(12), 1e-6),
                "max_auction_pnl_drawdown_usd": (drawdown, dollar_tolerance)}
    if not isfinite(funding) or funding < 0 or any(
            not isclose(float(row[field]), calc, rel_tol=0, abs_tol=tolerance)
            for field, (calc, tolerance) in expected.items()):
        raise ValueError("Historical summary does not reconcile")
    return len(months)


def verify_status(schedule, committed, self_recorded):
    settled = {}
    for auction, event in schedule.items():
        paper = event.get("paper")
        if paper is None:
            if auction in committed:
                raise ValueError(f"Missing status for recorded auction {auction}")
            continue
        status = paper["status"]
        closed = timestamp(event["closes"])
        if status == "no_verified_seal":
            if (set(paper) != {"status", "checked_at"} or auction in committed
                    or not closed + timedelta(minutes=5) <= timestamp(paper["checked_at"]) <= datetime.now(timezone.utc)):
                raise ValueError(f"Invalid post-close status for {auction}")
            continue
        fields = {"status", "commitment_sha256"}
        if auction in self_recorded:
            fields.add("timestamp_kind")
            if paper.get("timestamp_kind") != "self_recorded":
                raise ValueError(f"Missing disclosure of self-recorded time for {auction}")
        if status == "settled":
            fields.update(("settlement_sha256", "monthly_proof_id"))
            month = f"{auction[:4]}-{auction[4:]}"
            if (month <= HISTORICAL_MONTHS[-1] or not SHA.fullmatch(paper["settlement_sha256"])
                    or not SHA.fullmatch(paper["monthly_proof_id"])):
                raise ValueError(f"Invalid settlement evidence for {auction}")
            settled[month] = paper["monthly_proof_id"]
        elif status not in {"sealed", "results_reconciled"}:
            raise ValueError(f"Unknown paper auction status for {auction}")
        if set(paper) != fields or auction not in committed or committed[auction] != paper["commitment_sha256"]:
            raise ValueError(f"No corresponding paper commitment for {auction}")
    return settled


def verify(root):
    schedule = load_schedule(root)
    committed = {}
    self_recorded = set()
    for file in sorted((root / "proof" / "commitments").glob("*.json")):
        value = json.loads(file.read_bytes())
        auction = value["auction"]
        if not AUCTION.fullmatch(auction) or file.stem != auction:
            raise ValueError(f"Invalid auction in {file}")
        if auction not in schedule or any(timestamp(value[key]) != timestamp(schedule[auction][key])
                                          for key in ("cutoff", "closes")):
            raise ValueError(f"Proof deadlines differ from the registered PJM schedule for {auction}")
        digest = value["commitment_sha256"]
        if (value.get("strategy") != schedule[auction]["strategy"]
                or value.get("late_strategy_change") is not (auction == "202701")
                or "timestamp_kind" in value):
            raise ValueError(f"Strategy disclosure or independent timestamp missing for {auction}")
        if not SHA.fullmatch(digest):
            raise ValueError(f"Invalid commitment in {file}")
        if value.get("timestamp_kind") == "self_recorded":
            fields = {"auction", "cutoff", "closes", "sealed_at", "commitment_sha256", "timestamp_kind"}
            if set(value) != fields or file.with_suffix(".tsr").exists():
                raise ValueError(f"Conflicting evidence types for {auction}")
            recorded = timestamp(value["sealed_at"])
            if not timestamp(value["cutoff"]) <= recorded < timestamp(value["closes"]) or recorded > datetime.now(timezone.utc):
                raise ValueError(f"Invalid declared recording time for {auction}")
            self_recorded.add(auction)
            committed[auction] = digest
            continue
        if "timestamp_kind" in value or value.get("receipt_file") != f"{auction}.tsr":
            raise ValueError(f"Invalid signed receipt reference for {auction}")
        receipt = file_in(file.parent, value["receipt_file"])
        if sha256(receipt.read_bytes()).hexdigest() != value["receipt_sha256"]:
            raise ValueError(f"Timestamp receipt changed for {auction}")
        signed_at = verify_timestamp(digest, receipt)
        if not (timestamp(value["cutoff"]) <= timestamp(value["sealed_at"])
                <= signed_at == timestamp(value["witnessed_at"]) < timestamp(value["closes"])):
            raise ValueError(f"Signed timestamp chronology failed for {auction}")
        committed[auction] = digest
    core = root / "data" / "core"
    if any(core.rglob("*.json")):
        raise ValueError("Core auction data is published as CSV")
    if (core / "status.csv").exists():
        raise ValueError("Paper auction status belongs in the registered schedule")
    settled = verify_status(schedule, committed, self_recorded)
    if committed.get("202701") != "4603d738910bdfcf730cbbae5a8daa2dd5a366e3af23ab0658a921a8b9c49e7a":
        raise ValueError("January must match the replacement C3 x5 commitment")
    count = verify_monthly(core, settled)
    print(f"Record verified. Historical auctions: {count - len(settled)}. Settled paper auctions: {len(settled)}. "
          f"Signed commitments: {len(committed) - len(self_recorded)}. "
          f"Self-recorded commitments without independent time verification: {len(self_recorded)}")


if __name__ == "__main__":
    try:
        verify(Path(__file__).resolve().parents[1])
    except (ValueError, KeyError, OSError, subprocess.SubprocessError) as error:
        sys.exit(str(error))
