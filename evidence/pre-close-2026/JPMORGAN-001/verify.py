#!/usr/bin/env python3
"""Recompute selected identities from frozen public SEC filing tables.
Requires Python 3 + lxml. Run with original HTML files named as in source-register.csv.
This is public-report arithmetic, not audit of ledgers."""
import csv, hashlib,re,sys
from pathlib import Path
from decimal import Decimal as D,ROUND_HALF_UP
from lxml import html
P=Path(__file__).resolve().parent
S=[
 ('FY2023.htm','FY2023',336,340,['FY2023','FY2022','FY2021']),
 ('FY2024.htm','FY2024',336,340,['FY2024','FY2023-comparative','FY2022-comparative']),
 ('FY2025.htm','FY2025',328,332,['FY2025','FY2024-comparative','FY2023-comparative']),
 ('Q1-2026.htm','Q1-2026',125,127,['Q1-2026','Q1-2025']),
 ('Q2-2026.htm','Q2-2026',126,128,['Q2-2026','Q2-2025','6M-2026','6M-2025']),
 ('Q3-2026.htm','Q3-2026',126,128,['Q3-2026','Q3-2025','9M-2026','9M-2025'])
]
IS={'Noninterest revenue':'noninterest_revenue','Interest income':'interest_income','Interest expense':'interest_expense','Net interest income':'net_interest_income','Total net revenue':'net_revenue','Provision for credit losses':'credit_provision','Total noninterest expense':'noninterest_expense','Income before income tax expense':'pretax_income','Income tax expense':'tax_expense','Net income':'net_income'}
BS={'Total assets(a)':'assets','Total liabilities(a)':'liabilities','Total stockholders’ equity':'equity','Allowance for loan losses':'allowance_for_loan_losses','Loans, net of allowance for loan losses':'net_loans','Loans (included':'gross_loans','Available-for-sale securities (':'available_for_sale','Held-to-maturity securities':'held_to_maturity','Investment securities, net of allowance for credit losses':'investment_securities','Deposits (included':'deposits'}
def val(x):
 if re.fullmatch(r'\(?[\d,]+\)?',x):
  return -int(x.strip('()').replace(',','')) if x[0]=='(' else int(x.replace(',',''))
 if x in ('—','–'):return 0
 return None
def read_table(t,labels):
 out={}
 for r in t.xpath('./tbody/tr|./tr'):
  cells=[' '.join(c.text_content().split()) for c in r.xpath('./td|./th')]
  if not cells:continue
  k=next((v for p,v in labels.items() if cells[0]==p or p.endswith(('(included','(')) and cells[0].startswith(p)),None)
  if k is None:continue
  nums=[x for x in (val(c) for c in cells[1:]) if x is not None]
  assert k not in out and nums,(k,cells)
  out[k]=nums
 assert len(out)==len(labels),(set(labels.values())-set(out),out)
 return out
baseline=[]; tests=[]; income={}; balance={}
def test(scope,formula,calculated,reported,unit='USD million'):
 tests.append([scope,formula,str(calculated),str(reported),str(calculated-reported),unit,'PASS' if calculated==reported else 'MISMATCH'])
for fn,period,ti,tb,cols in S:
 tables=html.parse(str(P/fn)).xpath('//table')
 ii=read_table(tables[ti],IS);bb=read_table(tables[tb],BS)
 for j,per in enumerate(cols):
  # retain exactly all observed columns with table location and column index
  v={k:vv[j] for k,vv in ii.items()}
  for k,x in v.items():baseline.append([fn,ti,j+1,per,k,x,'USD million'])
  if per.endswith('-comparative') or per in ('FY2021','FY2022'):continue
  income[per]=v
  test(per,'Interest income - interest expense = NII',v['interest_income']-v['interest_expense'],v['net_interest_income'])
  test(per,'NII + noninterest revenue = total net revenue',v['net_interest_income']+v['noninterest_revenue'],v['net_revenue'])
  test(per,'Revenue - credit provision - noninterest expense = pretax income',v['net_revenue']-v['credit_provision']-v['noninterest_expense'],v['pretax_income'])
  test(per,'Pretax income - tax expense = net income',v['pretax_income']-v['tax_expense'],v['net_income'])
 v={k:vv[0] for k,vv in bb.items()}
 balance[period]=v
 for k,x in v.items():baseline.append([fn,tb,1,period,k,x,'USD million'])
 test(period,'Total liabilities + equity = assets',v['liabilities']+v['equity'],v['assets'])
 test(period,'Gross loans + signed allowance = net loans',v['gross_loans']+v['allowance_for_loan_losses'],v['net_loans'])
 test(period,'Available-for-sale + held-to-maturity = net investment securities',v['available_for_sale']+v['held_to_maturity'],v['investment_securities'])
for year in ['2026','2025']:
 for k in IS.values():
  test('6M-'+year,'Q1 + Q2 = 6M: '+k,income['Q1-'+year][k]+income['Q2-'+year][k],income['6M-'+year][k])
  test('9M-'+year,'Q1 + Q2 + Q3 = 9M: '+k,sum(income[f'Q{i}-{year}'][k] for i in [1,2,3]),income['9M-'+year][k])
# Management guidance as reported at rounded $0.1B, NOT GAAP arithmetic.
for k,a,b,c in [('NII ex Markets','71.7','25.5','97.2'),('Managed NII','78.2','28.0','106.2'),('Adjusted expense','81.1','27.5','108.6')]:
 test('Q3 presentation slide 8 (PDF p9)',k+' 9M + Q4 guidance = FY implied',D(a)+D(b),D(c),'USD billion (rounded, company outlook)')
test('Sep30 headline','Assets rounded in trillions', (D(balance['Q3-2026']['assets'])/D(1000000)).quantize(D('0.1'),rounding=ROUND_HALF_UP),D('5.1'),'USD trillion')
test('Sep30 headline','Equity rounded in billions',(D(balance['Q3-2026']['equity'])/1000).quantize(D('1'),rounding=ROUND_HALF_UP),D('372'),'USD billion')
for name,head,rows in [('frozen-baseline.csv',['source_file','zero_based_table_index','numeric_column','period','metric','value','units'],baseline),('calculations.csv',['scope','formula','calculated','reported','delta','units','result'],tests)]:
 with open(P/name,'w',newline='') as f:w=csv.writer(f);w.writerow(head);w.writerows(rows)
print('TESTS',len(tests),'PASS',sum(x[-1]=='PASS' for x in tests),'BASELINE ROWS',len(baseline))
print('9M26',income['9M-2026'])
print('FY25',income['FY2025'])
print('Q3 balance',balance['Q3-2026'])
