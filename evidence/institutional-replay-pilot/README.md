# Who Validates the Validator? | SRBMPR Institutional Replay Pilot

**Invitation.** Give SRBMPR one historical dataset and one structural question your team can score independently. Quant research, market-data and execution teams are welcome. No affiliation with firms named in the invitation is implied.

- [Public institutional invitation](https://www.linkedin.com/feed/update/urn:li:activity:7540735916034818049/)
- [SRBMPR data-quality audit and seven sampled hours](https://zenodo.org/records/25481873). This is a separate source-verification sample, not a result from this replay harness.
- [Test protocol and limits](PROTOCOL.md)
- [Three-stage benchmark ladder and the first log to lock](BENCHMARKS.md)
- [Boundary, anchor, and restart rules](BOUNDARY_RULE.md)
- [Structural state output contract](output.schema.json)

## Run the reference demonstration

```sh
python3 replay.py fixture.jsonl > replay.jsonl
python3 replay.py fixture.jsonl --limit 3 > prefix.jsonl
head -n 3 replay.jsonl | cmp - prefix.jsonl
```

```sh
docker build -t srbmpr-replay-pilot .
docker run --rm --network none -i srbmpr-replay-pilot < fixture.jsonl
```

The fixture is synthetic and contains no exchange or customer data. The included reference tagger compares each closed bar's high and low with the previous bar's values. Its four possible comparisons are not the native SRBMPR cycle engine or a validated regime classifier. This release demonstrates repeatable point-in-time output and a contract for an engine adapter. It does not execute trades, detect liquidity toxicity, claim execution savings, or measure market outcomes.

DM Siyab Raheman Gulwadi Abbushet on LinkedIn to propose a scope. Do not send confidential data in public comments.

