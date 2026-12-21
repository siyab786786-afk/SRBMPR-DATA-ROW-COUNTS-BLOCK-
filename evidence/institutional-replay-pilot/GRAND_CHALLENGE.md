# SRBMPR Institutional Grand Challenge

> **[Read before reviewing: rules for human and AI reviewers](../READ_BEFORE_REVIEW.md)**. State what you opened and reran. If you did not find or could not access something, report those limits; do not claim it is absent or false.

[System validation checklist](../SYSTEM_VALIDATION.md): a successful sample check is not an end-to-end native-engine verdict.

## Test whether market-behavior measurements transfer across five markets

**Status:** Public invitation to commission a seven-working-day paid research assessment. Proposed by Siyab Raheman Gulwadi Abbushet, founder of SRBMPR. No sponsor, appointment, compensation agreement, performance result, or endorsement is implied.

### The assignment

Can one pre-registered relationship between contact, connection, elapsed time, and price movement be identified in unseen historical data without retuning? This is a market-structure research assessment, not a trading, execution, profitability, or forecasting contest. Null results, counterexamples, and insufficient evidence are valid outcomes and must be retained.

### What the evaluator supplies

- Timestamped historical data for **Bitcoin, Gold, Ethereum, Tesla (TSLA), and GBP/USD**. Agree the exact venue, product, feed, units, bar interval, and calendar first. For TSLA, declare session and corporate-action treatment; for Gold and GBP/USD name the exact feed or contract, not just the instrument label.
- One BTC development window plus separate blind chronological windows for all five markets. The evaluator holds the labels and unrevealed events. Agree which asset/timeframe combinations are in scope, minimum coverage, how missing data will be handled, and the test baseline before locking the protocol.
- A named evaluator. Never share proprietary records in the public review thread; authorized data stays inside the agreed assessment environment.

### What SRBMPR will test and return

1. **Structure discovery.** On BTC development data, define one price/time/contact/connection hypothesis without relying on conventional lagging indicators. Specify units, source witnesses, and what would disprove the claim.
2. **Measurement and tolerances.** Pre-register the feature, tolerances, normalization, cutoff, and rejection rules. Test comparable opportunities instead of selecting visually favorable examples afterward.
3. **Transfer.** Lock one rule set before the holdout. Record results separately by market and timeframe, including exclusions, false positives, misses, and abstentions. Compare with a simple evaluator-approved baseline on the same input windows.
4. **Blind replay.** Reveal one observation at a time. Commit each label and its availability timestamp before revealing the next. Use an explicit warm-up and a causal anchor. Carry verified state across a seam or declare a cold start; ingest a shared boundary event once. Do not edit or backdate prior decisions.
5. **Evidence.** Deliver a source and configuration register, UTC decision ledger, input/output SHA-256 checksums, run instructions, and a discrepancy sheet. Hashes show integrity against a trusted reference, not that source data or labels are correct. The evaluator retains the blind inputs and an independent copy of outputs.
6. **Infrastructure.** Provide a documented machine-readable result with source ID, observed and decision timestamps, label, confidence or abstention reason, rule version, and witness IDs. Another reviewer should be able to reproduce it without the founder. No production deployment is presumed.

### Proposed assessment schedule

| Working day | Deliverable |
|---|---|
| 1 | Record sources, permitted use, scoring rules, baseline, and acceptance criteria. |
| 2 | Develop and document one measurable hypothesis on the designated BTC window. |
| 3 | Freeze the rule version, tolerances, replay configuration, and data protocol. |
| 4–5 | Blind replay; record every eligible label, disagreement, and abstention. |
| 6 | Reproduce the run and score the holdouts together with the evaluator. |
| 7 | Deliver the ledger, findings, limitations, machine-readable handoff, and a review session. |

The clock starts after scope, paid assessment terms, authorized data, and scoring are agreed. Seven days are an initial capability test, not a complete scientific validation.

### Proposed independent scorecard

| Criterion | Points |
|---|---:|
| Originality and scientific contribution | 20 |
| Mathematical validity and measurable tolerances | 20 |
| Blind performance against the baseline | 20 |
| Cross-market consistency without retuning | 15 |
| Reproducibility and data integrity | 15 |
| Institutional implementation and independent use | 10 |
| **Total** | **100** |

**Proposed threshold:** 85/100, with no critical integrity failure. Future-data leakage, hidden retuning after the freeze, or fabricated evidence invalidates the scored run. The evaluator sets the scoring mechanics and threshold before the trial.

### Commission the assessment

Provide the evaluator name, one non-confidential research question, the instruments/feeds and intervals available, and preferred assessment dates. Scope and fee are agreed separately from any later role. Existing SRBMPR code, archive, and brand ownership are not transferred by the assessment; evaluate or negotiate licensing separately.

[Public technical review thread](https://github.com/siyab786786-afk/SRBMPR-DATA-ROW-COUNTS-BLOCK-/issues/2) · Earlier pilot brief and synthetic reference kit: [GitHub PDF and ZIP downloads](DOWNLOADS.md) · [Zenodo archive](https://doi.org/10.5281/zenodo.25486247) · [Boundary and restart rules](BOUNDARY_RULE.md) · [Benchmark ladder](BENCHMARKS.md)

The earlier Docker example is a synthetic reference demonstration, not a successful run of this five-market assessment.
