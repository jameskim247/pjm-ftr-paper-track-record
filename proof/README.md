# Proofs

Commitments use SHA-256 over the exact private decision bytes prefixed by a 32-byte random salt. The original RFC 3161 timestamp response accompanies each published digest. The verifier checks the signature against trusted root certificates, verifies the signed digest and time, and checks chronology against the auction close.

The [registered schedule](schedule.json) records the PJM calendar workbook URL and SHA-256 for each auction. The verifier checks each receipt against the registered bid close and the 48-hour strategy cutoff. The registration is available for inspection independently of the paper commitment.

The schedule also records each paper auction's milestone, the commitment digest, and, after settlement, the hashes of the private settlement calculation and the published monthly row. A post-close absence check records its check time. All finalized aggregate P&L is reported in the [same core tables](../data/core/).

Corrections are appended as separate revisions that reference the original evidence.
