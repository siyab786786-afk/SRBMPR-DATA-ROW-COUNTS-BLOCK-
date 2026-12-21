# SRBMPR Daily Market Data Audit
Each run checks Binance Spot BTCUSDT from 00:00 to 01:00 UTC. The workflow is
scheduled at 01:17 UTC (05:17 Dubai time) and supports manual runs for a completed
UTC date. Scheduled GitHub runs may be delayed. Dated reports are never overwritten.
BTCUSDT is the only symbol during the first week and remains the only symbol
unless separately expanded. The original 21 December sample is unchanged.

The check compares 12 closed five-minute candles with the exchange's
one-hour candle and compares the close with the last returned aggregate trade
in the final five seconds. It uses one exchange's public market-data endpoint,
not an independent second source. If the endpoint or closing witness is
unavailable, the result cannot be verified. A mismatch is not an accusation.

Run from the repository root:
```sh
python3 evidence/daily-audit/audit.py --date 2026-12-21 --output /tmp/srbmpr-results
```
Exit codes: 0 matched, 1 mismatch, 2 could not verify. No credentials are required.
A completed capture generates a dated English Markdown report and a detached
SHA-256 checksum. The audit commits only reports and checksums, not raw source data.
Verify the checksum offline from the downloaded report's folder with
`sha256sum -c <report>.sha256`; rerunning the source comparison requires the
exchange endpoint. Nothing here is signed, Bitcoin-timestamped, or posted to social media.
