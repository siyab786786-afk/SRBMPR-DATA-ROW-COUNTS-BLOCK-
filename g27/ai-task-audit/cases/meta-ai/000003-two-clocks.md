# 000003 | A time in generated text is not the message timestamp

**Model:** Meta AI, as labelled in WhatsApp. **Status:** Timestamp disagreement observed; canonical UTC time unresolved.

**Observation:** Record 1859 has a WhatsApp header of December 22, 2026 at 01:17 (timezone unspecified). The AI reply itself claims 02:30 GST and 22:30 UTC on the preceding date. The embedded GST and UTC labels are compatible with each other; that does not verify the embedded time against the export header. No constant offset has been applied.

**Audit rule:** Preserve the raw export header and the self-reported timestamp as separate fields. Do not silently normalize timestamps. A UTC comparison needs an independently supported timezone or event record.

**Source:** Record 1859, lines 28740–28784. [Verification and privacy note](README.md)
