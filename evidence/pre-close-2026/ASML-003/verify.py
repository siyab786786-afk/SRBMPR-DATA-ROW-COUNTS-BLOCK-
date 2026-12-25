from decimal import Decimal as D
from collections import defaultdict,Counter
import csv
from pathlib import Path
base=Path(__file__).resolve().parent
r=list(csv.DictReader((base/'frozen-baseline.csv').open()))
data=defaultdict(dict)
for x in r: data[x['basis'],x['period']][x['metric']]=D(x['EUR_millions'])
results=[]
def compare(b,p,label,computed,reported,n,terms):
 delta=computed-reported
 eps=D('0.05')*(n+1)
 result='EXACT' if delta==0 else 'ROUNDING-CONSISTENT' if abs(delta)<=eps else 'DIFFERENCE'
 results.append([b,p,label,terms,str(computed),str(reported),str(delta),str(eps),result])
for (b,p),d in data.items():
 def test(target,*terms):
  if target not in d or not all(x in d for x in terms): return
  compare(b,p,target,sum(d[x] for x in terms),d[target],len(terms),' + '.join(terms))
 test('sales','system','service')
 test('gross','sales','cost')
 test('operating','gross','rd','sga')
 if b=='US GAAP':
  test('pretax','operating','interest',*(['gain'] if 'gain' in d else []))
 else: test('pretax','operating','financeincome','financecost')
 test('aftertax','pretax','tax'); test('net','aftertax','equityprofit')
 test('assets','currentassets','noncurrentassets');test('liab','currentliab','noncurrentliab'); test('liabequity','liab','equity')
 test('assets','liabequity')
 test('flow','cfo','cfi','cff');test('cashchange','flow','fx');test('cashend','cashstart','cashchange')
for yr in (2025,2026):
 for n in (2,3):
  p=f'{3*n}M{yr}'; d=data['US GAAP',p]
  for k,v in d.items():
   if k in ('cashstart','cashend','assets','equity','liab','liabequity','currentassets','noncurrentassets','currentliab','noncurrentliab'):continue
   parts=[data['US GAAP',f'Q{q}{yr}'].get(k) for q in range(1,n+1)]
   if any(v is None for v in parts):continue
   compare('US GAAP',p,k+' quarter sum',sum(parts),v,n,' + '.join(f'Q{q}{yr}.{k}' for q in range(1,n+1)))
with (base/'calculations.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['basis','period','test','formula','calculated_EURm','reported_EURm','delta_EURm','rounding_bound_EURm','result']);w.writerows(results)
print(len(r),'rows',len(results),'tests',dict(Counter(a[-1] for a in results)))
for a in results:
 if a[-1]!='EXACT':print(a)
