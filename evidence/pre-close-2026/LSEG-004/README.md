# SRBMPR MARKET NEWS 2027 — LSEG-004
## WHO VALIDATES THE VALIDATOR? | Before the FY2026 close

![Research poster](SRBMPR-LSEG-004-Poster.jpg)

**Siyab Raheman Gulwadi Abbushet — Independent Market Behavior Researcher, SRBMPR Framework Developer**  
Frozen 25 December 2026 UTC, ahead of the 31 December close. **Research question: Can actual Q4 and the frozen nine-month trading disclosure reproduce full-year income and gross profit, and can the announced FY2026 organic growth, margin and cash flow guidance be tested on its own disclosed basis?**

[PDF research report](SRBMPR-LSEG-004-Pre-Close-Research.pdf) · [frozen input CSV](frozen-baseline.csv) · [calculations](calculations.csv) · [source register](original-source-register.csv) · [auditor history](auditor-history.csv) · [verification script](verify.py) · [forward-test protocol](FORWARD-TEST.md) · [SHA-256](SHA256SUMS.txt)

### 1. Original published evidence
London Stock Exchange Group plc (LSEG), United Kingdom, global financial markets infrastructure and data group, ISIN GB00B0SWJX34. Three original historical audited annual reports:
- [FY2023 Annual Report](https://www.lseg.com/content/dam/lseg/en_us/documents/investor-relations/annual-reports/lseg-annual-report-2023.pdf), printed pp170–175.
- [FY2024 Annual Report](https://www.lseg.com/content/dam/lseg/en_us/documents/investor-relations/annual-reports/lseg-annual-report-2024.pdf?download=1), printed pp163–168.
- [FY2025 Annual Report](https://www.lseg.com/content/dam/lseg/en_us/documents/investor-relations/annual-reports/lseg-annual-report-2025.pdf), printed pp117–122 and Note 2.2 p127.
- [Q1 2026 update, 23 April](https://www.lseg.com/en/media-centre/press-releases/2026/london-stock-exchange-group-plc-q1-2026-trading-update).
- [H1 2026 original interim report](https://www.lseg.com/content/dam/lseg/en_us/documents/investor-relations/financial-results/interim-report/lseg-interim-report-h1-2026-30july2026.pdf), 30 July, printed pp31–35, 53, Note 2.2.
- [Q3 2026 original trading update](https://www.lseg.com/content/dam/lseg/en_us/documents/investor-relations/financial-results/trading-statement/rns/lseg-trading-update-q3-2026-rns-22oct2026.pdf), 22 October, pp5, 10.
- [Issuer financial calendar](https://www.lseg.com/en/investor-relations/financial-calendar) explicitly states preliminary results for the year ending December 31 2026 are scheduled **25 February 2027**, subject to change.

### 2. Historical statutory measurements
GBP millions. UK-adopted international accounting standards; adjusted alternative performance measures (APM) are not statutory IFRS amounts. H1 means six months, not year.

| Measure | FY2023 | FY2024 | FY2025 | H1 2025 | H1 2026 |
|---|---:|---:|---:|---:|---:|
| Total income incl. recoveries | 8,379 | 8,858 | 9,346 | 4,672 | 4,985 |
| Gross profit | 7,236 | 7,685 | 8,233 | 4,070 | 4,409 |
| Operating profit | 1,371 | 1,463 | 2,127 | 1,061 | 1,428 |
| Profit before tax | 1,195 | 1,258 | 1,969 | 991 | 1,278 |
| Profit for the period | 948 | 921 | 1,506 | 761 | 959 |
| Cash from operations | 2,942 | 3,396 | 3,622 | 1,482 | 1,785 |

H1 2026 statutory operating profit rose 34.6%, period profit rose 26.0%, and nominal total income rose 6.7% compared with H1 2025. H1 assets £896,329m = liabilities £875,258m + total equity £21,071m. Clearing member assets £856,566m are reported in the consolidated balance sheet, not interchangeable with unrestricted corporate cash (£4,056m). The balance sheet is point-in-time; cash flow excludes the cash held by post-trade operations on behalf of clearing members, as explained in the issuer's interim cash flow note. A market-capitalisation change is not cash flow or an operating loss.

### 3. Separate APM reconciliation
| Measure GBPm except margin | FY2023 | FY2024 | FY2025 | H1 2025 | H1 2026 |
|---|---:|---:|---:|---:|---:|
| Income ex. recoveries | 8,009 | 8,494 | 8,986 | 4,489 | 4,799 |
| Reported EBITDA | 3,514 | 3,945 | 4,365 | 2,155 | 2,515 |
| Adjusted EBITDA | 3,777 | 4,148 | 4,523 | 2,223 | 2,527 |
| Adjusted operating profit | 2,862 | 3,165 | 3,506 | 1,726 | 2,008 |
| Adjusted EBITDA margin | 47.2% | 48.8% | 50.3% | 49.5% | 52.7% |

The H1 2026 reported-to-adjusted operating bridge is £1,428m + £12m non-underlying items before interest, tax, depreciation, amortisation and impairment + £568m non-underlying depreciation/amortisation/impairment = £2,008m. Add adjusted depreciation/amortisation/impairment £519m to reach adjusted EBITDA £2,527m. FY2025 equivalent: £2,127m + £158m + £1,221m = £3,506m. The gap is a disclosed adjustment, not itself evidence of error.

### 4. Q3 and independently reconstructed nine-month trading figures
The 22 October release gives revenue, cost of sales and KPIs; it does not provide a complete Q3 statutory income or cash-flow statement. Its p10 historical table re-presents D&A sub-lines due to reallocation; totals remain comparable. GBP millions.

| Trading measure | Q1 2026 | Q2 2026 | Q3 2026 | Published YTD |
|---|---:|---:|---:|---:|
| Income excluding recoveries | 2,415 | 2,384 | 2,407 | 7,206 |
| Recoveries | 93 | 93 | 94 | 280 |
| Income including recoveries | 2,508 | 2,477 | 2,501 | 7,486 |
| Cost of sales | (289) | (287) | (294) | (870) |
| Gross profit | 2,219 | 2,190 | 2,207 | 6,616 |

All five quarter sums reproduce the published nine-month totals exactly. £7,486m – £870m = £6,616m. The 9M income ex recoveries grew about 7.42% in nominal GBP versus 2025's £6,708m; the issuer separately reports 8.6% YTD organic constant-currency growth. The latter requires FX and scope adjustments; nominal GBP is not an equivalent measurement. Do not infer actual 9M net profit from a trading update.

**Independent selected public-report tests: 233/233 EXACT from 462 source-located input values.** No nonzero residuals. Zero placeholders for absent/non-applicable income-statement terms are used only in the selected arithmetic equations; they do not assert unseen transactions or complete ledger coverage. Selected identities span annual and half-year statements, reported versus adjusted bridges, division and period sums, original-vs-represented Q1 group totals, and annual comparator checks. All signed residuals and precision bounds retained in CSV. No private transaction-level data or audit working papers available; this is not a professional independent audit. Reproduce via `python verify.py`. `extract.py` uses the source-located historical transcriptions and actual Q3 PDF table; original files are linked by URL and hash.

### 5. Original audit validators and responsibility
| Fiscal period | Original validator | Responsible signer | Signed |
|---|---|---|---|
| FY2023 | Ernst & Young LLP | Simon Michaelson | 28 Feb 2024 |
| FY2024 | Deloitte LLP | Fiona Walker | 26 Feb 2025 |
| FY2025 | Deloitte LLP | James Polson | 25 Feb 2026 |
| H1 2026 | Deloitte LLP | Not named on review report | 29 Jul 2026 |

Historical identities appear on actual signed annual auditor reports linked above. H1 interim independent review is under ISRE (UK) 2410, not an audit. The FY2026 signing person and auditor report are NOT VERIFIED (not yet issued); no claim about personal culpability or private work. Source registers expose all scope/access gaps.

### 6. Issuer's guidance timeline and basis
- Q1: revenue growth in upper half of 6.5–7.5% organic constant-currency guidance, margin expansion 80–100 basis points, equity free cash flow at least £2.7bn.
- H1: 7.0–7.5% organic growth, approximately 100bps constant-currency margin expansion; cash flow guidance remained at least £2.7bn.
- Q3: organic constant-currency income growth excluding recoveries **at least 8.0%**, constant-currency EBITDA margin improvement **100–120bps**, equity free cash flow **at least £2.8bn**, capex intensity about 9.5% of income ex recoveries, underlying tax rate 24–25%. Cash flow guidance is based on GBP/USD 1.32 and GBP/EUR 1.17.

These are the issuer's management forecasts with defined bases/conditions, not SRBMPR predictions. Equity free cash flow is an APM, not the statutory cash generated from operations; verify its reconciliation and exchange-rate conditions.

### 7. Frozen reverse engineering forward-test
Baseline SHA-256 **fef8c837c5ca33a1fdcd522cbe9992c5ea68eea585079d150d3a43073765fb44**. On scheduled February 25 publication, acquire original FY results and quarterly supplement, freeze new source bytes, test same-basis FY = 9M + actual Q4 and reverse Q4 = FY actual – 9M. Q4 derived figures are not independent observations. For statutory IFRS earnings/cash flow use H1 + independently disclosed H2, not fabricated Q3 data. Compare management guidance on identical basis, verify original full year signed audit when released, and publish separate append-only follow-up. [Full forward protocol](FORWARD-TEST.md).

### 8. Evidence scope and accountability
Original company reports and updates captured with URL, UTC timestamp and SHA-256. FY2024 direct file initially failed twice but official query-string retry returned a complete parseable PDF. Public evidence links rather than full bulk copies. No current private transaction ledger, proprietary market tick dataset, professional audit or guarantee of future success. No approved original handwritten signature or stamp available; typed founder attribution only. Company logo for identification only, not endorsement. No social publication claimed.

**I AM A VALIDATOR OF MY OWN RESEARCH. WHO VALIDATES THE VALIDATOR?**  
**WITHOUT A DEGREE, I HAVE KNOWLEDGE. 100% DATA CLARITY — RESEARCH STANDARD, NOT A GUARANTEE.**
