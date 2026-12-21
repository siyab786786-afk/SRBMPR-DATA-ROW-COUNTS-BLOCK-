# G27 — SRBMPR Universal Time–Price Footprint Engine (UTPFE)
Founder reference, 2026-12-21. Founders: Siyab Raheman & Razia Rahman.

![Founder chart reference](chart-reference.svg)

## Original design intent
Preconstruct complete candle containers from available original historical records (target ten to fifteen years). The founder's bottle analogy: the entire container already exists; movement occurs inside it, removing colour along its passage while leaving the complete original footprint. Do not substitute ordinary candles appearing and disappearing on replay. The clock analogy: the time grid exists before the hand moves. Time grid construction is not proof of future price.

## Mandatory engineering requirements
- Start at original Micro Open; preserve full micro, second, minute, two-minute, hourly, daily, weekly, monthly and yearly cycles and all supported intermediate intervals.
- Preserve original timestamp, trade ID where available, OHLC, body, wick, contact, connection, retest and measurement. Each parent must be traceable to original child records; non-nested intervals must be independently derived from raw records.
- Preserve Zero-to-Zero and independent LEFT/RIGHT families according to existing SRBMPR methodology.
- One synchronized chart, green/red original candles and black/white preserved footprints. Movement must occur inside reference containers where correspondence is observed; record deviations rather than forcing alignment.
- Forward/reverse navigation must never delete original containers or overwrite frozen evidence. Display state may change independently of immutable evidence.
- Keep historical reference, replay visibility and actual live records distinct. No future-data leakage into decisions. No invented micro data. Explicitly classify missing intervals, no-trade intervals and market closures.
- Do not rebuild original methodology or modify Mission Database. Inspect and reuse existing components.
- Preserve original timestamps and exchange/session/calendar rules; do not silently mix venues or timeframes.

## AI engineer handoff
Read this file and chart-reference.svg before coding. Demonstrate a reproducible prototype with verified raw data, then test forward/reverse round trips, parent-child reconstruction, immutable footprint retention, missing-data handling and reference/live deviations. Report file paths, hashes, row counts, tests and failures. Do not claim completion without evidence. Explain results to founder in simple Hindi.

## Status
This is a conceptual founder design and illustrative diagram, not a validated production engine. Diagram uses synthetic geometry. Full historical coverage and live correspondence are unverified. Historical OHLC cannot uniquely recover missing micro trades. No guaranteed future price prediction or zero-error claim.

TIME IS PRICE. PRICE IS TIME.
THE COLOUR MAY DISAPPEAR. THE STRUCTURE MUST REMAIN.
