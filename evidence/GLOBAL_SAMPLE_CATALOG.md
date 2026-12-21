# SRBMPR Global Research Sample Library

**[G27 — SRBMPR | Build the Next Generation](G27.md):** the founders’ 2027 implementation and collaboration invitation.

**[Public Publication Index](PUBLICATION_INDEX.md):** Zenodo research editions, GitHub evidence, and LinkedIn announcements.

**[Founders’ Declaration and Global Research Challenge](FOUNDERS_DECLARATION.md).**

[Founder dedication and research credits](RESEARCH_DEDICATION_AND_CREDITS.md).

Use the [Market Behaviour Evidence Register](MARKET_BEHAVIOUR_EVIDENCE_REGISTER.md) and [Human–AI Behaviour & Execution Evidence Register](HUMAN_AI_EXECUTION_EVIDENCE_REGISTER.md) to assess the two contributions separately.

> **[Read before reviewing: rules for human and AI reviewers](READ_BEFORE_REVIEW.md)**. State what you opened and reran. If you did not find or could not access something, report those limits; do not claim it is absent or false.

[How to validate the system, not just a result](SYSTEM_VALIDATION.md).

**One independent research framework. Public samples for any company to review.**

SRBMPR (Siyab Raheman Behavior Market Psychology Research) is an independent research and data-verification framework, not a claim of affiliation with any company. Start with the question your team needs answered. Choose a completed sample, inspect its evidence, then propose one task using your own data and reporting requirements.

## Two research tracks

- **Market behaviour and data verification:** choose a completed sample below.
- **Human-directed AI research:** see [AI workflow provenance and the two meanings of Zero-to-Zero](AI_RESEARCH_PROVENANCE.md) for the distinct methodology and the records needed to test it.

## Choose what you need to verify

| Your question | Completed public sample | What to check |
|---|---|---|
| Do the reported prices and closing records agree with their source? | [BTC and ETH market-data audit: PDF, CSV, and verifier](https://doi.org/10.5281/zenodo.25481873) | Review the source, UTC cutoff, and verification limits. Gold is a separately sourced observation, not part of the exchange candle check. |
| Can the same candle check be repeated across dates? | [Seven sampled BTCUSDT windows: CSV](daily-audit/weekly/2026-12-15_to_2026-12-21/SRBMPR_BTCUSDT_Seven_Day_Audit.csv) · [Method and outcomes](daily-audit/weekly/2026-12-15_to_2026-12-21/README.md) | Seven one-hour samples, not seven continuous days. Inspect the aggregation and closing trade witness for each date. |
| Can I reproduce the historical-replay example offline? | [Reference replay: PDF and ZIP](https://doi.org/10.5281/zenodo.25486247) · [Code and protocol](institutional-replay-pilot/) · [Passing Docker run](https://github.com/siyab786786-afk/SRBMPR-DATA-ROW-COUNTS-BLOCK-/actions/runs/50789927605) | Reproduce the synthetic output, compare a prefix with a full run, and check that a duplicate timestamp is rejected. This does not validate the native engine. |
| Does the research show exceptions and negative evidence? | [Four historical evidence notes](https://doi.org/10.5281/zenodo.25483503) | Examine the stop-before-target case, same-clock diagnostics, a Gravity counterexample, and month-end evidence classifications. |
| How is the method documented and taught? | [52-page research book](https://doi.org/10.5281/zenodo.25483913) · [Illustrated field guide](https://doi.org/10.5281/zenodo.25484275) · [Chapter evidence index](book-container/PUBLIC_BOOK_EVIDENCE_INDEX.md) | Trace a claim from the explanation to the source. A publication or checksum is not an independent result on its own. |

## Bring your own question

1. Choose **one dataset, one time window, and one checkable question**: a disputed close, missing records, a timestamp discrepancy, a report you need reproduced, or a historical structure you want scored.
2. Tell us your required output format and what a satisfactory result must show. Use a public or authorized source; don't attach private records in public.
3. Ask for a result in one of three classes: **Matched**, **Mismatch**, or **Cannot verify**, with the record, UTC time, method, and limits behind it.

For a larger assignment, see the [Institutional Grand Challenge](institutional-replay-pilot/GRAND_CHALLENGE.md). It is a proposed assessment, not a completed test. Commercial terms are discussed privately.

**Independent review:** [Submit a non-confidential question or reproducible counterexample](https://github.com/siyab786786-afk/SRBMPR-DATA-ROW-COUNTS-BLOCK-/issues/2). [Official SRBMPR website](https://www.srbmprsiyab.com/).

This library indexes released samples, not all private research data or all market history. Follow the license shown on each linked record. No trading or return claim is made.
