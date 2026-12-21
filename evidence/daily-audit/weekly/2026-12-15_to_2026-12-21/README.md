# SRBMPR | Seven-Day BTCUSDT Evidence Sample

Seven dated Binance Spot snapshots: 15–21 December 2026, 00:00–01:00 UTC per day.
This is seven sampled hours, not seven days of continuous market coverage.

| UTC date | Result |
| --- | --- |
| 2026-12-15 | Matched |
| 2026-12-16 | Matched |
| 2026-12-17 | Matched |
| 2026-12-18 | Matched |
| 2026-12-19 | Matched |
| 2026-12-20 | Matched |
| 2026-12-21 | Matched |

Open the CSV without an exchange account. Once downloaded, inspect the derived results and check the file checksum offline.
Repeating the exchange comparison requires access to the linked source. No raw exchange data is included.

For each window the verifier expects twelve consecutive five-minute candles, compares their OHLC rollup with the venue’s hourly candle, and checks the close against the last returned trade in the final five seconds. A missing source or a saturated trade response is not a pass.

Matched means the implemented checks agreed within the same venue. It does not mean independent verification, a complete trade reconstruction, or proof of trading results.

Offline file integrity: from this directory run `sha256sum -c SHA256SUMS.txt`. The checksum is not a digital signature or a timestamp.

The authored sample is free for noncommercial education and independent verification. Commercial reuse requires SRBMPR permission. No rights in third-party source data are granted.
