# Independent readback audit — restored real estate evidence
**Audit:** 24 December 2026, 17:48 GST / 13:48 UTC  
**Audited immutable revision:** [bf47da428fc770164986af5f01d1cbcb2d31417a](https://github.com/siyab786786-afk/SRBMPR-DATA-ROW-COUNTS-BLOCK-/tree/bf47da428fc770164986af5f01d1cbcb2d31417a/evidence/global-real-estate/2026-12-24)

Read the files back from the published GitHub revision as base64, decoded the original bytes, recomputed SHA-256 independently (standard `abc` test vector passed), and compared against the published manifests. Parsed the CSV with quoted-field handling. This tests the published bytes and structure, not whether every original source observation is correct.

## Technical integrity
| File | Bytes | Recomputed SHA-256 | Result |
|---|---:|---|---|
| `625-evidence-records.csv` | 62254 | `31d5d6a72c56333cf7ea6a9d221561b7a2518f426f7a7673b1aeaf325cb7f2bd` | PASS |
| `sources.json` | 1912 | `6ead819ed61244e087e24aaa46296b920115590b5a1706b739aaa462270707ea` | PASS |
| `market_metadata.json` | 8519 | `4f4e5caea0f022f60b15ddfd36c3c779564db2637498f0b61f6d4c8b8b6e9e1e` | PASS |
| `original-source-manifest.csv` | 1679 | `76fddab67fe6a31804aedd81f58b319ff64272cde456c775edf6ec0a8f53b695` | PASS |
| `SRBMPR-2027-From-Zero-to-One.pdf` | 173093 | `0e7a02f7e413193fa9792fc20840796ed1089ee095772b5667d9f276bfab8a1c` | PASS |

## Record checks
- **625** evidence rows excluding header.
- **25 markets × 25 observations**; every market has exactly 25 rows.
- **0** duplicate (market, row) keys.
- **0** malformed row-width records.
- **9** distinct source labels in the CSV; every label resolves to a key in `sources.json` (17 source-reference entries).
- The record classifications remain visible: 548 historical observations, 48 reported observations, 25 registered sale records (Qatar), 2 official projections not delivered, 2 official reported growth measures.
- Dubai's 25 rows are market-level measures, not 25 individual property transactions.

**PASS:** file integrity and CSV structural checks.  
**NOT TESTED:** recomputation of all 625 values against underlying external source files, external data rights for commercial resale, future-price accuracy, or a Dubai transaction-level pilot. SHA-256 is a file-integrity fingerprint, not proof of truth.

The original report remains byte-for-byte unchanged. No hiring, paid pilot or funding commitment is established by this audit.
