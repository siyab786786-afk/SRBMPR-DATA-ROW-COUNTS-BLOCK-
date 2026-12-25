# SRBMPR MARKET NEWS 2027 — WHO VALIDATES THE VALIDATOR?
## Institutional Research Paper 002 | Original Deloitte Batch 001 company 025 | Microsoft Corporation
**25 December 2026 GST — Siyab Raheman Gulwadi Abbushet, Independent Market Behavior Researcher**

![SRBMPR original company 025 research poster](SRBMPR-025-Microsoft-Research-Poster.jpg)

## 1 — Validator first: ten fiscal years
Microsoft's audited consolidated statements identify Deloitte & Touche LLP, PCAOB firm ID 34. The official [PCAOB Form AP archive](https://assets.pcaobus.org/firm-filings/FirmFilings.zip), captured 24 December 2026 23:31:46 UTC, records twelve latest-form rows for ten fiscal years FY2017–FY2026. Multiple rows are retained for FY2024 and FY2026; they are not counted as separate annual reports.

| Fiscal years | Public engagement partner | Form AP IDs |
|---|---|---|
| 2017–2019 | Stephen Charles Sinwell | 11400, 29032, 45131 |
| 2020–2024 | Michael Scott Thompson | 59760, 77648, 94743, 111846, 128008, 130592 |
| 2025–2026 | Diane Olsofka Wallace | 143118, 158253, 160161 |

[Original partner history, dates and public partner IDs](engagement-partner-history.csv). The opinions are signed by the firm; these are publicly disclosed engagement partners, not individual handwritten signatures. The prior Deloitte 100-report pilot is preserved, including [Microsoft's existing 52/52 selected arithmetic results](https://github.com/siyab786786-afk/SRBMPR-DATA-ROW-COUNTS-BLOCK-/blob/3ac878493289acc07af8a99ebb8044d30a4abc37/evidence/corporate-report-revalidation/2026-12-25/MICROSOFT-FY2025-FY2026.md). No repeat count is added for those prior tests.

The [PCAOB public 2024 inspection report](https://assets.pcaobus.org/pcaob-dev/docs/default-source/inspections/documents/104-2025-036-deloitte.pdf) documented 9 of 63 inspected audits in Part I.A. This is a selected oversight sample, not a Microsoft-specific finding and not an overall firm-quality rating. No misconduct by Microsoft or the named partners is established.

## 2 — Original company claims and source boundaries

Microsoft Corporation is a global technology company (CIK 789019; Nasdaq MSFT). The 10-K cover pages report the market value of shares held by non-affiliates (public float), not full market capitalization or cash in the company's bank account. Original SEC filings FY2017–2026 and five same-date Dec quarter 10-Qs were downloaded (15 original documents, HTTP 200). [Annual register and SHA-256](original-report-register.csv) | [Quarterly register and SHA-256](quarterly-report-register.csv).

Published non-affiliate market value:

| Measurement date | Published approximate public float | Original report |
|---|---:|---|
| 31 Dec 2021 | $2.5 trillion | [FY2022 10-K](https://www.sec.gov/Archives/edgar/data/789019/000156459022026876/msft-10k_20220630.htm) |
| 31 Dec 2022 | $1.8 trillion | [FY2023 10-K](https://www.sec.gov/Archives/edgar/data/789019/000095017023035122/msft-20230630.htm) |
| 31 Dec 2023 | $2.8 trillion | [FY2024 10-K](https://www.sec.gov/Archives/edgar/data/789019/000095017024087843/msft-20240630.htm) |
| 31 Dec 2024 | $3.1 trillion | [FY2025 10-K](https://www.sec.gov/Archives/edgar/data/789019/000095017025100235/msft-20250630.htm) |
| 31 Dec 2025 | $3.6 trillion | [FY2026 10-K](https://www.sec.gov/Archives/edgar/data/789019/000119312526323660/msft-20260630.htm) |

The 2021→2022 change in these rounded disclosures is approximately -$0.7 trillion, not an outflow. The annual-report cover measure and the annual financial-statement audit opinion have different scope: the auditor does not guarantee a stock-market price or investor profits.

## 3 — Independent price, time and quantity comparison

The [SEC company facts data](https://data.sec.gov/api/xbrl/companyfacts/CIK0000789019.json) supplied the quarter-end shares outstanding (reported to the nearest million) and non-affiliate market values. Daily OHLCV data came from [Yahoo Finance's MSFT daily chart endpoint](https://query1.finance.yahoo.com/v8/finance/chart/MSFT?period1=1640390400&period2=1767484800&interval=1d&events=history), a market-data provider rather than an exchange-certified transaction tape. The exact captured response and URL are preserved in the archive; the official Nasdaq endpoint was unavailable. Non-trading calendar dates use the preceding trading session. The daily timestamps locate the bar opening, not individual prints or high/low event times.

| Measurement date | Last trading session close | Outstanding shares (billions, rounded) | Estimated full equity market value | Reported full-day volume |
|---|---:|---:|---:|---:|
| 2021-12-31 | $336.32 | 7.500 | $2.522400T | 18,000,800 |
| 2022-12-31 | $239.82 (Dec 30) | 7.447 | $1.78593954T | 21,938,500 |
| 2023-12-31 | $376.04 (Dec 29) | 7.432 | $2.79472928T | 18,730,800 |
| 2024-12-31 | $421.50 | 7.435 | $3.13385250T | 13,246,500 |
| 2025-12-31 | $483.62 | 7.429 | $3.59281298T | 15,601,600 |

[Source-linked calculations and bar timestamps](market-value-reconciliation.csv). Price times shares outstanding is an estimate of full equity market value, distinct from the published public float. It is limited by the original rounded share counts and the independently retrieved daily price source.

From the two 2021 and 2022 endpoints:

- Price decline: $96.50/share (-28.69%).
- Estimated equity value decline: $736.46046 billion (-29.20%).
- Exact arithmetic bridge on displayed inputs: price effect -$723.750 billion at the starting share count, share-count effect -$12.71046 billion at the final price.
- The final 2022 trading day's reported 21,938,500 share volume is 0.2946% of the 7.447 billion shares outstanding. That is volume for one session, not unique holders, closing-auction volume, net sales, the aggregate annual traded volume, or realized losses.

During 2022, 251 daily bars were retrieved. The observed high was $338.00 on January 3 (bar opening 14:30 UTC) and the low $213.43 on November 4 (bar opening 13:30 UTC). Exact intraday execution or extreme-touch timestamps are absent. No SRBMPR entry or stop-loss is inferred from these daily records.

## 4 — Was this $736 billion removed from the company's bank account?

No. Market value reflects a marginal price applied to outstanding shares. A shareholder's realized loss needs an actual sale and cost basis; unrealized loss reflects the change in the value of unsold holdings. Operating income compares revenue and operating expenses; it is not itself cash flow. Reported trading volume cannot establish the total realized losses of investors, and a decrease in market cap does not establish a cash withdrawal by the company.

To compare the same calendar year, recompute calendar 2022 from the [FY2022 10-K](https://www.sec.gov/Archives/edgar/data/789019/000156459022026876/msft-10k_20220630.htm), [six months ended Dec 2021 10-Q](https://www.sec.gov/Archives/edgar/data/789019/000156459022002324/msft-10q_20211231.htm) and [six months ended Dec 2022 10-Q](https://www.sec.gov/Archives/edgar/data/789019/000156459023000733/msft-10q_20221231.htm):

| USD billions | FY2022 | Less Jul-Dec 2021 | Plus Jul-Dec 2022 | Calendar 2022 reconstructed |
|---|---:|---:|---:|---:|
| Operating income | 83.383 | 42.485 | 41.917 | +82.815 |
| Net income | 72.738 | 39.270 | 33.981 | +67.449 |
| Operating cash flow | 89.035 | 39.020 | 34.371 | +84.386 |

[Reproducible calendar financial reconstructions](calendar-2022-calculations.csv). These calculated calendar totals are not a separately audited calendar-year statement. The December 2021 and December 2022 10-Qs respectively report cash and cash equivalents of $20.604B and $15.646B, a decrease of $4.958B, not $736.46B. Cash balances can change through investing and financing as well as operating cash flow. No cause of the market-price decline is asserted from this arithmetic alone, and investor-specific realized losses are not known.

## 5 — One evidence-based research question

**How can market-value changes, investor realized losses and actual company cash flows be disclosed together, without confusing one with another?**

The required records for further testing are exchange-certified trade prints, same-date unrounded issued/outstanding/affiliate-excluded share counts, individual investor cost bases and realized transactions (only where lawful), and audited statements plus their declared scope. This report is public data research, not an audit opinion or a forecast. The original 10-Ks disclose risks and financial results; this study does not demonstrate that a specific prior valuation or audit opinion was false, or establish grounds for regulatory or legal action.

### Original evidence and reproduction
[Original Company 025 article](https://srbmpr-news.bloomyflora2.chatgpt.site/validator/articles/025-microsoft-corporation/). [Checksums](SHA256SUMS.txt) and [verification script](verify.py) are for the full evidence ZIP. The original source book and original numbering remain unchanged. Official Microsoft and Deloitte wordmarks identify the research subjects only; no affiliation or endorsement. The founder's approved portrait is used unaltered. No authentic approved handwritten signature/stamp or professional photographs of the engagement partners were available for this publication, and none were invented.

**SRBMPR MARKET NEWS 2027 | 100% DATA CLARITY as a research standard.**  
**My data is my decision. Market data is market decision.**  
**TIME IS PRICE. PRICE IS TIME.**
