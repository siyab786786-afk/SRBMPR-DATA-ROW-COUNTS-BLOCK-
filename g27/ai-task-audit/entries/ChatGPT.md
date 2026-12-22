# ChatGPT (OpenAI) | Source-backed BTC 15-minute run

**Run:** 2026-12-22 UTC. Model/version not recorded. **Status:** Official exchange endpoint queried and local in-session calculations checked; not a blind benchmark run.

- Binance Spot BTCUSDT, December 19–21 inclusive UTC: 288/288 15-minute candles, zero grid gaps or duplicate open times, 288/288 internal OHLC checks, three of three daily OHLC comparisons matched the venue. All four 15-minute OHLC records from December 19 16:00–17:00 UTC also matched the reconstruction from the venue's 60 one-minute bars. These are same-venue consistency checks, not independent venue agreement.
- Historical example, not an order: the 16:00 open was 47,248.02 USDT. With hypothetical boundaries of 47,218.02 and 47,278.02, the first one-minute candle's low of 47,199.16 crossed the lower boundary; its high of 47,263.93 did not reach the upper. No actual fill or realized loss was verified.
- In the venue's opening-session example on 2017-08-17, the 04:00 UTC bar opened and closed at 4,261.48, with 9 trades. The 04:15 bar traded to 4,261.32, below the opening bar's low. The exact crossing second was not checked.

### Four cases (December 19, UTC; prices in USDT)

| Case | Range starts | Breached edge | Breach candle opens | First close time / price | Second close time / price |
|---|---|---:|---|---|---|
| Upside hold | 19:00 | 47,113.02 | 21:00 | 21:15 / 47,205.60 | 21:30 / 47,198.13 |
| Upside failure | 03:45 | 47,157.73 | 05:45 | 06:00 / 47,047.99 | 06:15 / 46,994.50 |
| Downside hold | 14:00 | 47,227.88 | 16:00 | 16:15 / 47,192.47 | 16:30 / 47,204.39 |
| Downside failure | 14:15 | 47,158.00 | 16:15 | 16:30 / 47,204.39 | 16:45 / 47,226.25 |

December 20 traded between 45,738.00 and 47,442.16; neither December 19 extreme (45,712.16 and 47,478.00) was breached. The December 21 02:45 UTC bar went below the previous day's low and closed below it at 45,644.50. No liquidity cause or SRBMPR Zero was assigned.

[Repeat the task](../tasks/G27-AI-001-BTC-15M.md) · [Official source](https://github.com/binance/binance-spot-api-docs/blob/master/rest-api.md#klines)
