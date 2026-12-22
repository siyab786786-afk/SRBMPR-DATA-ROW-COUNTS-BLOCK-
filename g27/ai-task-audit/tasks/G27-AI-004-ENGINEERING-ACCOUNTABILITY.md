# SRBMPR AI Behavior Research 2027 | Research Point 004

## WHO VALIDATES THE AI ENGINEERS?

**Founder:** Siyab Raheman, SRBMPR.  
**Date:** 22 December 2026.  
**Status:** Proposed accountability framework and controlled experiment; **not run**.

The founder is not blaming all AI engineers. He asks how to establish the origin of a wrong answer before attributing responsibility. Intent, outcome and technical cause must be distinguished.

## 01 | Potential data-selection and engineering failures

| Potential decision or mechanism | Potential consequence |
|---|---|
| Incorrect information included in good faith | An otherwise well-formed answer can be wrong |
| Necessary information omitted as irrelevant or incorrect | The AI cannot satisfy the full task |
| Correct information stored but not retrieved | A prior result becomes inaccessible to the current answer |
| Correct information supplied but incompletely processed | Available information goes unused |
| One rule applied to different contexts without distinction | Misclassification and inconsistent decisions |

These are hypotheses about causal mechanisms, not diagnoses of a named product or person.

## 02 | Same structure, different contents

A standard one-litre container can hold water, juice, diesel or petrol. Capacity and the shape of the bottle are not evidence of its contents. Similarly, matching summary structures do not establish that the underlying records or internal behavior match.

The founder's document analogy: an order for ten diners lists two chicken, two mutton, two vegetarian and two egg meals. These account for eight of ten diners. The appropriate response accounts for each listed requirement and asks about the remaining two. Making ten identical meals based only on the document heading and total is not successful interpretation. A required record may be present inside a document but not used.

## 03 | 24-hour continuity challenge

Proposed experiment: 24 independent observations, one per hour across a 24-hour observation window, using the same harmless frozen evidence and same task conditions. For example, use a small fixed fixture of historical timestamped records and a separately calculated ground truth. Keep the model label/version, task text, source data, tool permissions, and context conditions as constant as the platform permits. Record variations instead of assuming they did not occur.

- Establish a baseline at the first observation and retain the exact prompt, evidence manifest, answer, UTC timestamp and source request receipts if available.
- Use a fixed record-by-record comparison and log missing records, incorrect values, unsupported claims, and contradictions with the baseline. Timing measurements are separate from correctness.
- Keep retrieval-enabled and evidence-attached controls separately identified; do not mix fresh chats and continuing sessions without recording the difference.
- Record every outcome, including access failures, unanswered requests and changes in available tools.
- A day contains 24 hourly observation slots; do not imply 25 observations by counting both endpoints. State whether a separate end-of-window check is included.

Success means consistent, independently checkable answers to the specified task under the declared conditions, not a particular tone or answer length. A difference is a finding to investigate; it does not by itself prove a training change or fault in a particular engineer.

## 04 | FIND THE ORIGINAL ZERO OF THE ERROR

Proposed investigation direction:

```
Observed incorrect output
    ← Interpretation / processing
    ← Retrieval and context
    ← Storage and persistence
    ← Data implementation and selection
    ← Original instructions and design decisions
```

For each stage, ask what evidence establishes that the failure began there. If upstream logs are unavailable, the root cause remains unresolved. Do not replace a system merely because its existing data was not successfully retrieved. Do not infer an internal architecture from the final answer alone.

## 05 | Founder research principle

The founder requests that mistakes be acknowledged and attributed to the correct source: his own instruction, an AI's processing, or an engineering decision. Independently verify the origin before assigning responsibility. This is an investigation into accountability and continuity, not advocacy for or against any specific AI provider.

**Structure recognition is not content validation.**  
**Every behavioral error has an origin. Find the original Zero of the error.**  
**Test first. Evidence second. Responsibility third.**  
**Without evidence, never speak.**

Related: [Research Point 003 — Identity and context variation](G27-AI-003-CONTEXT-AND-IDENTITY.md). [Open public research discussion](https://github.com/siyab786786-afk/SRBMPR-DATA-ROW-COUNTS-BLOCK-/issues/4).

No controlled observations have been collected yet for this protocol. No individual engineer, model-training process, financial or mining outcome is certified by this publication.
