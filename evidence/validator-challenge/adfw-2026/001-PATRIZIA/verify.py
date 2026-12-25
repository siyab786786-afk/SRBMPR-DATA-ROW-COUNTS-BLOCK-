import csv
from decimal import Decimal
from pathlib import Path
p=Path(__file__).parent
counts={}
for r in csv.DictReader(open(p/'calculations.csv',encoding='utf-8')):
 v=sum(Decimal(x.strip()) for x in r['signed_inputs'].split(' + '))
 assert v == Decimal(r['independent_result'])
 diff=v-Decimal(r['reported_result'])
 assert diff==Decimal(r['difference'])
 assert (diff==0 and r['status']=='EXACT') or (abs(diff)<=1 and r['unit']=='EUR k' and r['status']=='ROUNDING_CONSISTENT')
 counts[r['status']]=counts.get(r['status'],0)+1
print(counts)
