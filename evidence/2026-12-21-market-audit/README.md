# SRBMPR | Independent Verification Sample
![SRBMPR Independent Verification wordmark](stamp.svg)

**Researcher:** Siyab Raheman Gulwadi Abbushet  
**Evidence date:** 21 December 2026  
**Status:** Reproducible sample; not a certification, forecast, trade signal, fill, or profit claim.

[Read the stamped public report (PDF)](SRBMPR_2026-12-21_Market_Data_Audit_Public.pdf) · [PDF checksum](SRBMPR_2026-12-21_Market_Data_Audit_Public.sha256.txt)

## What was measured

Binance Spot BTCUSDT and ETHUSDT, 00:00–07:45 UTC (04:00–11:45 Dubai), ending at the last fully closed 5-minute bar. The audit checks 93 candles per symbol (186 total), continuity, duplicates, OHLC, and each closing trade against the candle close.

| Check | BTCUSDT | ETHUSDT |
|---|---:|---:|
| Prior UTC daily close | 46,442.97 | 1,541.58 |
| UTC day open | 46,442.96 | 1,541.57 |
| Window high | 46,472.66 | 1,542.78 |
| Window low | 45,391.25 | 1,493.01 |
| Final close | 45,963.79 | 1,521.54 |
| Final aggregate trade ID | 4176337260 | 2155046166 |
| Final aggregate trade time (UTC) | 07:44:59.369 | 07:44:59.525 |
| Change vs. prior close | −1.03% | −1.30% |
| Rise from window low | +1.26% | +1.91% |

Both final candle prices matched the last aggregate trade returned in the final five seconds (145 BTC records and 38 ETH records). Price change is `100 × (final close / reference − 1)`. These samples do not establish tick-level completeness for the whole window.

## Reproduce

From this directory, run:

```sh
python3 verify.py
```

The default run uses Binance’s [documented public market-data endpoint](https://developers.binance.com/en/docs/products/spot/rest-api), `data-api.binance.vision`. No account, API key, extra Python packages, or Docker required. Reviewers who already have access to the standard Spot API may select it with `--endpoint spot`. The script never retries another host to get around an exchange access restriction. It returns exit code 0 for a match, 1 for a discrepancy or malformed data, and 2 if it cannot retrieve or parse the source. It never substitutes a different exchange or reports blocked requests as matches.

A reviewer who already has a lawful copy of the captured response can run `python3 verify.py --snapshot binance-data.json`. Offline replay checks the supplied data, not their origin. An online reviewer can retain a local copy with `python3 verify.py --save-snapshot binance-data.json`. Raw exchange data and the private employer PDF are not distributed in this repository.

Optional Docker runner:

```sh
docker build -t srbmpr-market-audit .
docker run --rm srbmpr-market-audit
```

Official endpoints: [Binance Spot API market data](https://developers.binance.com/en/docs/catalog/core-trading-spot-trading/api/rest-api/market).

## Reported separately: Gold

[Reuters](https://www.reuters.com/world/india/gold-rises-softer-dollar-ahead-key-us-inflation-data-2026-12-21/) reported spot XAU/USD at **$3,658.59 per ounce at 05:53 UTC**, a different time and source. This is not a Bybit perpetual price. No Gold exchange print, candle structure, or entry/stop/target is claimed. The checker does not verify the Gold quote.

## Verification boundaries

- If your network cannot resolve or access the exchange endpoint, record **Could not verify**. The optional offline snapshot can reproduce the calculations without network access, but it cannot establish independent exchange provenance.
- A distinct venue reports its own market, not an independent copy of a Binance trade. Do not mix instruments, venues, or calendars.
- Run `sha256sum -c SHA256SUMS.txt` to detect changes to these files. A checksum is not an exchange signature, an originality judgment, or a blockchain timestamp.
- No DOI, ORCID, or Bitcoin anchor is claimed in this release.
