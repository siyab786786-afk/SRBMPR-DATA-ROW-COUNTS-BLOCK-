# Nine Binance Spot historical witnesses — December 24, 2026 UTC

Separate stacked research review on frozen replay checkpoint 711e288d550102eff857af848b9b8c5368c17946 (PR #8). The existing ReplayEngine and VerifiedHistoricalReplay are byte-for-byte unchanged. No app replacement, no Mission Database writes, no network requests, no broker execution. This is a verified historical source/replay witness, not an SRBMPR entry-generator or trading result.

## Evidence

- Nine official Binance Spot asset-days: BTCUSDT, ETHUSDT, SOLUSDT, XRPUSDT, BNBUSDT, ADAUSDT, DOGEUSDT, AVAXUSDT, LINKUSDT.
- 27 official source ZIPs + 27 original exchange checksum records, nine outer source packages. All archive hashes matched; exact source URLs and pins are in the portable manifest.
- Original capture manifest SHA-256: e6b2f1678635b7b9f9ed75aa874e9fc5a37244d7e289c97191f7b259b88d8157. Portable manifest changes only file locations to relative paths; independently pinned SHA-256: b3d02e83e14e8c6f51f517795ea0da68b708eb171fb563663ca1724d88faa35b.
- 2,799,386 aggregate trades; all aggregate IDs consecutive within each source day, timestamps nondecreasing.
- All 12,942 active minute OHLCV + underlying trade counts matched exactly; 18 provider zero-trade minutes. There are 12,960 original 1m source rows total.
- All 375,003 active-second OHLCV + underlying trade counts matched exactly; 402,597 zero-trade seconds; 777,600 original second rows total. No independently reconstructed active-price discrepancies.
- Seven minute replays passed with 10,080 exact closed minute candles and 10,073 sequential Next Candle transitions. ADA (15 no-trade minutes) and LINK (3) deliberately BLOCKED_NO_TRADE_MINUTES for uninterrupted replay; all their actual active source records matched. A zero-trade source interval is never a trade fill or a newly synthesized candle.
- No real strategy entries or orders; no asserted P&L. The exact original entry generator is still a separate dependency.

## Reproduce

Use owner-provided original source archives under a local directory matching the manifest's relative paths. Run from the repo root with Python 3.11+ / Node 24:
```sh
python scripts/verify_nine_binance_replay.py /path/to/archives evidence/2026-12-24/nine-replay/manifest-portable.json b3d02e83e14e8c6f51f517795ea0da68b708eb171fb563663ca1724d88faa35b | node tests/verifiedNineHistoricalReplay.mjs
```
Full result receipt in evidence/2026-12-24/nine-replay/result.json. No untrusted quote/MT5 output accepted as Binance executed trade volume. No full web build, Studio deployment, or live feed verified.
