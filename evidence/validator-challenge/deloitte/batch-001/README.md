# SRBMPR — Deloitte initial 100 public-report sample

{
  "issuer_count": 50,
  "original_report_count": 100,
  "arithmetic_check_count": 248,
  "check_status": {
    "MATCHED": 246,
    "ROUNDING CONSISTENT \u2014 REVIEW": 2
  },
  "form_ap_metadata_status": {
    "MATCHED PCAOB METADATA": 98,
    "NO EXACT METADATA MATCH IN SNAPSHOT": 2
  },
  "known_disclosures": {
    "Otter Tail Corporation": "FY2025 original 10-K contained an incorrect audit report date (February 19, 2025); company filed a 10-K/A correcting it to February 18, 2026. Original https://www.sec.gov/Archives/edgar/data/1466593/000146659326000008/ottr-20251231.htm ; amended record used. This is company-disclosed, already-corrected document error, not a financial misstatement finding.",
    "Cytek Biosciences": "FY2024 auditor issued adverse internal-control opinion because of material weaknesses; distinct from financial statements opinion. FY2025 unqualified ICFR opinion after reported remediation. Source-disclosed finding; selected arithmetic matched.",
    "Broadridge Financial Solutions": "Two USD 0.1 million arithmetic residuals in displayed rounded figures. The filings disclose possible rounding differences; these are not demonstrated financial misstatements.",
    "ANSYS Inc.": "Selected last standalone reports FY2023 and FY2024 before later acquisition.",
    "Cornerstone Building Brands": "Public SEC reporting debt issuer; equity privately held.",
    "Seneca Foods": "Signed auditor reports and statements in incorporated exhibits: source 10-Ks https://www.sec.gov/Archives/edgar/data/88948/000143774926020290/senea20260331_10k.htm and https://www.sec.gov/Archives/edgar/data/88948/000143774925020197/senea20250331_10k.htm.",
    "Microsoft Corporation": "Original FY2025/2026 statements, public arithmetic review; FY2026 Note 1 discloses presentation recast of two FY2025 operating cash flow adjustments by opposite USD 4.72 billion values, total unchanged. See existing detailed evidence record."
  },
  "scope": "Initial non-random public-report sample; latest available selected years, not oldest 100 chronological Form AP entries. 100 distinct SEC report URLs, two reports per issuer. Full transaction and auditor workpaper validation unavailable."
}

Read ARTICLE-INDEX.md for 50 distinct company articles. Each arithmetic check is independently recomputable by summing the signed addends in ARITHMETIC-CHECKS.csv. Source report SHA-256 not available for these public webpage transcriptions; package SHA-256 protects derived files only.
