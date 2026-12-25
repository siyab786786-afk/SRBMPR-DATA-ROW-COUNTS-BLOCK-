from pathlib import Path
from collections import defaultdict,Counter
from decimal import Decimal as D,ROUND_HALF_UP
import csv
base=Path(__file__).resolve().parent
r=list(csv.DictReader((base/'frozen-baseline.csv').open())); data=defaultdict(dict)
for x in r:data[x['basis'],x['period']][x['metric']]=D(x['value'])
out=[]
def comp(b,p,t,lhs,rhs,n,formula,unit='GBP million'):
 delta=lhs-rhs;tol=D('0.5')*(n+1) if unit=='GBP million' else D('0.05')
 result='EXACT' if delta==0 else 'ROUNDING-CONSISTENT' if abs(delta)<=tol else 'DIFFERENCE'
 out.append([b,p,t,formula,lhs,rhs,delta,tol,unit,result])
for (b,p),d in data.items():
 def test(target,*terms):
  if target not in d or not all(k in d for k in terms):return
  comp(b,p,target,sum(d[k] for k in terms),d[target],len(terms),' + '.join(terms))
 if b=='IFRS':
  test('income','revenue','treasury','other');test('gross','income','cost');test('ebitda','gross','opex','disposal','remeasure','investments','associate');test('operating','ebitda','da');test('pretax','operating','financeincome','financecost','digital');test('profit','pretax','tax');test('profit','attributable','nci')
  test('assets','noncurrentassets','currentassets');test('liab','currentliab','noncurrentliab');test('equity','equityholders','ncinterest')
  if 'assets' in d:comp(b,p,'netassets',d['assets']-d['liab'],d['netassets'],2,'assets - liab');test('netassets','equity')
  test('cfo','cashgenerated','interestreceived','interestpaid','taxespaid');test('cashchange','cfo','cfi','cff');test('cashend','cashstart','cashchange','fx')
 if b=='APM':
  raw=data['IFRS',p]
  comp(b,p,'income bridge',d['exrecoveries']+d['recoveries'],raw['income'],2,'exrecoveries + recoveries')
  comp(b,p,'adjusted operating bridge',raw['operating']+d['nonunderbefore']+d['nonunderda'],d['adjoperating'],3,'reported operating + nonunderbefore + nonunderda')
  test('adjebitda','adjoperating','adjda')
  comp(b,p,'adjusted EBITDA bridge',raw['ebitda']+d['nonunderbefore'],d['adjebitda'],2,'reported EBITDA + nonunderlying items')
  v=(100*d['adjebitda']/d['exrecoveries']).quantize(D('.1'),rounding=ROUND_HALF_UP)
  comp(b,p,'adjusted margin at displayed precision',v,d['margin'],2,'100 * adjebitda / exrecoveries; one decimal','percent')
 if b=='TRADING':
  test('da','workflows','datafeeds','analytics');test('ftse','sub','asset');test('subbusinesses','da','ftse','risk');test('markets','equities','fixed','fx','otc','securities','noncash','treasury');test('exrecoveries','subbusinesses','markets','other');test('income','exrecoveries','recoveries');test('gross','income','cost')
 if b=='Q1_ORIGINAL':
  test('income','exrecoveries','recoveries');test('gross','income','cost')
  for k,v in d.items():comp('CROSS-SOURCE',p,k,v,data['TRADING',p][k],1,'Q1 original vs Q3 re-presented group total')
for p,qs in [('FY2025',['Q12025','Q22025','Q32025','Q42025']),('9M2026',['Q12026','Q22026','Q32026'])]:
 for k,v in data['TRADING',p].items():comp('TRADING',p,k+' period sum',sum(data['TRADING',q][k] for q in qs),v,len(qs),' + '.join(q+'.'+k for q in qs))
for y in (2025,2026):
 p=f'H1{y}'
 for k in ['income','cost','gross','exrecoveries','recoveries']:
  b='IFRS' if k in ['income','cost','gross'] else 'APM'
  comp('CROSS-SOURCE',p,k,sum(data['TRADING',f'Q{q}{y}'][k] for q in (1,2)),data[b,p][k],2,'Q1 + Q2 vs original H1')
for k in ['income','cost','gross','exrecoveries','recoveries']:
 b='IFRS' if k in ['income','cost','gross'] else 'APM'
 comp('CROSS-SOURCE','FY2025',k,data['TRADING','FY2025'][k],data[b,'FY2025'][k],1,'Q3 trading FY comparator vs annual FY2025')
with (base/'calculations.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['basis','period','test','formula','calculated','reported','signed_delta','rounding_bound','unit','result']);w.writerows(out)
print(len(r),'rows',len(out),'tests',dict(Counter(a[-1] for a in out)))
for a in out:
 if a[-1]!='EXACT':print(a)
