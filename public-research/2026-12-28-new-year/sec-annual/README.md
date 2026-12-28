# SRBMPR 2027 — SEC annual filing supplement

Siyab Raheman Gulwadi Abbushet — Founder, SRBMPR  
Raziya Raheman — Co-Founder & Time Researcher

This supplement extracts reported annual revenue and income from SEC Company Facts for distinct SEC CIKs. Each pair must share the same filing accession, currency, start and end dates and have a duration of 330–400 days. The output identifies the exact taxonomy and tags, filing link, source member hash, and the fiscal period. Fiscal years vary. A CIK identifies a filer and does not establish a globally unique operating company.

These are reported annual financial facts, not independently audited values or market valuations. The balance-check column refers to the earlier arithmetic check of the selected filing's assets, liabilities and equity. MATCH means that arithmetic reconciled. REVIEW and ACCESS_REQUIRED remain as recorded. No full-year prices, dividends, trades, options or bonds were checked in this supplement.

## Reproduction

The SEC bulk source is https://www.sec.gov/Archives/edgar/daily-index/xbrl/companyfacts.zip . Its dated download hash is recorded in `bulk-source.json`. The SEC may replace the bulk file with a newer snapshot. The build also requires the earlier SRBMPR balance register identified by SHA-256 in `annual-summary.json` and its accompanying methodology. Use the original snapshot for exact reproduction.

Decompress `sec-balance-register.csv.gz` first. Run `python3 build_annual.py COMPANYFACTS_ZIP sec-balance-register.csv OUTPUT_DIR --limit 10000`. Records are considered by latest fiscal end and filing date first, with the available scope and ambiguities described in the code. Run `python3 verify_annual.py OUTPUT_DIR` to recheck the extracted figures against the preserved selected SEC fact objects and output hashes.

SEC data documentation is at https://www.sec.gov/search-filings/edgar-application-programming-interfaces . Annual facts are as reported in the selected filing. Different income tags may represent different attribution scopes. Consult the linked filing before comparing entities.

WITHOUT EVIDENCE, NEVER SPEAK.

The selected records span fiscal ends 2012-2026. Of 10,000 records, 4,858 have fiscal ends in 2025 or 2026. The rest are older historical filings.
