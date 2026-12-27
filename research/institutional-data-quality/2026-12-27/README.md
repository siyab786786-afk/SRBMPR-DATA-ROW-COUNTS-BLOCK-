# SRBMPR Institutional Market Data Quality | Case 001
**As-of 27 December 2026, Dubai | Read-only research evidence**

**Siyab Raheman Gulwadi Abbushet — Founder & Framework Developer**  
**Raziya Raheman — Co-Founder & Time Researcher**

## Executive finding
A fully populated market-data feed is not necessarily semantically equivalent to another aggregation of the same feed. In a Binance Spot ZECUSDT historical archive covering **635 closed UTC days** (2025-04-01 to 2026-12-27 exclusive), every expected five-minute and hourly timestamp was present, yet four hourly candles differed under a naive all-five-minute aggregation. The archived reconciliation was 15,236/15,240 strict H1 matches, 3,809/3,810 H4 matches, and 635/635 daily matches. This is a venue-specific historical data-quality examination, not a claim of an exchange error.

### Independent recheck of the four exception hours
We recomputed from 12 preserved API response files spanning 1m, 5m and native 1h, 292 source rows total. All 12 file SHA-256 values matched the existing manifest; all 12 timestamp grids and close boundaries matched the expected 60/12/1 rows. Every first five-minute interval had zero trades. Trade-active aggregation from 1m and 5m reconciled all nine measured fields to native H1 for all four windows, while the original all-interval comparison stayed different. No source rows edited.

| UTC start | First trade-active minute offset (seconds) | Naive opening difference (bps) | Open-to-close return difference (bps) | Strict mismatch fields |
|---|---:|---:|---:|---|
| 2025-07-26 03:00 | 300 | -2.4546 | +2.4480 | open |
| 2025-08-02 23:00 | 300 | +25.4309 | -25.3879 | open, high |
| 2025-08-07 04:00 | 300 | +11.1173 | -11.1142 | open |
| 2025-08-07 19:00 | 360 | +5.4083 | -5.4624 | open |

A 25.39 basis-point difference is a difference in the measured open-to-close return, not a realized loss, profit or forecast. The first trade-active minute offset is not the precise first trade timestamp. The finding isolates a meaningful aggregation-definition sensitivity; it does not certify every individual event or all exchanges.

[Derived exception CSV](exception-summary.csv). SHA-256 of the local CSV before publication: `e615f099c15e32aa19fcf035f10ec583b37f89a80dc1489f1050bad82209163a`.

### Reproduce
Using the [Binance Spot market-data endpoint specification](https://developers.binance.com/docs/binance-spot-api-docs/rest-api/market-data-endpoints#klinecandlestick-data), request symbol ZECUSDT and intervals 1m, 5m, 1h for each start timestamp in the CSV. Set startTime to start_ms, endTime to start_ms+3599999 and limit to 1000. Preserve the native API response and its SHA-256. Verify 60/12/1 opens, expected close boundaries and all nine fields (OHLC, base volume, quote volume, trade count, taker base and taker quote volumes). Aggregate all five-minute intervals, then separately aggregate only intervals with positive trade count; compare each against native H1. Empty periods remain in the archive even when the price aggregation explicitly uses only trade-active rows. Raw exchange files are not republished here.

## Institutional application — data provenance, model risk and reproducible research
This is a practical service to a financial institution, quant research team or market-data vendor: a **Point-in-Time Market Data Integrity and Reconciliation Report**. Validate source coverage, sequence and timestamp semantics, venue/instrument definitions, native versus derived OHLC, no-trade intervals, recorded trade counts, revisions and source hashes. Deliver a versioned exception register, reproducible tests, summary metrics, unresolved cases, and the client's authorized source lineage.

- **Market-data vendor:** Identify aggregation and coverage exceptions before a client consumes the data.
- **Quantitative research team:** Reconcile the exact inputs to a backtest; quantify how alternative data conventions change reported measurements. For a predictive study, freeze a rule before a later unseen period, compare to a specified baseline, disclose false positives and costs; no look-ahead or assumed profit.
- **Bank or brokerage risk/data team:** Support data-lineage and quality controls with reproducible tests and exception records. The [Basel Committee's BCBS 239 discussion](https://www.bis.org/publications/implementation-principles-effective-risk-data-aggregation-and-risk-reporting-bcbs-239-principles) describes traceability, timeliness, completeness and reliability challenges. [Tardis documentation](https://docs.tardis.dev/faq/data) explicitly distinguishes exchange event and collector-arrival time and discloses collection incidents. This case does not certify compliance with any regulatory standard.

### Proposed evaluation, not a signed contract
$250 one agreed sample / instrument / source / day quality assessment; larger scope quoted separately at $1,000–$2,000 where warranted by coverage and deliverables. Daily or recurring fee only through separately agreed scope, rights and work authorization. No established buyer, no verified asset valuation, no financial return promise. We offer original analysis and client-authorized source validation; we do not sell third-party exchange history without redistribution rights.

**SRBMPR RESEARCH SEAL — READ-ONLY RECHECK: 12/12 file integrity checks.**  
An evidence checksum establishes file integrity, not guaranteed correctness, accreditation, or mining rewards.