# Verifying C3

Run from the repository root with Python 3.11 or newer and OpenSSL with trusted CA certificates.

~~~sh
python scripts/verify.py
python scripts/verify_risk.py
~~~

These commands verify row digests, accounting, summary statistics, funding and stress tables. Each commitment is checked against the PJM schedule and RFC 3161 time stamp. The replacement January digest is pinned.

The commitment hashes a private 32-byte random salt followed by the decision JSON, including strategy, quantities, limits and input hashes. A receipt proves when the digest existed. Confirming the orders and strategy requires opening the private decision. CSV hashes protect arithmetic integrity and do not establish pre-bid timing.

January C3 ×5 replaced a withdrawn paper decision. The original strategy cutoff was December 13 at 17:00 Eastern. The replacement was timestamped December 14 at 18:34:38 Eastern before the December 15 close at 17:00 Eastern. This was a late strategy change. Older receipts remain in Git history only. Subsequent auctions use C3 ×4.
