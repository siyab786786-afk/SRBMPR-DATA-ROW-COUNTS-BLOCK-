# SRBMPR proposed test protocol · v0.1

**Question.** Can a frozen method produce useful, auditable structural tags in a blind historical replay?

1. **Freeze.** Evaluator and provider agree on market, interval, source, warm-up, label definitions, ambiguity policy, tolerances, baseline, and scoring before the holdout. Record code/container identity, configuration, and data provenance. Keep the holdout and labels outside the engine.
2. **Replay.** Within an evaluator-controlled sandbox, send one closed bar at a time in increasing event timestamp. Preserve bar availability time separately when data can arrive late or be corrected. Record the response before sending another bar. Prevent the engine from reading withheld inputs, labels, or networking during evaluation. Log historical data gaps; never fabricate bars. Split sessions and venues when comparing assets.
3. **Output.** Return observed-available timestamp, source bar ID, state, confirmed transition, and reason as documented by the adapter. If an adapter emits parent/internal cycles, include their immutable IDs and source witnesses. Missing evidence is not a failed observation. Confirmed delayed structures are logged at confirmation time and never backdated as known at event time.
4. **Score.** Report coverage, abstentions, confusion matrix, baseline comparison, missed transitions, disagreements, and detection lag on the holdout. Keep mismatch cases, not just matches. Repeat identical runs and verify prefix equality. A prefix check alone cannot prove a third-party model had no access to withheld data.
5. **Separate execution study.** Only with permission and timestamped quotes, trades, and fills (plus L2 snapshots/updates if the hypothesis concerns order-book state), agree on fill benchmarks, markout horizons, and baseline before testing. Any execution benefit, latency target, market transfer, or parameter stability must be measured; none is claimed here. No live API or order-routing feature is included.

No company, partnership, compensation, performance, or production capability is implied.

