# SRBMPR Market News 2027 — JPMorgan Chase FY2026 before annual close
**WHO VALIDATES THE VALIDATOR?**  
**Research case JPMORGAN-001 | Frozen 2026-12-25T07:51:13+00:00 UTC | FY2026 is still open at this cutoff**

![Individual research poster](SRBMPR-JPMORGAN-001-Poster.jpg)

**Siyab Raheman Gulwadi Abbushet — Independent Market Behavior Researcher, SRBMPR Framework Developer.**
[Download the complete research PDF](SRBMPR-JPMORGAN-001-Pre-Close-Research.pdf) | [Frozen baseline CSV](frozen-baseline.csv) | [Selected arithmetic tests](calculations.csv) | [Source register and SHA-256](original-source-register.csv) | [Reproduction script](verify.py) | [Forward test protocol](FORWARD-TEST.md)

## 1. Source and scope

JPMorgan Chase & Co., NYSE JPM, CIK 0000019617, fiscal year ends December 31. The December 18, 2026 [official announcement](https://www.jpmorganchase.com/ir/news/2026/jpmc-to-host-fourth-quarter-and-full-year-2026-earnings-call) schedules the fourth-quarter and full-year earnings call for January 14, 2027, at 8:30 a.m. Eastern (13:30 UTC / 17:30 Dubai). The announcement confirms the financial results will be released before the call and filed on SEC Form 8-K. The annual financial-statement close has not occurred; final FY2026 results, audit opinion and signing engagement partner are NOT VERIFIED. This publication is a dated independent baseline, not an audit or prediction.

## 2. Exact historical data — GAAP USD billions

| Period | Net revenue | NII | Noninterest revenue | Noninterest expense | Credit provision | Net income |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| FY2023 | 158.104 | 89.267 | 68.837 | 87.172 | 9.320 | 49.552 |
| FY2024 | 177.556 | 92.583 | 84.973 | 91.797 | 10.678 | 58.471 |
| FY2025 | 182.447 | 95.443 | 87.004 | 95.640 | 14.212 | 57.048 |
| Q1-2026 | 49.836 | 25.366 | 24.470 | 26.850 | 2.507 | 16.494 |
| Q2-2026 | 57.347 | 25.511 | 31.836 | 27.316 | 2.515 | 21.155 |
| Q3-2026 | 50.172 | 27.036 | 23.136 | 27.295 | 2.743 | 15.305 |
| 9M-2025 | 136.649 | 70.448 | 66.201 | 71.657 | 9.557 | 44.023 |
| 9M-2026 | 157.355 | 77.913 | 79.442 | 81.461 | 7.765 | 52.954 |

The original 10-Ks are [FY2023](https://www.sec.gov/Archives/edgar/data/19617/000001961724000225/jpm-20231231.htm), [FY2024](https://www.sec.gov/Archives/edgar/data/19617/000001961725000270/jpm-20241231.htm), [FY2025](https://www.sec.gov/Archives/edgar/data/19617/000162828026008131/jpm-20251231.htm). Original 10-Qs: [Q1](https://www.sec.gov/Archives/edgar/data/19617/000162828026029344/jpm-20260331.htm), [Q2](https://www.sec.gov/Archives/edgar/data/19617/000162828026054343/jpm-20260630.htm), [Q3](https://www.sec.gov/Archives/edgar/data/19617/000162828026069523/jpm-20260930.htm). 2026 first three quarters aggregate exactly to the nine-month published results. Nine-month net revenue grew +15.15% and net income +20.29%; provision for credit losses changed -18.75%. The second quarter included issuer-reported pre-tax gains relating to Visa shares (about $4.6B) and certain equity investments (about $1B); do not extrapolate those gains into Q4. Q3 release reports about $0.498B after-tax discretionary investment securities losses. These are disclosures, not allegations.

### Balance-sheet reconstruction

| Reporting date | Assets ($B) | Liabilities ($B) | Equity ($B) | Deposits ($B) |
| --- | ---: | ---: | ---: | ---: |
| FY2023 | 3,875.393 | 3,547.515 | 327.878 | 2,400.688 |
| FY2024 | 4,002.814 | 3,658.056 | 344.758 | 2,406.032 |
| FY2025 | 4,424.900 | 4,062.462 | 362.438 | 2,559.320 |
| Q1-2026 | 4,900.475 | 4,536.437 | 364.038 | 2,675.520 |
| Q2-2026 | 5,015.069 | 4,640.471 | 374.598 | 2,713.700 |
| Q3-2026 | 5,091.545 | 4,719.177 | 372.368 | 2,780.793 |

September 30 balance sheet: $4,719.177B liabilities + $372.368B equity = $5,091.545B assets (difference $0m). Rounded to the release's published units, $5.1T assets / $372B equity both match. The $666.645B increase in assets from December 2025 is a balance-sheet change, not a market-capitalization gain or an equivalent cash inflow.

## 3. Management guidance versus independently tested data

[October Q3 company presentation, slide 8 (PDF p9)](https://www.jpmorganchase.com/content/dam/jpmc/jpmorgan-chase-and-co/investor-relations/documents/quarterly-earnings/2026/3rd-quarter/2b5b9a7e-a968-4985-94ad-5fa949a08d1c.pdf#page=9):

| Metric | 9M reported (rounded) | Q4 company outlook | FY26 implied |
|---|---:|---:|---:|
| Managed NII excluding Markets | $71.7B | approx. $25.5B | approx. $97.2B |
| Managed NII | $78.2B | approx. $28.0B | approx. $106.2B |
| Adjusted expense | $81.1B | approx. $27.5B | approx. $108.6B |

These are the firm's published market-dependent assumptions, not SRBMPR forecasts. Each displayed sum reproduces exactly at the guidance's $0.1B precision. Managed NII is not the $77.913B 9M GAAP NII, and adjusted expense excludes firmwide legal expense. Company also gives approximate 3.2% Card Services net charge-off rate for FY2026. [Dec 9 CFO conference transcript, PDF p7](https://www.jpmorganchase.com/content/dam/jpmc/jpmorgan-chase-and-co/investor-relations/documents/events/2026/jpmorganchase-to-present-at-the-goldman-sachs-us-financial-services-conference/jpm-at-gs-fin-serv-conf-2026-transcript.pdf#page=7) indicates Q4 NII and expense were broadly on plan or marginally better than the October view. No numerical FY26 replacement from the conference is asserted. FY26 results are pending.

## 4. Who validated the original reports?

The [FY2025 signed audited financial statements](https://www.jpmorganchase.com/content/dam/jpmc/jpmorgan-chase-and-co/investor-relations/documents/audited-financial-statements-2025.pdf#page=2) identify **PricewaterhouseCoopers LLP**, PCAOB firm ID **238**, audit opinion dated February 13, 2026. PCAOB's original [Form AP dataset](https://assets.pcaobus.org/firm-filings/FirmFilings.zip) yields ten latest issuer filings for 2016–2025: **Daniel John Felgner**, engagement partner for 2021–2025 (FY2025 Form Filing ID 148469), and **Kathryn Susan Kaminsky**, 2016–2020. [Auditor history](auditor-history.csv). Quarterly 2026 reports are interim financial statements reviewed by PwC; this is distinct from an annual audit. FY2026 annual engagement partner and opinion must be verified when published. No private workpapers or transaction-level records obtained.

## 5. Reproducible audit of the published figures

**115 / 115** selected public-report arithmetic checks agree, including exact GAAP statement identities, quarter-to-cumulative checks (2025 and 2026), management's three displayed guidance additions, and two rounded headline checks. Tests use the original HTML table cells as listed in the 250-row frozen baseline; source files available at the original links, hashed individually. They do not establish completeness or accuracy of private ledgers or quality of PwC's work. 

**Reverse-engineering forward test**: frozen baseline SHA-256 `ed32d6ec9be2b3a7e0c7b996be80eddeae78fe46706a43a2df7c30a9279247d2`. After official results, compare independently reconstructed same-basis FY income-statement amounts = frozen 9M actual + actual Q4 to official full-year amounts, and reverse-calculate Q4 = FY - frozen 9M. Separate balance-sheet identities, guidance comparisons, and subsequent annual audit. See [frozen protocol](FORWARD-TEST.md). Status: **PENDING**; no invented future observations. Preserve this edition and create a separate result comparison.

**Research question to JPMorganChase and its original validator:** Can the forthcoming audited FY2026 consolidated statements be independently tied to the three interim reports, accounting basis, and actual Q4 movement, with any revisions explicitly reconciled?

Original evidence URLs, capture timestamps, hashes and filenames: [source register](original-source-register.csv). The official original logo is used for identification only, not to imply endorsement. Original founder photo as approved; no fabricated signature or professional stamp. This independent research is not investment advice.

**TIME IS PRICE. PRICE IS TIME.**  
**100% DATA CLARITY — our standard, not a guarantee.**
