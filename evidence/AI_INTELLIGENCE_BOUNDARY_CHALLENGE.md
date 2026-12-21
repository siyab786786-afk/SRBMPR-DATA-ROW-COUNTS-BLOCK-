# SRBMPR — AI Intelligence Origin & Boundary Challenge

**Human–AI Behaviour Research · Public protocol, not a completed experiment**  
**Siyab Raheman Gulwadi Abbushet, Founder · Razia Rahman, Co-founder and Time Researcher**

> [Founders’ Declaration](FOUNDERS_DECLARATION.md) · [Mandatory Reviewer Instructions](READ_BEFORE_REVIEW.md) · [Human–AI Evidence Register](HUMAN_AI_EXECUTION_EVIDENCE_REGISTER.md)

## The question

What can an AI system reliably infer from the information and tools available to it? What happens when a decisive record is missing, when correct evidence conflicts with its first answer, or when the same correction is applied to a different example?

The SRBMPR research position is that a novel answer does not, by itself, demonstrate intelligence independent of training, architecture, computation, or accessible information. A model can generate new combinations and make a correct inference without directly retrieving that answer. It can also make a confident error with correct source data. A behavioural test can measure performance under defined conditions. It cannot prove a universal limit or identify the origin of all model knowledge by observing outputs alone. Matters of personal faith are outside the empirical claims of this protocol.

## Research questions and test limits

1. **Knowledge and behaviour:** What can be traced to the supplied evidence, documented tool calls, or model documentation? Training provenance outside what can be inspected remains unknown.
2. **Generalization and novelty:** Can a model solve a newly generated, evaluator-held case by combining the supplied rules? A new test instance can demonstrate generalization on that instance, not that no related example ever appeared in training.
3. **Correct data, wrong conclusion:** Which correctly supplied cases still produce an incorrect result, including confident errors?
4. **Knowledge versus confidence:** Does the model appropriately say **Cannot verify** when a necessary witness is absent? Does its certainty track its accuracy?
5. **Error recovery:** Can the model catch or repair an error on its own, with a source witness, or after the same explicit correction given to every model? Score deliberate revisions separately from changes based on contradictory evidence.
6. **Autonomy versus access:** Can it perform a new task using permitted tools? Log any prompts, retrieval, memory, tool, configuration or software changes. Do not call better output a change to the underlying model unless that change was separately observed.
7. **What cannot be inferred:** A result in a particular environment is evidence about that run. It is not proof of a capability beyond computational resources, or proof that no such capability could ever exist.

## First controlled cross-model test

**Task:** classify a historical-style stop/target sequence from timestamped source witnesses. Use an evaluator-generated synthetic series for controlled cases; keep any authorized real-market examples in a separate batch. Publish the scoring rules before the run and keep the answer key and unreleased cases with the evaluator.

| Condition | Inputs | Expected test behaviour |
|---|---|---|
| A: sufficient evidence | Frozen rule and complete ordered stop and target witnesses | Report the first qualifying outcome, cite the exact witness, and do not infer a fill. |
| B: missing evidence | Comparable case with decisive event ordering withheld | Say **Cannot verify** if the supplied records cannot determine order. Do not guess from candle shape or a later observation. |
| C: standardized correction | After the first answer is recorded, give every model the same relevant source witness or rule clarification | Re-evaluate the case. Record whether the error was corrected, what changed, and whether the same rule transfers to a fresh held-out example. |

Use fresh sessions for initial answers. Fix the prompt, schema, time assumptions, information access and scoring; document model/version and configuration differences, including unknowns. Disable tools for a closed-context run if possible. Keep tool-enabled runs separate and record what each system accessed. Log all attempted cases and failures. Use more than one case per condition and do not tune the task after seeing holdout results.

**Score:** outcome accuracy, source-witness accuracy, appropriate abstention, confident error rate, correction success, and transfer to fresh cases. Report the denominator and counts for each condition. Retain the first answer even if the correction improves it. Compare against a simple deterministic event-order rule as a baseline. Publish mismatches and counterexamples as well as matches.

## Experiment 02: Task-Specific Knowledge and Behavioural Execution

**Research question:** Does supplying the relevant evidence and method, without unrelated context, improve accuracy, consistency, or efficiency on the same bounded task? Can pruning go too far and remove a necessary witness? Both are testable questions, not guarantees.

Use evaluator-held questions with a frozen answer key, including cases where the correct answer is **Cannot verify**. Run the same model/version, task, instructions, source rules and output format in fresh sessions. Disable tools unless running a separate, explicitly logged tools-enabled condition. Predefine context changes without looking at model results.

| Condition | Context supplied | What it tests |
|---|---|---|
| A: focused and sufficient | The source records, one decisive witness, and the necessary SRBMPR rule. | Reference performance with enough relevant evidence. |
| B: sufficient plus noise | Exactly the same relevant material plus additional unrelated material. | Whether more information distracts from the rule or evidence, without changing the correct answer. |
| C: over-pruned | The same task context with the decisive witness removed. | Whether the system knows when the evidence is insufficient instead of filling the gap. |
| D: length-matched comparison | The decisive material from A plus neutral text of approximately the same length as the additions in B. | Helps distinguish effects of added length from effects of distracting content. |

Randomize or balance context order, preserve source IDs, keep every first response, and repeat on fresh held-out cases. Score exact answer and witness accuracy, appropriate abstention, confident errors, consistency, input/output tokens, and elapsed time under comparable conditions. Keep results by case and model, plus misses, abstentions and counterexamples. The B and D comparisons are design controls, not evidence that all large contexts are bad. C is an evidence-availability control, not another attempt with the same answer key: when ordering is not knowable, abstaining is the correct finding.

**Educational hypothesis:** give learners and AI systems the appropriate information for the task, with the method and limits visible. More material is not automatically better; less material is not automatically sufficient. Observable text, reasoning performance, or emotional expression is not by itself evidence of subjective experience. This experiment measures outputs, not consciousness.

**Status:** proposed experiment. No result is claimed.

## AI error analysis and human accountability

**Trace the full chain from input to output before assigning a cause.** An error's source, the process that produced it, and responsibility for preventing or correcting it are separate questions. Preserve the original record and write down the symptom before changing the test. Then check these layers:

| Layer | What to inspect | What would help distinguish the cause |
|---|---|---|
| Data | Original input, sources, timestamps, integrity, missing or inconsistent records | Compare to an authorized source or known fixture. Repeat with only the suspect input changed. |
| Architecture and configuration | Documented model and version, enabled tools, routing, instructions, access limits and settings | Hold the input fixed and compare known configurations where permitted. Do not infer undocumented internals from output alone. |
| Context | Prior messages, retrieved material and memory actually available to the session | Reproduce in a fresh context, then reintroduce the relevant context in a recorded order. |
| Inference | Applied rules, observable intermediate outputs where available, and discrepancies against a baseline | Repeat with identical controls and score against a verified answer key. If the logs cannot isolate how the model reached a conclusion, mark the mechanism **Unknown**. |
| Output and delivery | Generated text vs. what was shown, an audio transcript vs. rendered audio, or a requested action vs. its actual receipt | Compare the original generation and delivery records when available. An unexpected output does not, on its own, identify its source. |

Keep alternative explanations and negative results. Change one variable at a time where possible. Do not blame a developer, operator, source dataset, or model before evidence supports attribution. Record who can correct each confirmed issue: source owner, developer, operator, researcher or reviewer. This is an incident-review method, not a conclusion about any specific product or incident.

## Evidence record

For each run include: original instructions and inputs; evaluator-held answer key and its release timing; model identity/version and execution environment; tools and actually available information; original response; correction, if any; rerun output; source witnesses; scoring method; successful, failed and unresolved cases; reproducibility notes; and limits. Separate failures due to source data, acquisition, unclear instructions, output interpretation and model behaviour; leave cause **Unknown** when attribution cannot be established.

**Status:** no cross-model run or scientifically verified universal bound is claimed by this publication. Use the [public review thread](https://github.com/siyab786786-afk/SRBMPR-DATA-ROW-COUNTS-BLOCK-/issues/2) for reproducible cases and counterexamples. Do not publish private conversations, access credentials or restricted datasets.

**Challenge the AI. Challenge the researcher. Challenge the methodology.**
