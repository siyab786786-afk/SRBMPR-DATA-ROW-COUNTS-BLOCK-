# SRBMPR 2027 — Happy New Year

Siyab Raheman Gulwadi Abbushet — Founder, SRBMPR  
Raziya Raheman — Co-Founder & Time Researcher

![New Year research cover](SRBMPR-2027-New-Year-Research-Seal.png)

## What is in this register

The CSV contains 10,000 distinct Indian company reference records selected from the GLEIF Golden Copy published 28 December 2026. The checks cover LEI format and MOD 97, the shape of the reported CIN, uniqueness within the output, and the selected-field hash carried from the source extract. The GLEIF record reports ACTIVE / ISSUED and uses registration authority RA000394. These are source-reported statuses.

These checks do not confirm current MCA registration or licensing, financial statements, company valuation, or a year of market prices, trades, dividends, futures, options or bonds. Those annual data checks remain NOT_CHECKED. This register is not a trading signal or a recommendation.

## Reproduce

1. Obtain the dated GLEIF Golden Copy and registration-authority list from the URLs in `gleif-source-manifest.json` and `gleif-registration-authorities.csv`. Verify the ZIP SHA-256 against the manifest.
2. Run `python3 extract_india_lei.py gleif-lei-golden-copy.csv.zip gleif-registration-authorities.csv output`.
3. Run `python3 build_verify.py output/india-lei-register.csv output-10000`.
4. Compare the generated CSV SHA-256 to `summary.json`. Source order is preserved.

GLEIF data is available under CC0. Source and access information are at https://www.gleif.org/en/about/open-data and https://www.gleif.org/en/lei-data/gleif-golden-copy.

![Original source and local checks](SRBMPR-Evidence-Flow.png)

## GCC real estate

The separate `gcc-real-estate-observations.csv` is a register of published figures with their actual geographic scope, reporting periods, units and official source links. See `gcc-checks.json` for calculations. The figures are not a full-year transaction database. UAE observations cover Dubai and Abu Dhabi only. The Oman values were read from the online NCSI bulletin; its original PDF could not be downloaded locally. The Bahrain source image does not explicitly state a value unit, so only transaction counts are included.

Source documents and permissions should be checked before further republication. Without evidence, never speak.

The exact dated GLEIF ZIP and its SHA-256 are in `gleif-source-manifest.json`.
The authority list is from https://www.gleif.org/lei-data/code-lists/gleif-registration-authorities-list/2026-09-30_ra-list-v1.9.csv.
Run `python3 gcc-verify.py` to recheck the arithmetic of the GCC register.
