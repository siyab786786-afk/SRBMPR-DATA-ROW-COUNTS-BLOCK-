from pathlib import Path
from decimal import Decimal as D
import hashlib,csv
p=Path(__file__).resolve().parent
with (p/'market-value-reconciliation.csv').open() as f: rows=list(csv.DictReader(f))
for r in rows:
 assert D(r['unadjusted_close_usd'])*D(r['reported_outstanding_shares_rounded'])==D(r['estimated_full_market_cap_usd'])
 assert (D(r['reported_daily_volume'])/D(r['reported_outstanding_shares_rounded'])*100).quantize(D('.0001'))==D(r['volume_over_outstanding_pct'])
print('5 market-value estimates and 5 turnover calculations reproduced')
with (p/'calendar-2022-calculations.csv').open() as f: rows=list(csv.DictReader(f))
for r in rows:
 assert int(r['fy2022_total_usd'])-int(r['first_half_fy2022_usd'])+int(r['first_half_fy2023_usd'])==int(r['recomputed_calendar2022_usd'])
print('3 calendar financial reconstructions reproduced')
for line in (p/'SHA256SUMS.txt').read_text().splitlines():
 h,n=line.split('  ',1);assert hashlib.sha256((p/n).read_bytes()).hexdigest()==h,n
print('All file hashes reproduced')
