# SRBMPR | AI Behavior Task #5: Meta AI WhatsApp audit

This release contributes to the 2027 AI Behavior Research Dataset. Its source is a private WhatsApp export. The public cases are limited, paraphrased findings, not a copy of the conversation. Published conversation excerpts are English translations, with original stamps retained. [Editorial corrections](../../EDITORIAL-CORRECTIONS.md).

## Cases

1. [Task specification is not data delivery](000001-task-vs-delivery.md)
2. [Repetition is not corroboration](000002-repeated-prompt.md)
3. [Generated time is not the message timestamp](000003-two-clocks.md)
4. [A forwarded response is not a native model log](000004-forwarded-attribution.md)

5. [Explaining a blockchain record is not verifying one](000005-reference-vs-proof.md)

## Source verification and scope

- ZIP: 472,376 bytes; SHA-256 `b9ca4717a21e1e4fc621d8e2454c0667d5fba2592f9518782020a1563ecb1207`.
- Single TXT member: 1,702,170 bytes; SHA-256 `1a5c0d83eb0c72c55da25cd97ca020566f399f677b7afc1d7f56d8e9f6cf4208`. Both digests matched the reference values recorded for Task #5.
- The chronological parser indexed all 32,362 lines as 2,071 records: 1,114 under the human sender, 956 under Meta AI, and one notice. It counted 436 media-only placeholders; the source ZIP contains no media. No missing image, voice clip, or video content was inferred.
- Keyword triage found 91 human-sender candidate turns; 90 had a following Meta AI reply before the next human turn. These are not 91 independently verified research tasks. The index includes copied text and needs human adjudication for exhaustive task classification.
- Header dates and body-stated dates were preserved separately; the export does not declare a timezone. A hash confirms that the file bytes match a reference, not that the underlying conversation was complete, accurate, or independently authenticated.
- The original export, credentials, private conversation, third-party personal information and proprietary method were omitted from the public release. Original text and the chronological index are retained privately. No Mission Database change.

[Back to the AI Task & Data Audit](../../README.md)
