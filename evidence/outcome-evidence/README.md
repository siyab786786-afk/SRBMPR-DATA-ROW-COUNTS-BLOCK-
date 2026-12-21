# SRBMPR | Outcome Evidence Ledger

> [Read before reviewing](../READ_BEFORE_REVIEW.md) · [Research credits](../RESEARCH_DEDICATION_AND_CREDITS.md) · [Market Behaviour Evidence Register](../MARKET_BEHAVIOUR_EVIDENCE_REGISTER.md)

**A stop is evidence. A miss is evidence. A later target does not erase an earlier stop.** Record every case within the declared batch, including outcomes we could not determine. A mismatch means a discrepancy between records, a measurement, or an interpretation under review. It does not mean the market made an error.

## Public starting batch

[Download the outcome witness CSV](SRBMPR_OUTCOME_WITNESSES.csv) · [Read Evidence Note 01](../notes-01/SRBMPR_Evidence_Note_01.pdf).

This starting batch documents **one historical BTCUSDT Spot replay**, setup `ORD-FP-BTCUSDT-48H-B01-R12`. The earlier published note reports the following sequence for 10 December 2026, UTC. The new CSV transcribes that report; it is not a new exchange rerun.

| Witness | Reported time (UTC) | Reported aggregate trade ID |
|---|---|---|
| Modeled entry witness | 01:00:00.382535 | Not listed in the note |
| Stop boundary first | 01:00:07.975387 | 4161223916 |
| Target boundary later | 01:00:35.950040 | 4161224943 |

**Historical outcome: SL_HIT.** The entry witness is not a broker fill. Source-price fields not present in the note were left blank. Timestamps are transcribed as reported; any precision beyond what the exchange feed supplies requires its own provenance. The CSV is witness-level: three rows, one setup. Do not count the later target observation as a second outcome.

## Rules for expanding a ledger

- Freeze each setup once with venue/product, direction and timeframe if known, rule version, entry or no-entry decision, boundaries, timestamps, source IDs, and window expiry. Record modeled and actual fills separately.
- Preserve all eligible outcomes: **TARGET_HIT**, **SL_HIT**, **TIMEOUT**, **UNFILLED**, **NO_ENTRY**, **DEVIATION**, and **CANNOT_VERIFY**. A second touch or event needs its own reference; it does not rewrite the original.
- If stop and target occur in the same candle and event order cannot be resolved, record **CANNOT_VERIFY**; never pick the more favorable outcome. A missing price print is not proof that it never occurred.
- Check every published aggregate against an export with one row per setup and exact defined inclusion rules. Keep a separate table for witness events. Report denominators, exclusions, and reason codes. Publish only eligible sources and cleared copies.
- This starting batch is **not** an all-time inventory, automated update, performance summary, or evidence of live orders. Records without sufficient public evidence are not silently marked as missing, won, lost, or verified.

Suggested next audit: take a fixed source window and publish the complete eligible batch, including every stop, target, unresolved order, and case where there was no entry.
