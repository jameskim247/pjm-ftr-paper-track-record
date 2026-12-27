# PJM FTR · Data guide

All amounts use US dollars. Returns are decimal fractions. Negative drawdowns measure declines from the running high.

- [Monthly](strategies/core/monthly.csv) is the authoritative simulation by delivery month. An empty proof field indicates historical reconstruction.
- [Annual](strategies/core/annual.csv) includes partial years and resets the drawdown calculation each January.
- [Performance](strategies/core/performance.csv) reports full-period and annualized metrics.
- [Capital](strategies/core/capital.csv) records modeled funding and the denominator used for returns.
- Daily and weekly files are omitted because complete delivery-day attribution is unavailable. No monthly amount has been divided into synthetic days.

Only 78.34% of awarded energy has independently reconstructed delivery timing. The chart and drawdowns use month-end observations. Unobserved intramonth losses may be larger.

[Methodology](../methodology.md) · [Commitments](../commitments.csv) · [File checksums](../release.json)

Run `python3 -IB scripts/verify.py` from the repository root to check the downloaded files and recalculate the results.
