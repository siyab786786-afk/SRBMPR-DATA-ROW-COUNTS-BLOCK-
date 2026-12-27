# SRBMPR — Archived Chart Observations and Historical Source Reconciliation | Case 002

**Audit date:** 28 December 2026, Dubai  
**Siyab Raheman Gulwadi Abbushet — Founder & Framework Developer**  
**Raziya Raheman — Co-Founder & Time Researcher**

## Executive finding

Five archived TradingView BTC/USDT weekly charts bearing OKX venue and 1 July 2026 capture labels (UTC+05:30) were recovered unchanged from a private research email attachment. We matched their printed capture minute to the same venue's official BTC-USDT historical one-minute data. All five printed prices are within their matching minute's low–high interval, and the first equals the corresponding minute open. A reconstruction using only already-completed hourly and minute candles matches the weekly open, high and low shown in the chart series.

The archive is evidence of observations compatible with the historical price feed, not an authenticated creation timestamp, executed order or proof of prediction.

## Point-in-time reconciliation

Chart time is the displayed UTC+05:30 label converted to UTC. The displayed price is the then-current weekly candle close, not necessarily the completed one-minute close. The exchange data are historical closed M1 bars.

| Chart label (1 July, UTC+05:30) | UTC time (30 June 2026) | Displayed price | Exchange M1 low | Exchange M1 high | Within range |
|---|---|---:|---:|---:|---|
| 01:47 | 20:17 | 58,844.4 | 58,819.7 | 58,868.5 | Yes |
| 02:08 | 20:38 | 58,707.6 | 58,685.1 | 58,717.7 | Yes |
| 02:13 | 20:43 | 58,706.4 | 58,699.5 | 58,708.2 | Yes |
| 02:15 | 20:45 | 58,664.9 | 58,647.7 | 58,672.8 | Yes |
| 02:19 | 20:49 | 58,777.9 | 58,726.0 | 58,795.9 | Yes |

Using the UTC weekly opening boundary, 29 June 2026 00:00 UTC through 30 June 19:59, all 44 hourly candles were present and closed. For each observation we added only completed minutes from 20:00 up to, but not including, its displayed minute. Running open = 59,575.8, high = 60,789.4, low = 58,200.0 in all five cases. The final closed weekly bar is a different measurement and was not substituted for that running candle.

## Archival cross-check of the original 18 research windows

An original Excel workbook attached to correspondence dated 26 August 2026, covering observations from March 2024 through July 2026, was recovered without modifying its bytes. Results of the read-only audit:

- 191,502 total structured rows across monthly, weekly and daily sheets; 102,947 unique timestamp labels across the three, so the row total is not a unique market-event count.
- 22,912 timestamps common to all three sheets; exact OHLC equality at all 22,912.
- 8,632 swing-ledger IDs; 8,632 corresponding distribution IDs. Entry time, price and direction matched exactly for every ID. Four repeated entry timestamp labels are not automatically duplicate trades.
- Original B01–B18 register: 9,720 observed 10-minute rows. 8,342 rows share exactly matching unzoned timestamp labels and OHLC values with the workbook; 1,378 are outside its structured-sheet coverage.
- All 385 nominal missing 10-minute slots in the frozen windows remain missing in the recovered workbook; none artificially filled.
- The original B01–B18 windows are dated 2024–2025, so the July 2026 chart observations are separate evidence, not relabeled as one of those blocks.
- The workbook's underlying market venue and timezone are not independently authenticated by the internal agreement. Its readme explicitly leaves formal Entry, Stop Loss and Target rules unresolved. No actual execution or performance certification is claimed.

## Reproducibility

1. Use the [OKX market-data API documentation](https://www.okx.com/docs-v5/en/).
2. Fetch the [44 preceding hourly bars](https://www.okx.com/api/v5/market/history-candles?instId=BTC-USDT&bar=1H&after=1782849600000&limit=44) and [60 minute bars](https://www.okx.com/api/v5/market/history-candles?instId=BTC-USDT&bar=1m&after=1782852900000&limit=60), sort timestamps, verify continuous coverage and require confirm=1.
3. Filter each capture minute by start timestamp, verify low ≤ displayed price ≤ high. For the running weekly O/H/L, aggregate completed hourly bars plus minutes strictly earlier than the capture minute.
4. For archive cross-check, key the three structure sheets and original block rows on exact timestamp text (parsed without inventing any timezone); compare OHLC, count overlaps, missing slots and differences. The private original workbook, source screenshots and data are retained, not publicly redistributed. A reviewer may request a permitted validation sample.

**Original workbook SHA-256**: `b80804719d0e8ead980b5b10f130528f4de625826f227490175fbed8474bd8e8`  
**Original image manifest SHA-256**: `514953f97df42d1f4ce09db8a86ae74a237a8c1b81321d817250e543154fd5d7`  
**Reconciliation JSON SHA-256**: `5483ce762b0e7ad32bfffeb2328fdbc3d58d42287002ad2d8d94d10371ae85f1`

## Conclusion

The observed five chart snapshots pass the defined venue- and minute-specific price-range test; the independently compared archive tables agree on the overlaps. Neither result proves a forecasting model, a submitted or filled trade, or universal accuracy. Original files and missing intervals remain preserved. A prospective, frozen set of fully defined Entry/SL/Target rules and native order records is required for execution evaluation.

**Educational research only. Who validates the validator?**
