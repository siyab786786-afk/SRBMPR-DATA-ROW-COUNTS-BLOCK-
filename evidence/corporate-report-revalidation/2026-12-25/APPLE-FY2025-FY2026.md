# SRBMPR — Company Research #001 | Apple Inc. annual report arithmetic revalidation
**Date:** 25 December 2026 GST. **Scope:** arithmetic checks on published SEC filings, not a statutory audit or underlying transaction validation.

## Company and auditor
Apple Inc. (AAPL), SEC CIK 0000320193. Auditor Ernst & Young LLP (PCAOB firm ID 00042), reported as auditor since 2009. Both filings contain unqualified audit opinions. Financial reporting framework US GAAP; audit conducted under PCAOB standards.
- FY2025, ended September 27, 2025: [original SEC Form 10-K](https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/aapl-20250927.htm) · [filing accession](https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/0000320193-25-000079-index.htm). Audit dated October 31, 2025; EDGAR accepted 06:01:26 as displayed.
- FY2026, ended September 26, 2026: [original SEC Form 10-K](https://www.sec.gov/Archives/edgar/data/320193/000032019326000026/aapl-20260926.htm) · [filing accession](https://www.sec.gov/Archives/edgar/data/320193/000032019326000026/0000320193-26-000026-index.html). Audit dated November 3, 2026; EDGAR accepted 08:05:15 as displayed.

## Independent arithmetic check
Source sections: Part II Item 7 (geographic and product revenue, gross margin); Item 8 (consolidated operations and Note 14 segment information). Signed addends below are USD millions; figures transcribed from the original filings. **30/30 selected arithmetic checks matched, including the six checks per year in the founder's preliminary Apple sample.** No claim that all report values were verified.

| Year | Check | Input values (signed) | Recomputed | Reported | Delta |
|---|---|---|---:|---:|---:|
| 2025 | Geographic net sales | 178353, 111032, 64377, 28703, 33696 | 416161 | 416161 | 0 |
| 2025 | Category net sales | 209586, 33708, 28023, 35686, 109158 | 416161 | 416161 | 0 |
| 2025 | Product category subtotal | 209586, 33708, 28023, 35686 | 307003 | 307003 | 0 |
| 2025 | Product and service net sales | 307003, 109158 | 416161 | 416161 | 0 |
| 2025 | Total cost of sales | 194116, 26844 | 220960 | 220960 | 0 |
| 2025 | Gross margin | 416161, -220960 | 195201 | 195201 | 0 |
| 2025 | Product gross margin | 307003, -194116 | 112887 | 112887 | 0 |
| 2025 | Service gross margin | 109158, -26844 | 82314 | 82314 | 0 |
| 2025 | Combined gross margin | 112887, 82314 | 195201 | 195201 | 0 |
| 2025 | Operating expenses | 34550, 27601 | 62151 | 62151 | 0 |
| 2025 | Operating income | 195201, -62151 | 133050 | 133050 | 0 |
| 2025 | Pretax income | 133050, -321 | 132729 | 132729 | 0 |
| 2025 | Net income | 132729, -20719 | 112010 | 112010 | 0 |
| 2025 | Geographic costs | 95699, 58617, 35141, 13779, 17724 | 220960 | 220960 | 0 |
| 2025 | Segment operating income incl corporate | 72480, 47739, 26917, 13955, 14586, -42627 | 133050 | 133050 | 0 |
| 2026 | Geographic net sales | 198083, 127604, 82378, 30908, 39861 | 478834 | 478834 | 0 |
| 2026 | Category net sales | 254098, 37929, 27929, 35577, 123301 | 478834 | 478834 | 0 |
| 2026 | Product category subtotal | 254098, 37929, 27929, 35577 | 355533 | 355533 | 0 |
| 2026 | Product and service net sales | 355533, 123301 | 478834 | 478834 | 0 |
| 2026 | Total cost of sales | 215874, 29358 | 245232 | 245232 | 0 |
| 2026 | Gross margin | 478834, -245232 | 233602 | 233602 | 0 |
| 2026 | Product gross margin | 355533, -215874 | 139659 | 139659 | 0 |
| 2026 | Service gross margin | 123301, -29358 | 93943 | 93943 | 0 |
| 2026 | Combined gross margin | 139659, 93943 | 233602 | 233602 | 0 |
| 2026 | Operating expenses | 45765, 29774 | 75539 | 75539 | 0 |
| 2026 | Operating income | 233602, -75539 | 158063 | 158063 | 0 |
| 2026 | Pretax income | 158063, 1174 | 159237 | 159237 | 0 |
| 2026 | Net income | 159237, -27062 | 132175 | 132175 | 0 |
| 2026 | Geographic costs | 101321, 64387, 44362, 15203, 19959 | 245232 | 245232 | 0 |
| 2026 | Segment operating income incl corporate | 86008, 58098, 35326, 14650, 18386, -54405 | 158063 | 158063 | 0 |

## Reproduce
```python
checks = [["2025","Geographic net sales",[178353,111032,64377,28703,33696],416161],["2025","Category net sales",[209586,33708,28023,35686,109158],416161],["2025","Product category subtotal",[209586,33708,28023,35686],307003],["2025","Product and service net sales",[307003,109158],416161],["2025","Total cost of sales",[194116,26844],220960],["2025","Gross margin",[416161,-220960],195201],["2025","Product gross margin",[307003,-194116],112887],["2025","Service gross margin",[109158,-26844],82314],["2025","Combined gross margin",[112887,82314],195201],["2025","Operating expenses",[34550,27601],62151],["2025","Operating income",[195201,-62151],133050],["2025","Pretax income",[133050,-321],132729],["2025","Net income",[132729,-20719],112010],["2025","Geographic costs",[95699,58617,35141,13779,17724],220960],["2025","Segment operating income incl corporate",[72480,47739,26917,13955,14586,-42627],133050],["2026","Geographic net sales",[198083,127604,82378,30908,39861],478834],["2026","Category net sales",[254098,37929,27929,35577,123301],478834],["2026","Product category subtotal",[254098,37929,27929,35577],355533],["2026","Product and service net sales",[355533,123301],478834],["2026","Total cost of sales",[215874,29358],245232],["2026","Gross margin",[478834,-245232],233602],["2026","Product gross margin",[355533,-215874],139659],["2026","Service gross margin",[123301,-29358],93943],["2026","Combined gross margin",[139659,93943],233602],["2026","Operating expenses",[45765,29774],75539],["2026","Operating income",[233602,-75539],158063],["2026","Pretax income",[158063,1174],159237],["2026","Net income",[159237,-27062],132175],["2026","Geographic costs",[101321,64387,44362,15203,19959],245232],["2026","Segment operating income incl corporate",[86008,58098,35326,14650,18386,-54405],158063]]
failed = [(year, name, sum(values)-reported) for year,name,values,reported in checks if sum(values)!=reported]
print(f"{len(checks)-len(failed)}/{len(checks)} selected checks passed")
print(failed)
assert not failed
```
No private company ledger, customer records, auditor working papers, file-level original SHA-256, auditor independence procedures or full methodology qualification were obtained. These checks do not certify Apple or EY, or establish predictive accuracy. No partnership is implied.

**Research founder:** Siyab Raheman G.A. — SRBMPR. Original evidence, reproducible measurement, research accountability.
