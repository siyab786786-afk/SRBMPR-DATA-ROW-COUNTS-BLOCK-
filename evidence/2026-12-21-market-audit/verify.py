"""SRBMPR: verify the 2026-12-21 BTC/ETH market data sample."""
import argparse
import json
import sys
from decimal import Decimal as D
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen
from urllib.error import URLError
from http.client import HTTPException

START, END = 1797811200000, 1797839100000
BASES = {"public": "https://data-api.binance.vision/api/v3/", "spot": "https://api.binance.com/api/v3/"}
EXPECTED = {
    "BTCUSDT": ("46442.97", "46442.96", "46472.66", "45391.25", "45963.79", "-1.03", "1.26",
                0, 250, 145, 4176337260, 1797839099369),
    "ETHUSDT": ("1541.58", "1541.57", "1542.78", "1493.01", "1521.54", "-1.30", "1.91",
                5, 175, 38, 2155046166, 1797839099525),
}

def get(base, route, **params):
    with urlopen(base + route + "?" + urlencode(params), timeout=20) as resp:
        payload = json.load(resp)
    if not isinstance(payload, list):
        raise ValueError("Unexpected exchange response")
    return payload

def online(base):
    return {
        s: dict(
            klines=get(base, "klines", symbol=s, interval="5m", startTime=START, endTime=END - 1, limit=100),
            prior_daily=get(base, "klines", symbol=s, interval="1d", startTime=START - 86400000, endTime=START - 1, limit=1),
            trades=get(base, "aggTrades", symbol=s, startTime=END - 5000, endTime=END - 1, limit=1000),
        )
        for s in EXPECTED
    }

def check(condition, reason):
    if not condition:
        raise ValueError(reason)

def validate(data, s):
    bars = data["klines"]
    check(len(bars) == 93 and [b[0] for b in bars] == list(range(START, END, 300000)),
          "incorrect candle count, gap, duplicate, or timestamp")
    check(all(b[6] == b[0] + 299999 for b in bars), "incorrect close timestamps")
    check(all(D(b[3]) <= min(D(b[1]), D(b[4])) <= max(D(b[1]), D(b[4])) <= D(b[2]) for b in bars),
          "inconsistent OHLC")
    daily = data["prior_daily"]
    check(len(daily) == 1 and daily[0][0] == START - 86400000 and daily[0][6] == START - 1,
          "incorrect prior daily candle")
    prev, opening, close = D(daily[0][4]), D(bars[0][1]), D(bars[-1][4])
    hi = max(bars, key=lambda b: D(b[2]))
    lo = min(bars, key=lambda b: D(b[3]))
    high, low = D(hi[2]), D(lo[3])
    pct = [((close / v - 1) * 100).quantize(D(".01")) for v in [prev, low]]
    ops = data["trades"]
    check(bool(ops) and all(END - 5000 <= t["T"] < END for t in ops), "trade outside requested window")
    check(all(a["a"] < b["a"] and a["T"] <= b["T"] for a, b in zip(ops, ops[1:])), "trade ordering")
    last = ops[-1]
    check(D(last["p"]) == close, "last trade price differs from candle close")
    row = (prev, opening, high, low, close, *pct, (hi[0]-START)//60000, (lo[0]-START)//60000,
           len(ops), last["a"], last["T"])
    expected = (*map(D, EXPECTED[s][:7]), *EXPECTED[s][7:])
    check(row == expected, f"summary or witness changed: expected {expected}, got {row}")
    print(f"{s}: MATCHED | 93 bars | close {close} | last aggregate trade {last['a']}")

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--snapshot", type=Path, help="Use a reviewer-supplied JSON capture instead of the exchange API.")
    ap.add_argument("--endpoint", choices=BASES, default="public",
                    help="Official Binance market-data base; public is recommended. No retries around access restrictions.")
    ap.add_argument("--save-snapshot", type=Path, help="Save an optional local copy of the source responses.")
    args = ap.parse_args()
    try:
        data = json.loads(args.snapshot.read_text()) if args.snapshot else online(BASES[args.endpoint])
    except (URLError, OSError, HTTPException, ValueError) as e:
        source = str(args.snapshot) if args.snapshot else BASES[args.endpoint]
        print(f"CANNOT VERIFY [{source}]: {e}", file=sys.stderr)
        return 2
    print("Mode:", "offline snapshot (source authenticity not checked)" if args.snapshot else "direct exchange API (" + BASES[args.endpoint] + ")")
    failed = False
    for s in EXPECTED:
        try:
            validate(data[s], s)
        except (ValueError, ArithmeticError, TypeError, KeyError, IndexError) as e:
            print(f"{s}: MISMATCH or malformed input: {e}", file=sys.stderr)
            failed = True
    if failed:
        return 1
    if args.save_snapshot:
        args.save_snapshot.write_text(json.dumps(data, indent=2) + "\n")
    print("Gold: reported spot quote, not verified by this script. See README.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
