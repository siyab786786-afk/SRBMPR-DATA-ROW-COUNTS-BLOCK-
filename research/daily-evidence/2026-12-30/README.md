# SRBMPR Daily Evidence 2026-12-30 — Final NSE expiry and a DFM no-trade boundary

**Siyab Raheman — Global Raw Data Validator**  
**Raziya Raheman — Time Researcher**

## 001 — Final NSE monthly expiry, 29 December 2026

The final [official NSE F&O archive](https://archives.nseindia.com/content/fo/BhavCopy_NSE_FO_0_0_0_20261229_F_0000.csv.zip) was recovered on 30 December. ZIP SHA-256: `4501e0a76b47677301b056790f6540e128e2712bb33c145b035e5b43dee8ccf0`. The source contains 43,633 rows, all instrument IDs unique. Filtered NIFTY and BANKNIFTY options by actual expiry 29 December 2026 and CE/PE: 833 unique instruments.

| Scope | Contracts | Traded | No trade | Source transaction count |
|---|---:|---:|---:|---:|
| BANKNIFTY CE | 228 | 163 | 65 | 13,806,816 |
| BANKNIFTY PE | 229 | 171 | 58 | 15,320,979 |
| NIFTY CE | 187 | 149 | 38 | 44,143,300 |
| NIFTY PE | 189 | 162 | 27 | 44,921,473 |
| Total | 833 | 645 | 188 | 118,192,568 |

All 645 observed traded daily OHLC records satisfied H ≥ max(O,L,C) and L ≤ min(O,H,C). Zero volume and zero transaction count classifications agreed across all 833. No-trade source zeros are not traded candles. Transactions are reported exchange activity, not unique individuals. Native daily records cannot show which wick occurred first, intraday Entry/SL/Target execution, or future behavior.

The [official index CSV](https://archives.nseindia.com/content/indices/ind_close_all_29122026.csv) was also recovered independently (169 rows, no duplicate index names; SHA-256 `a22040fc155071405524c20bb4ee76f743d9113716d2f267bf763c7d77c1c696`). The earlier capture had 164 rows and a different hash; source version difference preserved, not adjudicated as an error. Nifty 50 closed 25,274.85 and Nifty Bank 62,849.75. These are index points, not contract premiums.

## 002 — IFA on Dubai Financial Market: announcement time versus an observed trade

- [DFM suspension notice](https://assets.dfm.ae/other/news-details?id=9daeb985-08db-4e31-97b1-dc91ac3fee46): published 29 Dec 08:06 UAE time; suspension effective 14:30 UAE time.
- [DFM resumption notice](https://assets.dfm.ae/other/news-details?id=83a0203d-8c31-4e9c-9e69-03eca74b9b78): published 29 Dec 15:30 UAE time. Elapsed between effective suspension and notice: 60 minutes; not independently verified execution interval.
- The [30 Dec DFM bulletin](https://service.dfm.ae/Bulletins) was downloaded HTTP 200, SHA-256 `fa7239a355e654d57ba35aa7871db46714315db451216e891d8db7282b9900b6`. IFA shows zero trades/volume, last trade date 9 Nov 2026, and carried close AED 5.95. The bulletin's zero open, high and low do not establish a zero-price trade. No micro entry or next price is inferred. Direct raw download of the individual announcement pages returned 503; their displayed text was observed via indexed official pages instead, and no byte checksum is asserted for those pages.

Separate exchange context: DFM's General Index closed 6,947.21 on 30 Dec versus 6,933.33 on 29 Dec, a 13.88 point change (approximately +0.20%). 29 Dec total trading value AED 911,614,981.44 includes AED 67,725,000 direct deals; reported aggregate arithmetic reconciles.

**Method:** preserve observation scope, native identifiers, source date, original values, no-trade status and distinct announcement versus execution times; compute only on observed values. This is a historical data integrity note, not a trading recommendation, a guaranteed forecast, or a reconstructed micro sequence. No restricted market data export is republished.