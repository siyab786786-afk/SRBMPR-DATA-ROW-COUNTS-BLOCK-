# Evidence before conclusions | Research validation, not criticism

**SRBMPR — Market Data & AI Evaluation | 27 December 2026 (Dubai)**

**Siyab Raheman Gulwadi Abbushet — Founder & Framework Developer**  
**Raziya Raheman — Co-Founder & Time Researcher**

I am a student of the market. When a useful idea is published, I want to learn from it, reproduce the measurement and make the evidence easier to examine. This is a constructive educational review. It is not an allegation of misconduct, an investment recommendation or a claim that SRBMPR outperforms another system.

## Case 01 | Financial research: January seasonality

**What we learned:** [The Kobeissi Letter's December 27 post](https://lnkd.in/p/dGbXizp3) summarizes long-run January seasonality. This is a useful descriptive statistic. It is not a deterministic forecast.

**What we independently recalculated:** Ten consecutive completed January windows from the S&P 500 daily price index, [S&P Dow Jones Indices via FRED](https://fred.stlouisfed.org/data/SP500). No year omitted; dividends excluded. Each observation compares the last available market close in the preceding December with the last available close in January.

![Original SRBMPR sample chart](january-returns.svg)

| Year | Start observation | End observation | Price return |
|---:|:---|:---|---:|
| 2017 | 2016-12-30 | 2017-01-31 | +1.79% |
| 2018 | 2017-12-29 | 2018-01-31 | +5.62% |
| 2019 | 2018-12-31 | 2019-01-31 | +7.87% |
| 2020 | 2019-12-31 | 2020-01-31 | -0.16% |
| 2021 | 2020-12-31 | 2021-01-29 | -1.11% |
| 2022 | 2021-12-31 | 2022-01-31 | -5.26% |
| 2023 | 2022-12-30 | 2023-01-31 | +6.18% |
| 2024 | 2023-12-29 | 2024-01-31 | +1.59% |
| 2025 | 2024-12-31 | 2025-01-31 | +2.70% |
| 2026 | 2025-12-31 | 2026-01-30 | +1.37% |

**Calculation:** 100 × (January-end close / prior December-end close − 1). Use the source table and exact date pairs above. The arithmetic mean of the ten unrounded calculated returns is **+2.057255%**; positive observations **7/10 (70%)**, negative **3/10 (30%)**. The latest four positive returns reconcile with the index provider's original commentary: [2023](https://www.spglobal.com/spdji/en/documents/commentary/market-attributes-us-equities-202302.pdf), [2024](https://www.spglobal.com/spdji/en/documents/commentary/market-attributes-us-equities-202401.pdf), [2025](https://www.spglobal.com/spdji/en/documents/commentary/market-attributes-us-equities-202501.pdf), [2026](https://www.spglobal.com/spdji/en/documents/performance-reports/dashboard-sp-500-options-strategy-indices-2026-01.pdf). This is a separate recent-window sample, not a reproduction of every year since 1928. FRED provides a ten-year daily history; no licensed raw history is redistributed here.

**Historical boundary:** [S&P's index methodology](https://www.spglobal.com/spdji/en/documents/methodologies/methodology-sp-us-indices.pdf) gives the first value date as January 3, 1928, and index launch as March 4, 1957. S&P identifies pre-launch index values as back-tested information. A complete long-window study should distinguish reconstructed history from actual post-launch observations, use the correct first return boundary, and disclose the exact cutoff, price/total-return version, denominator and missing observations.

**Improvement question:** Can the analyst provide the complete, licensed point-in-time series, December 1927 boundary treatment, code and all positive/negative years? Show sample-size sensitivity and out-of-sample performance before drawing a predictive conclusion. The 1928–2026 average, hit rate and sector comparison are **not independently reproduced** here. Neither the recent +2.06% nor a historical +1.2% average establishes January 2027's result.

## Case 02 | AI research: visual document retrieval

**What we learned:** [webAI-ColVec1.1-4b](https://huggingface.co/webAI-Official/webAI-ColVec1.1-4b) and [8b](https://huggingface.co/webAI-Official/webAI-ColVec1.1-8b) embed document pages and text queries so relevant pages can be retrieved, including charts and tables. The [ViDoRe V3 research benchmark](https://arxiv.org/abs/2601.08620) tests retrieval across ten enterprise document tasks (eight public, two private). The model card documents its evaluation environment and a July 31, 2026 comparison snapshot. A later [MTEB leaderboard](https://leaderboard.mteb.org/benchmark/ViDoRe%28v3%29) can display different rankings as submissions and ranking methods change.

**Arithmetic-level verification (on published scores only):**

| Model | Public mean recomputed | Private mean recomputed | Ten-task mean recomputed | Published final |
|---|---:|---:|---:|---:|
| ColVec1.1-8b | 65.31875 | 63.475 | 64.950 | 64.95 |
| ColVec1.1-4b | 64.2375 | 62.53 | 63.896 | 63.90 |

The two overall means match at the displayed precision. Recalculation uses the ten 2-decimal task results from the [publisher's table](https://huggingface.co/webAI-Official/webAI-ColVec1.1-4b/blob/main/README.md); final = (8 × public mean + 2 × private mean) / 10. The 8b private result reconstructed from the *rounded* task scores is 63.475; the model card displays 63.47 from the unrounded canonical artifacts. The 0.005 difference is consistent with rounding and is not evidence of an error.

The metric is normalized discounted cumulative gain at rank ten (nDCG@10), scaled to 0–100, not a percentage of correct answers. It measures ranking quality, with highly relevant documents closer to the top rewarded more. A gap from 100 is not proof of missing records, and a perfect score is not a promised attainable outcome. Private benchmark results cannot be labeled independently reproduced without an authorized evaluation. Neither model was executed by SRBMPR for this review. The weights are labeled under a non-commercial license, so production or paid deployment requires suitable rights.

**Improvement question:** Add document version and timestamp, dataset split and hashes where publishable, confidence intervals, query-level error categories, retrieval latency, failure cases, numerical exactness and independent held-out testing. Then evaluate our own evidence retrieval on a predeclared set of research documents rather than claiming we outperform the leaderboard.

## Case 03 | Enterprise automation: a Genesis launch announcement

**What we learned:** A screenshot supplied for educational review shows a GreatLuxs Digital announcement for an AI business platform called Genesis, with a central orchestration layer, business intelligence, strategic intelligence and personal assistance. The [public company page](https://in.linkedin.com/company/greatluxs-digital) identifies the company as a digital services business.

The architectural illustration communicates a product concept clearly. The supplied announcement alone does not establish operational reliability, security, time savings, customers or production performance. A shared word such as “Genesis” does not establish technical equivalence or ownership. No claim is made that the product is incorrect.

**Improvement question:** Publish one anonymized, consented input-to-output workflow with task ID, timestamps, authorized original data, expected output, actual output, exception count, latency, resource cost and human review. Report both successes and failures. Do not label the concept as validated before such tests are performed.

## SRBMPR's proposed professional reporting pattern

```text
SOURCE / PROVENANCE
        ↓
POINT-IN-TIME DATA + VERSION
        ↓
PREDECLARED MEASUREMENT + EXCEPTION RULES
        ↓
REPRODUCIBLE CALCULATION / HELD-OUT TEST
        ↓
COVERAGE + UNCERTAINTY + LIMITATIONS
        ↓
RESEARCH EVIDENCE REGISTER + INDEPENDENT REVIEW
```

In quantitative finance, this means precisely defined returns, explicit sampling frames, timestamp integrity, a baseline, and out-of-sample tests. In AI evaluation, this means documented model versions, benchmark splits, calibrated interpretation of scores, and errors that remain visible. In enterprise automation, this means observable acceptance criteria and performance logs.

**Our standard is complete accountability for the evidence reviewed, not an assertion of 100% accuracy or guaranteed outcomes.** When the evidence is sufficient, mark the check reproduced. When an answer has not been established, mark it unresolved and state the next test. Never change the source record to make the result fit.

SRBMPR — independent educational research. Not an accredited qualification, trading signal or guarantee of future market performance. Research checksum/commit establishes version integrity, not truth of every claim.
