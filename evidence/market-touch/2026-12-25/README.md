# SRBMPR | 25 December 2026 — Final-session evidence

**WHO VALIDATES THE VALIDATOR?**  
Siyab Raheman Gulwadi Abbushet — independent research.

## Closed-session verification

Ten Binance Spot UTC daily candles for 24 December were checked. All twenty daily high/low last-touch aggregate-trade witnesses were matched. BTCUSDT high 49,964.84 at 16:18:54.735 UTC (aggregate ID 4181049524); low 46,889.68 at 00:56:31.859 UTC (ID 4180191542). [High witness](https://api.binance.com/api/v3/aggTrades?symbol=BTCUSDT&fromId=4181049524&limit=1), [low witness](https://api.binance.com/api/v3/aggTrades?symbol=BTCUSDT&fromId=4180191542&limit=1). Week and month remain open. No forecast or investment recommendation.

## India derivatives — official final 24 December files

All 52 preselected contracts matched exact symbol, expiry, strike, side and instrument ID: 50 NSE stock options expiring 29 December and 2 BSE index options expiring 24 December. All reported positive traded quantity; all 52 preceding-close fields matched the prior session and all 52 last prices were inside the published daily high/low ranges. Fifty closing fields were within the traded range. The two BSE expiry closing fields were not.

| SENSEX strike 83,000, 24 Dec expiry | High | Low | Last executed price | Closing field | Settlement field |
| --- | ---: | ---: | ---: | ---: | ---: |
| CE | 192.35 | 0.10 | 0.10 | 82,179.20 | 82,141.19 |
| PE | 885.75 | 197.05 | 858.35 | 82,179.20 | 82,141.19 |

The BSE closing field equals the underlying index for both expired contracts. Do not treat this field as an option premium or an actual trade. The [BSE equity-derivatives master circular](https://www.bseindia.com/markets/MarketInfo/DownloadAttach.aspx?attachedId=c45f2255-6083-4225-a9f1-087bcd043c77&id=20250501-7#page=47) distinguishes settlement based on the underlying. The precise expiry-field interpretation has not been independently confirmed. This is a documented field distinction, not a claim of exchange misconduct.

Original evidence:
- [NSE final derivatives bhavcopy](https://nsearchives.nseindia.com/content/fo/BhavCopy_NSE_FO_0_0_0_20261224_F_0000.csv.zip) — 43,279 rows, SHA-256 `797dd6a38e266badaea4afffb023912dcb14a8e3a06ce678850d0e934a579751`.
- [BSE final derivatives bhavcopy](https://www.bseindia.com/download/BhavCopy/Derivative/BhavCopy_BSE_FO_0_0_0_20261224_F_0000.CSV) — 872 rows, SHA-256 `73117e5ba4c80895e53a8ed81ab150e0f19543bb54c2c077dc94f8ac6240f73e`.
- [Previous fixed-contract research](https://github.com/siyab786786-afk/SRBMPR-DATA-ROW-COUNTS-BLOCK-/tree/b7e0afc2e8214180e8e8b93f1e49bad7500b56e6/evidence/india-options/2026-12-24).

Next official checkpoints: 29 December NSE monthly expiry and 31 December BSE monthly expiry. Gold spot source gap remains. Original raw vendor datasets are not republished. Full private owner evidence archive preserves calculations and source records.

**Historical evidence is not a future guarantee.**
