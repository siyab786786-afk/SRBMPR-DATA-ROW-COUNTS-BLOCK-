"""Produce an English, source-linked one-hour BTCUSDT audit (Python 3.10+)."""
import argparse
from datetime import date, datetime, time, timedelta, timezone
from decimal import Decimal, InvalidOperation
from hashlib import sha256
from http.client import HTTPException
import json
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen

BASE = "https://data-api.binance.vision/api/v3/"
SYMBOL = "BTCUSDT"
STEP = 300_000
HOUR = 12 * STEP
WINDOW = 5_000


class Discrepancy(Exception):
    pass


class Insufficient(Exception):
    pass


def require(condition, message):
    if not condition:
        raise Discrepancy(message)


def source_links(start):
    end = start + HOUR
    common = dict(symbol=SYMBOL, startTime=start, endTime=end - 1)
    return [
        BASE + "klines?" + urlencode(dict(**common, interval="5m", limit=12)),
        BASE + "klines?" + urlencode(dict(**common, interval="1h", limit=1)),
        BASE + "aggTrades?" + urlencode(dict(
            symbol=SYMBOL, startTime=end - WINDOW, endTime=end - 1, limit=1000)),
    ]


def get(url):
    with urlopen(url, timeout=20) as response:
        return json.load(response)


def ohlc(row):
    values = tuple(Decimal(row[i]) for i in (1, 2, 3, 4))
    if not all(x.is_finite() and x > 0 for x in values):
        raise Insufficient("A price field is not a positive, finite number.")
    op, hi, lo, close = values
    require(lo <= min(op, close) <= max(op, close) <= hi, "Inconsistent OHLC bounds.")
    return values


def check(bars, hourly, trades, start):
    end = start + HOUR
    if not (isinstance(bars, list) and isinstance(hourly, list) and isinstance(trades, list)):
        raise Insufficient("The exchange response was not a list.")
    if not bars or not hourly:
        raise Insufficient("The exchange returned no candles for one or both intervals.")
    require([b[0] for b in bars] == list(range(start, end, STEP)),
            "The five-minute candles have a gap, duplicate, or unexpected timestamp.")
    require(all(b[6] == b[0] + STEP - 1 for b in bars), "Invalid five-minute close timestamps.")
    require(len(hourly) == 1 and hourly[0][0] == start and hourly[0][6] == end - 1,
            "The hourly candle does not cover the expected UTC window.")
    prices = [ohlc(row) for row in bars]
    rebuilt = prices[0][0], max(p[1] for p in prices), min(p[2] for p in prices), prices[-1][3]
    reported = ohlc(hourly[0])
    require(rebuilt == reported, f"5m rollup {rebuilt} differs from the 1h candle {reported}.")
    if not trades or len(trades) >= 1000:
        raise Insufficient("No closing witness, or the trade response hit its 1,000-row cap.")
    require(all(end - WINDOW <= t["T"] < end for t in trades), "Trade outside the requested window.")
    require(all(a["a"] < b["a"] and a["T"] <= b["T"] for a, b in zip(trades, trades[1:])),
            "The captured trades have duplicate IDs or are out of order.")
    last = trades[-1]
    price = Decimal(last["p"])
    if not price.is_finite() or price <= 0:
        raise Insufficient("The closing witness has an invalid price.")
    require(price == rebuilt[-1], f"Last returned trade {price} differs from the candle close {rebuilt[-1]}.")
    timestamp = datetime.fromtimestamp(last["T"] / 1000, timezone.utc).isoformat(timespec="milliseconds")
    return (f"12 consecutive five-minute bars; the OHLC rollup agrees with the venue's hourly candle. "
            f"The closing price {price} USDT matches the last aggregate trade returned "
            f"(ID {last['a']}, {timestamp}; {len(trades)} trades returned in the last five seconds).")


def run(day, get_data=get):
    start = int(datetime.combine(day, time(), timezone.utc).timestamp()) * 1000
    links = source_links(start)
    try:
        result = check(*(get_data(url) for url in links), start)
        status, code = "Matched", 0
    except Discrepancy as exc:
        status, code, result = "Mismatch", 1, str(exc)
    except (OSError, HTTPException, ValueError, KeyError, IndexError, TypeError, InvalidOperation, Insufficient) as exc:
        status, code = "Could not verify", 2
        result = (str(exc) if isinstance(exc, Insufficient)
                  else "The public exchange endpoint was inaccessible or returned unreadable data.")
    content = (
        f"# SRBMPR | Daily Market Data Audit\n\n"
        f"**Asset:** Binance Spot {SYMBOL}  \n"
        f"**Window:** {day.isoformat()}, 00:00–01:00 UTC (end exclusive)  \n"
        f"**Result:** {status}\n\n"
        f"{result}\n\n"
        "## Sources\n\n"
        + "\n".join(f"- [{name}]({url})" for name, url in zip(
            ("Five-minute candles", "Hourly candle", "Closing aggregate trades"), links))
        + "\n\n## Scope\n\n"
        "This is a consistency check against one venue, not an independent confirmation, "
        "a full reconstruction from trades, a trading signal, or a performance claim. "
        "The detached SHA-256 checksum checks the report's bytes only. "
        "This report is not digitally signed or Bitcoin-timestamped. "
        "Raw exchange responses are not redistributed with the report.\n"
    )
    return code, content


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--date", type=date.fromisoformat, help="UTC date YYYY-MM-DD. Default: latest closed window.")
    parser.add_argument("--output", type=Path, default=Path("evidence/daily-audit/results"))
    args = parser.parse_args()
    now = datetime.now(timezone.utc)
    ready_day = now.date() if now.hour >= 1 else now.date() - timedelta(days=1)
    day = args.date or ready_day
    if day > ready_day:
        parser.error("Only completed 00:00–01:00 UTC windows can be audited.")
    code, content = run(day)
    args.output.mkdir(parents=True, exist_ok=True)
    stem = f"{day.isoformat()}-{SYMBOL}"
    report = args.output / f"{stem}.md"
    checksum = args.output / f"{stem}.sha256"
    payload = content.encode("utf-8")
    report.write_bytes(payload)
    checksum.write_bytes(f"{sha256(payload).hexdigest()}  {report.name}\n".encode("ascii"))
    print(content)
    return code


if __name__ == "__main__":
    raise SystemExit(main())
