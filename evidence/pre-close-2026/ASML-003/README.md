# SRBMPR MARKET NEWS 2027 — ASML-003
## WHO VALIDATES THE VALIDATOR? | Before the FY2026 close

![Independent research poster](SRBMPR-ASML-003-Poster.jpg)

**Siyab Raheman Gulwadi Abbushet — Independent Market Behavior Researcher, SRBMPR Framework Developer**  
Frozen 25 December 2026 UTC, six calendar days before the 31 December year-end. Research question: **When ASML publishes its FY2026 results, will the Q4-plus-frozen-nine-month figures reproduce the annual US GAAP result, and will the full-year and Q4 sales sit inside the company's disclosed ranges?**

[Download research PDF](SRBMPR-ASML-003-Pre-Close-Research.pdf) · [Frozen input CSV](frozen-baseline.csv) · [Arithmetic evidence](calculations.csv) · [Original source register](original-source-register.csv) · [Auditor register](auditor-history.csv) · [Reproducible verifier](verify.py) · [Forward protocol](FORWARD-TEST.md) · [SHA-256](SHA256SUMS.txt)

### 1. Company and original evidence
ASML Holding N.V., Veldhoven, Netherlands; SEC CIK 0000937966. Semiconductor lithography company. The source scope includes three audited historical US GAAP annual filings and three unaudited FY2026 US GAAP quarterly statements, plus distinct EU-IFRS statutory FY2025 and interim 2026 financial statements. ASML's fiscal year concludes December 31. Quarterly periods end March 29, June 28, and September 27, 2026.
- [FY2023 SEC Form 20-F](https://www.sec.gov/Archives/edgar/data/937966/000093796624000008/asml-20231231.htm) / [SEC XBRL workbook](https://www.sec.gov/Archives/edgar/data/937966/000093796624000008/Financial_Report.xlsx)
- [FY2024 SEC Form 20-F](https://www.sec.gov/Archives/edgar/data/937966/000093796625000009/asml-20241231.htm) / [SEC workbook](https://www.sec.gov/Archives/edgar/data/937966/000093796625000009/Financial_Report.xlsx)
- [FY2025 Form 20-F](https://www.sec.gov/Archives/edgar/data/937966/000162828026011378/asml-20251231.htm) / [official US GAAP annual report PDF](https://ourbrand.asml.com/m/71076aaad607de4d/original/asml-2025-annual-report-us-gaap.pdf), pp276,278,281
- [Q1 FY2026](https://www.sec.gov/Archives/edgar/data/937966/000162828026025147/financialstatementsusgaa.htm), [Q2](https://www.sec.gov/Archives/edgar/data/937966/000162828026048235/financialstatementsusgaa.htm), [Q3](https://www.sec.gov/Archives/edgar/data/937966/000162828026065813/financial_statementsxusx.htm)
- [Q3 release / management outlook](https://www.sec.gov/Archives/edgar/data/937966/000162828026065813/pressreleasefinancialresul.htm)
- [FY2025 EU-IFRS annual report](https://www.sec.gov/Archives/edgar/data/937966/000162828026011377/asml-2025xannualxreportx.htm), p270; [2026 EU-IFRS interim original PDF](https://ourbrand.asml.com/asset/468514ab-2a25-42be-a284-1560ebebcb6a/Statutory-Interim-Report-2026.pd), pp12,25. ASML calendar confirms January 27, 2027 results and February 24 annual report, subject to schedule changes.

### 2. Independent public-report reconstruction
All figures below are EUR millions, US GAAP. Values are published report-level data, not proprietary transactions. Annual and nine-month periods differ.

| Measure | FY2023 | FY2024 | FY2025 | 9M2025 | 9M2026 |
|---|---:|---:|---:|---:|---:|
| Net sales | 27,558.5 | 28,262.9 | 32,667.3 | 22,949.2 | 29,755.4 |
| Gross profit | 14,136.1 | 14,492.0 | 17,258.0 | 12,189.5 | 16,380.3 |
| Operating income | 9,042.3 | 9,022.6 | 11,301.4 | 7,870.5 | 11,786.8 |
| Net income | 7,839.0 | 7,571.6 | 9,609.4 | 6,769.8 | 10,634.7 |
| Cash from operations | 5,443.4 | 11,166.2 | 12,658.5 | 1,248.2 | 11,315.0 |

Q1–Q3 2026 sale amounts €8,766.9m + €9,326.5m + €11,662.0m = €29,755.4m exactly. Net income €2,756.7m + €2,917.6m + €4,960.4m = €10,634.7m exactly. Q3 assets €58,981.2m = liabilities €36,917.3m + shareholders' equity €22,063.9m exactly. 9M sales grew approximately 29.7% year on year; 9M net income grew approximately 57.1%; net income includes the disclosed €509.7m gain on equity investments. Operating cash flow changed from a six-month outflow of €482.5m to 9M inflow of €11,315.0m. This is reported cash flow, not proof of subsequent Q4 performance.

**267 selected arithmetic tests** from 465 source-located inputs: **254 EXACT, 13 ROUNDING-CONSISTENT, zero differences beyond the stated display-precision interval.** Every nonzero signed residual is €0.1m, with a conservative bound of €0.05m per independently rounded input and reported total. The table retains every residual, not merely a pass count. Run `python verify.py` against the frozen CSV to reproduce. `extract.py` recreates source-located inputs using original documents (download links and hashes in register), Python lxml/openpyxl and Poppler pdftotext. Some annual/IFRS line items use explicit source-located transcription. Selected tests are not an independent audit or guarantee of data completeness.

### 3. Do not merge accounting bases
| Measure EURm | FY2025 US GAAP | FY2025 EU-IFRS | 6M2026 US GAAP | 6M2026 EU-IFRS |
|---|---:|---:|---:|---:|
| Sales | 32,667.3 | 32,667.3 | 18,093.4 | 18,093.4 |
| Gross profit | 17,258.0 | 16,931.4 | 9,680.4 | 9,205.4 |
| Operating income | 11,301.4 | 12,054.0 | 6,613.9 | 6,124.5 |
| Net income | 9,609.4 | 10,213.0 | 5,674.3 | 5,235.7 |

FY2025 EU-IFRS net income is €603.6m higher; 6M2026 US GAAP net income is €438.6m higher. Differences in applicable reporting basis are not errors. The annual report's reconciliation addresses accounting treatment differences including development expenditures and income taxes. Separate IFRS statement arithmetic is included. No US GAAP/IFRS period is spliced into another.

### 4. Original validator identity
The [2025 signed report](https://ourbrand.asml.com/m/71076aaad607de4d/original/asml-2025-annual-report-us-gaap.pdf) p274 names PricewaterhouseCoopers Accountants N.V., report date February 25, 2026. PCAOB Form AP (Filing ID 151196; firm ID 1395) lists engagement partner Fernand Pieter Izeboud. KPMG Accountants N.V. (firm ID 1012) audited previous years; FY2024 Form AP filing 137944 and FY2023 filing 119471 identify Petra Jolanda Groenland - van der Linden. The [PCAOB original Form AP dataset](https://assets.pcaobus.org/firm-filings/FirmFilings.zip) is recorded by SHA-256 in the source register; the extracted ten-year issuer history is included. This documents reported responsibility, not personal fault. FY2026 full-year auditor/partner not yet verified. No private audit working papers were available.

### 5. Management's FY2026 published outlook
| Date | FY2026 revenue range | Gross margin |
|---|---:|---:|
| [15 Apr — Q1 Form 6-K](https://www.sec.gov/Archives/edgar/data/937966/000162828026025147/form6-kquarterlyfilings.htm) | €36–40bn | 51–53% |
| [15 Jul — Q2 Form 6-K](https://www.sec.gov/Archives/edgar/data/937966/000162828026048235/form6-kquarterlyfilings.htm) | €43–45bn | 54–56% |
| [14 Oct — Q3 release](https://www.sec.gov/Archives/edgar/data/937966/000162828026065813/pressreleasefinancialresul.htm) | €44–45bn | around 56% |

Q4 management outlook €14.2–15.2bn; gross margin around 57%. Adding the frozen nine-month €29.7554bn to guidance yields €43.9554–44.9554bn, consistent with published annual guidance rounded to whole billions, not the exact same endpoints. The Q4 range needed to attain the exact annual headline endpoints is €14.2446–15.2446bn. No claim of future success; this is reconciliation of a published forecast.

### 6. Reverse engineering and pending forward test
On the issuer's scheduled Jan 27 release, archive original released documents. Preserve frozen baseline SHA-256 **86b09956a56397c065b0122bc7048c2a56d2a27134e88b63f138d30e0063da9d**. Compute FY actual = frozen nine-month + actual Q4, and reverse Q4 = actual FY – frozen nine-month on matching US GAAP additive fields. Compare to actual and guidance; independently recompute annual margin from actual numerator/denominator. Then verify auditor and statutory EU-IFRS annual report after scheduled Feb 24. No projected result is a completed test. See [forward protocol](FORWARD-TEST.md).

### 7. Limits and research accountability
23 original source files retrieved (including previously captured official PCAOB dataset); ten source attempts blocked/not found, documented in register. SEC copies and official issuer PDFs provided alternative public evidence. Raw transaction-level ledger, audit workpapers, full market tick history, and private validator evidence not obtained. No independent professional audit, accusation, investment advice, recovery promise, or future result. A genuine handwritten signature and approved stamp were not available; typed researcher credit only. Official company logo used for identification, no endorsement. Source bytes were captured and hashed; public repository links to original sources rather than republishing full issuer documents.

**I AM A VALIDATOR OF MY OWN RESEARCH. WHO VALIDATES THE VALIDATOR?**  
**WITHOUT A DEGREE, I HAVE KNOWLEDGE. 100% DATA CLARITY — RESEARCH STANDARD, NOT A FORECAST GUARANTEE.**
