# SRBMPR — Original Engine Independent Testing
## Collaboration rules and proposed agreement terms
**Declared:** 24 December 2026, 17:58 GST / 13:58 UTC  
**Status:** Founder-issued research and collaboration requirements, not a signed contract or a confirmed hardware engagement.

### Purpose

We are not asking anyone to build a replacement engine, teach us how to build one, rebrand another company's product, or sell us a mining product. SRBMPR seeks authorized hardware partners to evaluate its existing experimental engine.

We invite suitable collaborators to run an authorized, preserved copy of the original SRBMPR engine on their hardware, under agreed test conditions, and independently demonstrate actual results. Research architecture and the design decision remain with SRBMPR.

### Responsibility and design control

| SRBMPR | Independent collaborator |
|---|---|
| Provides an authorized version of the original experimental engine and necessary evidence | Provides authorized compatible hardware and an appropriate test environment |
| Preserves architecture, block sequence, original data and Mission Database | Executes only the agreed test on the authorized copy |
| Maintains version and integrity manifests | Records raw logs, failures, limitations, timing and results |
| Decides whether proposed changes are warranted | Reports discrepancies, proposes improvements and documents reproducible evidence |
| Reviews, authorizes and applies any change to the original; reissues a version for further testing | Does not change the original engine, its architecture, data, sequence or Mission Database without explicit authorization |

### Evidence and test boundaries

1. Recover and identify the actual original engine version before sharing any copy. Do not substitute a new or simulated engine.
2. Record pre-test SHA-256 file fingerprints and the authorized version, hardware, software, UTC capture time, and test scope. Run on a separate working copy; preserve the source and Mission DB.
3. Agree hardware usage, electricity, fees, data permissions, duration and any payout ownership before beginning. Do not share private keys, passwords, or credentials.
4. Start with the agreed bounded test; distinguish offline verification, regtest, pool shares and Bitcoin mainnet. If a live test is proposed, obtain explicit authorization and suitable conditions first.
5. Record actual template/job identifiers, nonce, hash, attempt count, measured hashrate, UTC timestamps, node/pool responses, acceptance status and reward transaction ID only where obtained. Negative and incomplete results remain part of the evidence.
6. Any changes suggested by an external reviewer are documented separately. Original code changes require specific SRBMPR approval, a versioned change record and another test.
7. No Bitcoin mainnet block, accepted share or reward may be represented as successful without independent evidence. Each new Bitcoin block requires its own valid proof of work; a prior successful hash does not satisfy a new block.

### External invitation wording

> We are not asking you to build it for us. We have developed an experimental engine. We invite you to run an authorized copy on your compatible hardware and demonstrate the actual results, including failures. The original engine and Mission Database remain unchanged.

**Independent testing — YES. Unauthorized modification — NO. Original architecture control — SRBMPR.**

Independent reviewers remain free to report discrepancies honestly, including unsuccessful tests. The engine's experimental status and the outstanding mainnet/reward validation are not changed by this document.

This is a proposed collaboration requirement. Before any paid or live-hardware work, both sides must agree and confirm appropriate terms, permissions and applicable requirements.
