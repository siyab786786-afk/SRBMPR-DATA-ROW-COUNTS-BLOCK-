# SRBMPR MARKET NEWS 2027 — WHO VALIDATES THE VALIDATOR?
## Original company 021 | KKR Real Estate Finance Trust Inc. | Real estate priority research
**25 December 2026 GST • Independent Researcher: Siyab Raheman Gulwadi Abbushet**

![SRBMPR research poster 021](SRBMPR-021-KREF-Research-Poster.jpg)

This is a new, separately dated extension to the [original article 021](https://github.com/siyab786786-afk/SRBMPR-DATA-ROW-COUNTS-BLOCK-/blob/b3846437827eb6c2aef19aef1be569977db341f2/evidence/validator-challenge/deloitte/batch-001/articles/021-KKR-Real-Estate-Finance-Trust.md). Original company number, source evidence and calculations remain intact. Real estate is the research priority; the earlier numbering is not changed.

## 1. Validator first: Deloitte & Touche LLP

The original annual reports identify Deloitte & Touche LLP, PCAOB firm ID 34. In the [official PCAOB Form AP archive](https://assets.pcaobus.org/firm-filings/FirmFilings.zip) captured 24 Dec 2026 23:31:46 UTC, ten records match the issuer CIK 1631596, covering fiscal years 2016–2025. The signed opinions are firm opinions, while Form AP names the engagement partner, not an individual handwritten signature.

| Fiscal years | Engagement partner | Form AP IDs |
|---|---|---|
| 2016 | Eric Matthew Rubin | 6034 |
| 2017–2021 | Bradley Niedzielski | 19466, 34036, 50269, 66148, 83174 |
| 2022–2025 | Ibrahim Olanrewaju Yusuf | 100674, 117149, 132452, 147586 |

[Ten-year partner register with dates and IDs](engagement-partner-history.csv). The historic PCAOB source ZIP SHA-256 is `535bd156e18627fc9acede2777c65f9282339610b725f1c81219ad0aa3048325`. This is linked to ten retrieved public annual/prospectus financial reports; the nine-month 2026 filing is an additional unaudited subsequent observation. The 100-report Deloitte sample already published is a selected recent-year pilot, not a completed chronological 20-year examination.

### Independent oversight

The [PCAOB 2024 Deloitte inspection report, released 26 February 2025](https://assets.pcaobus.org/pcaob-dev/docs/default-source/inspections/documents/104-2025-036-deloitte.pdf) identifies Part I.A deficiencies in 9 of 63 inspected audits (2024), 12 of 56 (2023) and 9 of 53 (2022). These selected inspection results are not representative performance scores, and no KREF-specific inspection deficiency or responsibility of the named engagement partners is established by the public report. The original inspection PDF is retained locally in the evidence package; SHA-256 `89d1cc88903e5fd5b60704327f25a98f9da6e7d174daba376e2d31d9c54bbe2f`.

## 2. Company and historical original evidence

KREF is a mortgage REIT established in 2014, focused on commercial real-estate lending. In its [2017 IPO prospectus](https://www.sec.gov/Archives/edgar/data/1631596/000104746917003215/a2232082z424b4.htm) it described a senior real-estate lending strategy and disclosed relevant investment and financing risks. The initial offer price was $20.50 per share; this is an offering price, not an appraisal of its loan collateral or a guarantee of return. [Original 2016 audited statements in S-11/A](https://www.sec.gov/Archives/edgar/data/1631596/000104746917002919/a2231894zs-11a.htm).

Nine annual SEC 10-Ks for FY2017–FY2025, the 2016 audited prospectus statements, and the September 2026 10-Q were retrieved directly from the SEC. All 11 responses returned HTTP 200. [Original report register, URLs, byte counts and SHA-256](original-report-register.csv). The 2025 company annual-report cover and official brand logos are used only for subject identification.

![Original company annual report cover, FY2025](cover.png)
 [Official annual report](https://www.kkrreit.com/~/media/Files/K/KKR-V2/reports-and-presentations/kref-2025-annual-report.pdf).

## 3. Original methodology and valuation boundary

The [FY2024 audit opinion](https://www.sec.gov/Archives/edgar/data/1631596/000163159625000012/kref-20241231.htm) and [FY2025 audit opinion](https://www.sec.gov/Archives/edgar/data/1631596/000162828026005092/kref-20251231.htm) identify credit-loss estimation, collateral valuation and real-estate-owned fair value as complex audit topics. KREF used a remaining-maturity loss methodology with comparable commercial mortgage-backed-security loss history adjusted for macroeconomic expectations. For collateral-dependent impaired loans, expected losses use estimated collateral fair value relative to loan amortized cost. The auditor described testing controls, model assumptions, arithmetic and relevant data with specialist assistance.

Property-level original appraisal firms, named individual property appraisers, signed reports, rent rolls, cap-rate inputs and auditor workpapers could not be independently retrieved. These are separate from the Deloitte audited financial statements. We will not substitute the audit firm for an unidentified independent property valuer.

## 4. Historical outcome and reproducible calculation

The original reports disclose impaired loans and gross credit-loss write-offs. All amounts below are USD thousands, as presented in Note 3 (FY2024 annual, FY2025 annual, and September 2026 interim):

| Period | Opening total allowance | Net provision | Write-offs | Recoveries | FX | Recomputed ending | Published ending | Difference |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| FY2023 | 111112 | 175116 | -73706 | 0 | 0 | 212522 | 212522 | 0 |
| FY2024 | 212522 | 80605 | -173771 | 225 | 0 | 119581 | 119581 | 0 |
| FY2025 | 119581 | 119372 | -34828 | 0 | 0 | 204125 | 204125 | 0 |
| 9M2026 | 204125 | 150010 | -165541 | 0 | -53 | 188541 | 188541 | 0 |

The independent calculation also reconciles funded loans and unfunded commitments separately, resulting in **12/12 selected roll-forwards matched**. [All signed input values and differences](independent-CECL-calculations.csv). Gross reported write-offs over the four non-overlapping periods sum to $447.846 million; this is not an investment return or the loss on one individual property.

Risk-rated 5 loan outstanding principal rose from $305.738m at December 2024 (two loans) to $572.191m at December 2025 (four loans), an 87.15% increase. Total credit-loss allowance rose by $84.544m, from $119.581m to $204.125m (+70.70%). A reserve estimate may change for new risks, revised assumptions and recoveries, so the subsequent charges do not by themselves establish that an earlier estimate was wrong.

The [September 2026 10-Q](https://www.sec.gov/Archives/edgar/data/1631596/000162828026067912/kref-20260930.htm) reported $165.541m gross write-offs for the nine months ending September 30, as well as $150.010m net provision, attributable primarily to additional reserves for high-risk office loans. It also reports substantial repayments and portfolio changes; decline in held-for-investment balances is not equivalent to realized credit loss. The interim statements are unaudited and nine months cannot be directly equated with a complete annual period.

### One identified asset: Boston life science loan

The FY2025 10-K identified a risk-rated 5 Boston life-science loan dating from April 2021, with $164.1m outstanding principal and amortized cost at year-end and nonaccrual status starting June 2025. The September 2026 10-Q discloses that in June 2026 the company and an unrelated party acquired a Boston life-science property by deed in lieu of foreclosure and formed a 50/50 economic-interest joint venture; the company's Q3 supplemental disclosure identifies the risk-rated 5 Boston loan as resolved. The public record alone does not establish a loan-specific realized loss or show the original independent valuation certificate. The relationship is supported by the [company's Q3 supplemental filing](https://www.sec.gov/Archives/edgar/data/1631596/000162828026067907/q326krefsupplemental.htm), not by private documents.

## 5. Open question 021

**What loan-level collateral assumptions and recovery evidence reconcile the USD 165.541m of 2026 write-offs with earlier credit-loss estimates?**

We invite a source-linked clarification, not an accusation. To test individual valuations we need the original signed appraisal, date and responsible appraisers, cash-flow assumptions, comparable transactions, loan balances, prior reserves, later charges, collateral disposition/recovery records, and applicable accounting treatment. A lender's disclosed risk, asset impairment, or arithmetic consistency alone is not evidence that a validator acted improperly. No insolvency, false promotion, or audit failure is established.

**Evidence disclosure:** official KREF and Deloitte logos from their [issuer](https://www.kkrreit.com/) and [auditor](https://www.deloitte.com/us/en.html) websites identify the research subjects; no endorsement or affiliation. The founder's previously approved portrait is unaltered. A verified professional photograph of the engagement partner and the founder's approved handwritten signature/stamp were not available, and have not been invented.

**Siyab Raheman Gulwadi Abbushet**  
Independent Market Behavior Researcher | SRBMPR Framework Developer  
100% DATA CLARITY — research standard; not a promise of future outcomes.  
My data is my decision. Market data is market decision.
