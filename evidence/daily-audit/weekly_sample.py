"""Publish derived results, not raw exchange files, for seven fixed demo windows."""
import csv
from datetime import date, datetime, timedelta, timezone
from hashlib import sha256
from pathlib import Path
from audit import run, source_links

START = date(2026, 12, 15)
ROOT = Path("evidence/daily-audit/weekly/2026-12-15_to_2026-12-21")
LABEL = {0: "Matched", 1: "Mismatch", 2: "Could not verify"}


def main():
    ROOT.mkdir(parents=True, exist_ok=False)
    rows = []
    for i in range(7):
        day = START + timedelta(days=i)
        beginning = day.isoformat() + "T00:00:00Z"
        ending = day.isoformat() + "T01:00:00Z"
        code, _ = run(day)
        ms = int(datetime.fromisoformat(beginning.replace("Z", "+00:00")).timestamp()) * 1000
        rows.append([day.isoformat(), "BTCUSDT", "Binance Spot", beginning, ending, LABEL[code], *source_links(ms)])
    csv_path = ROOT / "SRBMPR_BTCUSDT_Seven_Day_Audit.csv"
    with csv_path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["utc_date","symbol","venue","window_start_utc","window_end_exclusive_utc","result","five_minute_source","hourly_source","closing_trades_source"])
        writer.writerows(rows)
    md = [
        "# SRBMPR | Seven-Day BTCUSDT Evidence Sample",
        "",
        "Seven dated Binance Spot snapshots: 15–21 December 2026, 00:00–01:00 UTC per day.",
        "This is seven sampled hours, not seven days of continuous market coverage.",
        "",
        "| UTC date | Result |", "| --- | --- |",
    ]
    md.extend(f"| {row[0]} | {row[5]} |" for row in rows)
    md.extend([
        "",
        "Open the CSV without an exchange account. Once downloaded, inspect the derived results and check the file checksum offline.",
        "Repeating the exchange comparison requires access to the linked source. No raw exchange data is included.",
        "",
        "For each window the verifier expects twelve consecutive five-minute candles, compares their OHLC rollup with the venue’s hourly candle, and checks the close against the last returned trade in the final five seconds. A missing source or a saturated trade response is not a pass.",
        "",
        "Matched means the implemented checks agreed within the same venue. It does not mean independent verification, a complete trade reconstruction, or proof of trading results.",
        "",
        "Offline file integrity: from this directory run `sha256sum -c SHA256SUMS.txt`. The checksum is not a digital signature or a timestamp.",
        "",
        "The authored sample is free for noncommercial education and independent verification. Commercial reuse requires SRBMPR permission. No rights in third-party source data are granted.",
        "",
    ])
    readme = ROOT / "README.md"
    readme.write_bytes(("\n".join(md)).encode("utf-8"))
    (ROOT / "SHA256SUMS.txt").write_bytes("".join(f"{sha256(p.read_bytes()).hexdigest()}  {p.name}\n" for p in (csv_path, readme)).encode("ascii"))


if __name__ == "__main__":
    main()
