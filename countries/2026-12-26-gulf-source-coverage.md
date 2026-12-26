# SRBMPR | Gulf country source and coverage register | 26 December 2026

Siyab Raheman — Independent Data Time Validator | https://srbmprsiyab.com

| Country / market | Official count or capture | Scope |
|---|---|---|
| UAE / ADX | 104 listed public/private companies | [ADX equity directory](https://www.adx.ae/issuers/how-to-raise-capital/equities), [issuer directory](https://www.adx.ae/en/issuers/issuers-information/issuers-directory) |
| UAE / DFM | 66 share rows, 2 ETFs, 2 REITs reconciled for 25 Dec 2026 | [DFM bulletin](https://service.dfm.ae/Bulletins/), [listed securities](https://www.dfm.ae/the-exchange/market-information/listed-securities), [SRBMPR source evidence](https://github.com/siyab786786-afk/SRBMPR-DATA-ROW-COUNTS-BLOCK-/blob/ab65b3387fc0a48009eb28b38eca0089fa05a7d6/countries/AE/2026-12-26-market-evidence.md) |
| Saudi Arabia / Saudi Exchange | 266 listed companies at 2025 year-end; 272 symbols displayed on the August 2026 homepage capture | [2025 annual report](https://www.saudiexchange.sa/wps/wcm/connect/a966b306-da8f-4934-89d9-a159ac4d5165/Saudi%2BExchange%2BStatistical%2BAnnual%2BReport%2B2025.pdf?CACHEID=ROOTWORKSPACE-a966b306-da8f-4934-89d9-a159ac4d5165-pKTIY5h&MOD=AJPERES#page=5), [Saudi Exchange](https://www.saudiexchange.sa/) |
| Qatar / QSE | 56 listed companies following Dandy listing, 16 Nov 2026 | [official announcement](https://www.qe.com.qa/en/displaynewsdetails/?InfoID=47378), [listed companies](https://www.qe.com.qa/listed-companies) |
| Bahrain / BHB | 60 captured instrument records: 40 local equity-section rows (including one fund), one foreign equity, one BIM equity, 18 bond/sukuk rows | [official security identifier register](https://bahrainbourse.com/EN/BAHRAIN%20CLEAR/ISINCODES), [captured public CSV](https://github.com/siyab786786-afk/SRBMPR-DATA-ROW-COUNTS-BLOCK-/blob/b191b5105ddbb8b63f81eaedf33a957fed48b09d/countries/BH/2026-12-26-instrument-identity-register.csv) |

Bahrain identifier test: 59 pass ISIN format and checksum, one source exception GDEV38.BND (source displays symbol instead of ISIN). A checksum does not confirm price, trading status, or instrument validity; listing rows may include matured/suspended instruments. Listing counts have different dates and coverage, and cannot be added as unique companies without reconciliation.

## Required record structure (per country, exchange and asset)
Original instrument ID, asset class, venue, currency, original source, observation date/time with precision, price or yield with units, actual historical daily/weekly/monthly/annual OHLC, final close at period completion, exact FOOT STAMP only with raw event ID and time; forecast issued at a documented timestamp with an immutable freeze record. Next-month, three-month, six-month and next-year high are separate forecast periods. No December 2026 final value before close; no fabricated price values, forecast or historical validation. Bond price and yield are separate series; property transactions use their original observation intervals.

Price records for every Gulf listed security are NOT collected; first Bahrain identity registry establishes only instrument IDs. UAE partial source evidence and existing 25-asset daily/weekly/monthly reports remain available via [public historical evidence library](https://srbmpr-institutional-research.bloomyflora2.chatgpt.site/year-end/). Native original app import not verified.

**WITHOUT EVIDENCE, NEVER SPEAK.**
