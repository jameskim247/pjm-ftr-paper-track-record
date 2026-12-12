# Depth 50 MW | Verification

The current performance ledger contains historical simulations. Each row digest checks the published fields. It cannot establish when a historical decision was made.

## Previous paper program

The existing calendar and any associated receipts relate to the earlier strategy. The verifier permits evidence of those decisions and prevents their P&L entering the Depth series. [Release status](../STATUS.md)

Commitments use SHA-256 over the exact private decision bytes prefixed by a 32-byte random salt. The engine requests an RFC 3161 timestamp automatically. When a signed response is available, the verifier checks the signature, digest and time against the registered window.

If no provider returns a usable response, the engine records the digest with `timestamp_kind` set to `self_recorded` in the auction manifest and schedule. That record has no receipt or independently verified time. The verifier checks its format, schedule and declared time only. A self-recorded digest alone cannot establish when the private decision existed.

The [registered schedule](schedule.json) records the PJM calendar workbook URL and SHA-256 for each auction. The verifier checks each declared decision time against the registered bid close and the 48-hour strategy cutoff. The registration is available for inspection independently of the paper commitment.

The schedule also records each paper auction's milestone, the commitment digest. A post-close absence check records its check time.

Corrections are appended as separate revisions that reference the original evidence.
