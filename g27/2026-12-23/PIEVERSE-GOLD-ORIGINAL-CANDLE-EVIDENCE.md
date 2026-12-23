# G27 | PIEVERSE and Gold — Original Candle Evidence

**Research release date:** 23 December 2026  
**Time reference:** UTC; Dubai GST = UTC+04:00. End times are exclusive.  
**Status:** Source candle continuity and OHLC reconciliation verified; independently reproducible Micro Open and exact 1:1 behavior remain unverified.

## 1. Verified native minute datasets

| Source / independent instrument | UTC first source minute | UTC end (exclusive) | Native 1-minute rows | Internal missing / duplicate minute timestamps |
|---|---|---|---:|---:|
| Bybit Spot PIEVERSEUSDT | 2025-11-14 13:00 | 2026-12-23 02:00 | 581,100 | 0 / 0 |
| Bybit Spot XAUTUSDT | 2025-11-14 00:00 | 2026-12-23 02:00 | 581,880 | 0 / 0 |
| Bybit Linear Perpetual XAUTUSDT | 2025-04-03 11:39 | 2025-09-01 00:00 | 216,741 | 0 / 0 |
| **Total across three distinct datasets** | — | — | **1,379,721** | — |

This total is an aggregate of separate market instruments and observation windows, not a count of trades, unique cross-market timestamps, market behaviors, or successful executions. No original row was manufactured to fill a gap.

Native exchange reconciliation:

- **PIEVERSE Spot:** 404/404 completed daily OHLC candles match when reconstructed from the native minute candles. 136,489 original minute rows have zero volume and perfectly flat OHLC; these rows were preserved, not treated as executed trades. 444,611 rows have nonzero volume.
- **Gold Spot:** 9,698/9,698 hourly OHLC candles, 3,233/3,233 three-hour comparisons and 404/404 complete daily OHLC candles reconcile. The cutoff daily container is partial. The three-hour comparison uses minute-derived and hourly-derived aggregates, not an independent native three-hour exchange endpoint.
- **Gold Linear Perpetual:** 3,613/3,613 hourly and 151/151 daily OHLC candles reconcile, including the partial listing hour/day. The first native minute is 2025-04-03 11:39 UTC. Instrument launch metadata is not proof that a minute exists earlier; no unreturned pre-first-minute bars have been fabricated.

## 2. PIEVERSE: three nonoverlapping reference partitions

All boundaries below are original **minute starts**, not an assertion of identified native Micro Open Zero. Reference partitions are separate from the overlapping chart-window views.

| Reference | Native minute count | First source-minute Open | Next source-minute Open | Observed low | Distinct partition high |
|---|---:|---:|---:|---:|---:|
| 01 | 215,742 | 0.02000 | 0.14891 | 0.02000 | 1.02193 |
| 02 | 287,285 | 0.3984 | 0.3983 | 0.3971 | 2.0366 |
| 03 | 78,073 | 0.9576 | 0.9552 | 0.9459 | 5.3625 |
| **Total** | **581,100** | — | — | — | — |

The first and second original chart-window views overlap in April. This nonoverlapping partition is a chronological evidence organization, not a validated structural behavior or a claim that the low is the original Open. In particular, the third anchor's observed low is 0.9459 while that source minute opens at 0.9576.

Observed reference price anchors:

| Source price | Minute start (UTC) |
|---:|---|
| 0.0200 | 2025-11-14 13:00 |
| 1.7700 | 2026-04-20 05:00 |
| 0.3971 | 2026-04-13 08:42 |
| 2.0366 | 2026-09-21 12:58 |
| 0.9459 | 2026-10-29 20:47 |
| 5.3625 | 2026-11-22 10:12 |

1.7700 belongs to an overlapping chart reference view, not the first nonoverlapping partition's high. The minute time is the candle start, not necessarily the instant a particular transaction occurred.

## 3. Gold: instrument identity and screenshot-reference check

The historical Gold screenshot is **XAUTUSDT Linear Perpetual**, not XAUTUSDT Spot and not a traditional XAUUSD feed. In the specified 2025 interval, exchange-native source minutes independently locate the screenshot extremes:

| Observed price | Minute start UTC | Dubai GST |
|---:|---|---|
| 2,978.9 | 2025-04-07 00:42 | 2025-04-07 04:42 |
| 3,526.0 | 2025-04-22 06:18 | 2025-04-22 10:18 |

Marked 7-, 19-, and 126-bar windows are chart annotations; the meaning or structural behavior assigned to those ruler spans has not been certified. The independent Gold Spot study must not be combined with the perpetual source.

## 4. Methodology, limits and reproducibility

1. Retrieve original public Bybit V5 minute klines by category and symbol, preserving timestamp, Open, High, Low, Close, volume, and turnover. Sort by source minute timestamp; check duplicates, internal timestamp continuity and OHLC consistency.
2. Reconstruct larger UTC-aligned time containers from returned minute candles, keeping listing/cutoff boundary partials separate. Reconcile available native daily and hourly candles. Derived aggregates are not independent raw transactions.
3. Keep every source minute, including zero-volume minutes; preserve chart reference price extrema and source boundaries separately from original Open values. Do not equate price extremes with Micro Open Zero.
4. Historical individual transaction and second-level archives were **not recovered** in this study. The archive page returned HTTP 403 in the research environment. The recent-trade API returned only limited, separately recorded snapshots. Neither snapshots nor 1-minute candles establish complete historical second-by-second sequences or trade order.
5. Do not infer exact 1:1 completion counts, Entry/SL/Target, financial performance, trades, mining, on-chain issuance, or outcomes from these row counts. Further assessment needs actual original micro timestamps and the frozen SRBMPR rule definitions.

**Public aggregate evidence only:** This release deliberately does not redistribute the complete exchange-row archives or publish private account details. The original research files remain separately retained.

### Official exchange sources

- [Bybit V5 Kline data](https://bybit-exchange.github.io/docs/v5/market/kline)
- [Bybit V5 recent public trades](https://bybit-exchange.github.io/docs/v5/market/recent-trade)
- [Bybit V5 instrument information](https://bybit-exchange.github.io/docs/v5/market/instrument)
- [Bybit public historical market data](https://www.bybit.com/en/derivative-activity/history-data)

SRBMPR / G27 — market-data research and education. No trading or investment recommendation.
