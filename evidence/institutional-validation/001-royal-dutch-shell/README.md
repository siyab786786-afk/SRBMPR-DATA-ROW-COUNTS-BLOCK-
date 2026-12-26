# SRBMPR Institutional Validation Challenge 001
## Royal Dutch/Shell: Can the $2 billion estimate be independently validated?

![Siyab Raheman, approved original founder portrait](https://raw.githubusercontent.com/siyab786786-afk/SRBMPR-DATA-ROW-COUNTS-BLOCK-/d408fe1b94b0ae7c39d675cf79e35166e519a960/evidence/market-school/questions/001-liquidity/Siyab-Raheman-portrait.jpg)

**Publication date:** 26 December 2026, UAE (GST)  
**Author:** Siyab Raheman Gulwadi Abbushet — Founder, SRBMPR | Data Time Validator  
**Time Research:** Raziya Raheman  
**Evidence status:** Published-claim and analytical-sensitivity check; raw-data replication pending.

I am not presenting a professional licence, academic degree, or trading signal. I am presenting an evidence-first question. If my analysis is wrong, please identify the exact data, time, calculation or assumption that proves it. If it is useful, you are welcome to use the published finding.

### The original claim

Dávila, Graves and Parlatore's February 2022 NBER working paper, *The Value of Arbitrage* (No. 29744), Section 6 and Figure 7, describes a model-estimated welfare gain around USD 2 billion in 1996 for Royal Dutch/Shell, with a gap-closing transaction around USD 36 billion. Figure 7's note identifies 2 April 1996 as a date of extreme divergence, with market capitalization around USD 118 billion. These are estimated social welfare and transaction size, not observed trading profits. The 2024 journal article is a separate published version: see sources below.

The equity analysis uses daily prices and volumes, a 60:40 equalization arrangement and externally estimated square-root price impact. Its baseline coefficient is α = 0.000889. The authors explicitly discuss extrapolation beyond the observed trade-size range in the source study; this is a disclosed modeling limitation, not proof of misconduct.

### SRBMPR footprint — claim, assumption, measurement and result

| Case | Price-impact coefficient α | Implied welfare estimate | Implied gap-closing amount |
|---|---:|---:|---:|
| Half baseline | 0.0004445 | approx. USD 8 billion | approx. USD 144 billion |
| Reported baseline | 0.000889 | approx. USD 2 billion | approx. USD 36 billion |
| Twice baseline | 0.001778 | approx. USD 0.5 billion | approx. USD 9 billion |

Under the same square-root functional form, holding both instruments' prices, volumes, parity relationship and other inputs fixed, scaling the common coefficient by a factor k scales the implied closing size and integrated welfare by 1/k². This is a mathematical sensitivity calculation around the paper's rounded reported numbers, not a re-estimation from historical transaction data, a feasible trading plan, or an independently reproduced welfare result.

### Data continuity and reconciliation

The original working paper also describes CME FX futures data covering five pairs and five contract months from 15 December 2019 to 26 February 2021. Its Table OA-1 reports these transaction counts:

| AUD/USD | GBP/USD | CAD/USD | EUR/USD | JPY/USD | Total |
|---:|---:|---:|---:|---:|---:|
| 7,951,935 | 8,656,364 | 6,150,197 | 17,607,450 | 10,088,058 | **50,454,004** |

The arithmetic total reconciles. The appendix identifies both a time-based exclusion (3–5 PM Eastern Time in the price-impact analysis) and aggregation of multiple fills associated with one aggressive order. The exact post-filter and post-aggregation transaction counts have not been independently retrieved. This FX sample is separate from the Royal Dutch/Shell equity analysis and cannot be used as evidence of the equity result.

### Questions for independent verification

1. Can the exact original prices, adjusted parity ratio and rolling daily volumes for 2 April 1996 be provided with source records?
2. Can each calculation from the source observations to the reported $2 billion estimate be reproduced, including original inputs, transformations, exclusions and the final numerical integration?
3. What is the defensible uncertainty range when the price-impact coefficient and functional form change? Are the reported trade sizes within the empirical support of the underlying estimate?
4. How do the 50,454,004 reported CME transaction records reconcile to the final number of analytical observations? Please identify excluded and aggregated records, timestamp precision, and source limitations.
5. Under SRBMPR's separate behavioral-continuity question, can connected original events and their contributions be traced instead of silently treating a derived observation as an original record? This is a proposed research test, not a claim that the paper was required to use SRBMPR.

### Original evidence and downloads

- [NBER working paper, Section 6 / Figure 7](https://www.nber.org/system/files/working_papers/w29744/w29744.pdf#page=36)
- [Table OA-1 and Appendix E.1](https://www.nber.org/system/files/working_papers/w29744/w29744.pdf#page=67)
- [2024 Journal of Political Economy publication](https://doi.org/10.1086/728453)
- [Authors' published replication archive (Harvard Dataverse)](https://doi.org/10.7910/DVN/2KRC00)
- [SRBMPR Institutional Research evidence centre](https://srbmpr-news.bloomyflora2.chatgpt.site/institutional/)

**Status:** Arithmetic and conditional sensitivity independently checked. Full raw-data reconciliation and replication of the USD 2 billion estimate remain pending. Neither an error nor misconduct has been established.

---

**SRBMPR — Validate this data | Time with Evidence Archive**  
**WHO VALIDATES THE VALIDATOR?**  
Siyab Raheman — Founder / Data Time Validator  
Record: SRBMPR-INSTITUTIONAL-VALIDATION-001-20261226  
This text stamp identifies the research record; it is not an external certification.


## Evidence archive addendum — 26 December 2026

- [Live article and downloads on SRBMPR](https://srbmpr-news.bloomyflora2.chatgpt.site/institutional/challenge-001/)
- [Download the 3-page stamped PDF](https://srbmpr-news.bloomyflora2.chatgpt.site/institutional/challenge-001/SRBMPR-001-Royal-Dutch-Shell-Validation.pdf)
- [Download evidence ZIP](https://srbmpr-news.bloomyflora2.chatgpt.site/institutional/challenge-001/SRBMPR-001-Evidence-Archive.zip)
- [Model sensitivity CSV](SRBMPR-001-sensitivity.csv) · [CME count CSV](SRBMPR-001-CME-counts.csv) · [Source and checksum manifest](SRBMPR-001-manifest.json)
- [Frazzini, Israel and Moskowitz (2018), Table VII, Trading Costs](https://spinup-000d1a-wp-offload-media.s3.amazonaws.com/faculty/wp-content/uploads/sites/3/2021/08/Trading-Cost.pdf)

The full-sample 8.89 basis-point coefficient is from execution data spanning August 1998–June 2016, after the April 1996 observation. Daily prices and volumes alone do not identify causal historical price impact. The 1/alpha² sensitivity at beta = 0.5 is a property of the assumed model, not proof of an estimation error. The authors' replication archive was identified, but direct metadata access returned HTTP 403; the 1996 inputs remain unverified.

PDF SHA-256: `815abf5a88aa389b7d604ac986a4b27c32bfaf0fcd2e72a0544b94d4b95ca00d`  
ZIP SHA-256: `caa32f502d784f3babfc8f5f494aff1013bf46a20408d230cf0b36ab133b5e80`
