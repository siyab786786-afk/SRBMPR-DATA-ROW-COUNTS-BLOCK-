# SRBMPR institutional benchmark ladder

These are proposed tests, not achieved results, a fund contract, or a salary claim.

## 01 | Blind replay under stress (start here)

The evaluator selects and withholds normal windows and stress windows (gaps, abrupt moves, or documented outages), plus labels and a baseline. Agree on the evaluation windows, warm-up and scoring before any holdout exposure. Freeze the exact code/configuration; reveal one closed bar at a time and commit the output before revealing the next. Reject a run if it accesses future data or retunes. Report abstentions, missed transitions, false positives, latency to confirm a transition, and failures alongside matches. The included synthetic ledger proves that the reference program can produce reproducible output on that fixture only.

## 02 | Cross-market, no retuning

Use additional blind windows from equities, futures/commodities and crypto. Freeze one shared method before the holdouts. Declare any normalization in advance (such as units, tick size, or session calendar) and forbid tuning by asset after seeing results. Publish results per asset and venue, not just a pooled average. Record mismatches and missed boundaries. Do not label the method invariant unless the evidence supports that conclusion.

## 03 | Execution-cost audit by size

A separate research agreement is required. Authorized data should include timestamped parent and child orders, executions, quotes, and fees; use depth updates or equivalent if testing order-book claims. Pre-register size and participation buckets, venue/session controls, a baseline, arrival-price and post-fill benchmarks, and a method for treating unfilled orders. Report results and uncertainty by size, including spread, fees, fill rate and missed opportunity. A historical association is not evidence that an intervention would causally improve live fills. No capital allocation or live orders are part of this proposal.

## What to lock first

Start with Test 01. Preserve the input and configuration digest, engine version or image digest, complete output ledger, and independent replay timestamps. A local checksum detects changes against a trusted reference; it does not by itself make a log immutable. Ask the evaluator to retain a separate copy of each recorded output or checkpoint as it is produced.
