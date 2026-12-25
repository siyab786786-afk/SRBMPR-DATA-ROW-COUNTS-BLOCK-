#!/usr/bin/env python3
"""Recalculate selected public SEC statement identities. Python 3 + lxml.
Original SEC HTML files are downloadable at original-source-register.csv; place next to script
or in ./original/ (as private archive). No underlying-ledger audit."""
import csv,re
from pathlib import Path
from lxml import html
from decimal import Decimal as D,ROUND_HALF_UP
P=Path(__file__).resolve().parent
S=[('FY2023.htm','FY2023',22,23,26,['FY2023','FY2022','FY2021']),
 ('FY2024.htm','FY2024',22,23,26,['FY2024','FY2023-comparative','FY2022-comparative']),
 ('FY2025.htm','FY2025',21,22,25,['FY2025','FY2024-comparative','FY2023-comparative']),
 ('Q1-2026.htm','Q1-2026',9,10,14,['Q1-2026','Q1-2025']),
 ('Q2-2026.htm','Q2-2026',9,10,16,['Q2-2026','Q2-2025','6M-2026','6M-2025']),
 ('Q3-2026.htm','Q3-2026',9,10,16,['Q3-2026','Q3-2025','9M-2026','9M-2025'])]
IS={
 'Automotive sales':'auto_sales','Automotive regulatory credits':'regulatory_credits','Automotive leasing':'auto_leasing','Total automotive revenues':'auto_revenue','Energy generation and storage':'energy_revenue','Services and other':'services_revenue','Total revenues':'revenue',
 'Total automotive cost of revenues':'auto_cost','Total cost of revenues':'cost_revenue','Gross profit':'gross_profit','Research and development':'rd','Selling, general and administrative':'sga','Restructuring and other':'restructuring','Total operating expenses':'opex','Income from operations':'operating_income','Interest income':'interest_income','Interest expense':'signed_interest_expense','Income before income taxes':'pretax','Net income':'net_income','Net income attributable to common stockholders':'net_common'}
BS={'Cash and cash equivalents':'cash','Short-term investments':'shortterm_investments','Accounts receivable, net':'receivables','Inventory':'inventory','Prepaid expenses and other current assets':'prepaid','Total current assets':'current_assets','Total assets':'assets','Accounts payable':'payable','Accrued liabilities and other':'accruals','Deferred revenue':'current_deferred_revenue','Current portion of debt and finance leases':'current_debt','Total current liabilities':'current_liabilities','Total liabilities':'liabilities','Redeemable noncontrolling interests in subsidiaries':'redeemable_nci','Total stockholders’ equity':'equity','Noncontrolling interests in subsidiaries':'nci','Total liabilities and equity':'liabilities_and_equity'}
CF={'Net cash provided by operating activities':'cfo','Purchases of property and equipment excluding finance leases, net of sales':'signed_capex','Purchases of solar energy systems, net of sales':'signed_solar_capex','Net cash used in investing activities':'cfi','Net cash provided by (used in) financing activities':'cff','Net cash provided by financing activities':'cff','Effect of exchange rate changes on cash and cash equivalents and restricted cash':'fx','Cash and cash equivalents and restricted cash, beginning of period':'opening_cash_restricted','Cash and cash equivalents and restricted cash, end of period':'ending_cash_restricted'}
def val(x):
 if re.fullmatch(r'\(?[\d,]+\)?',x):
  return -int(x.strip('()').replace(',','')) if x[0]=='(' else int(x.replace(',',''))
 if x in ('—','–'):return 0
 return None
def cols(t,kind):
 out={}; sect=''
 for r in t.xpath('./tbody/tr|./tr'):
  c=[' '.join(v.text_content().split()) for v in r.xpath('./td|./th')]
  if not c:continue
  label=c[0]
  if label=='Revenues':sect='revenue'
  elif label=='Cost of revenues':sect='cost'
  if kind=='IS':
   k=IS.get(label)
   if sect=='cost' and k in ('auto_sales','auto_leasing','energy_revenue','services_revenue'):k={'auto_sales':'auto_sales_cost','auto_leasing':'auto_leasing_cost','energy_revenue':'energy_cost','services_revenue':'services_cost'}[k]
   if label.startswith('Other ') and label.endswith(', net'):k='other_income'
   if 'income tax' in label.lower() and ('provision' in label.lower() or 'benefit' in label.lower()) and 'before' not in label.lower():k='tax'
   if label.startswith('Net ') and 'attributable to noncontrolling interests and redeemable' in label:k='net_nci'
  elif kind=='BS':k=BS.get(label)
  else:
   k=CF.get(label)
   if label.startswith(('Net increase','Net decrease','Net (decrease)')) and 'cash' in label:k='net_cash_change'
  if k is None:continue
  nums=[v for v in (val(x) for x in c[1:]) if v is not None]
  assert nums and k not in out,(kind,k,c)
  out[k]=nums
 return out
def src(f):
 a=P/f
 return a if a.exists() else P/'original'/f
baseline=[];tests=[];income={};balances={};cash={}
def add(scope,formula,a,b,unit='USD million'):
 tests.append([scope,formula,str(a),str(b),str(a-b),unit,'PASS' if a==b else 'MISMATCH'])
for f,per,bi,ii,ci,periods in S:
 t=html.parse(str(src(f))).xpath('//table')
 inc=cols(t[ii],'IS');bal=cols(t[bi],'BS');cf=cols(t[ci],'CF')
 for j,p in enumerate(periods):
  v={k:x[j] for k,x in inc.items()}
  for k,x in v.items():baseline.append([f,ii,j+1,p,k,x,'USD million'])
  if p.endswith('-comparative') or p in ('FY2022','FY2021'):continue
  income[p]=v
  for q,calc,rep in [
    ('Auto revenue components',v['auto_sales']+v['regulatory_credits']+v['auto_leasing'],v['auto_revenue']),
    ('Automotive + energy + services revenue',v['auto_revenue']+v['energy_revenue']+v['services_revenue'],v['revenue']),
    ('Automotive sales + leasing cost',v['auto_sales_cost']+v['auto_leasing_cost'],v['auto_cost']),
    ('Automotive + energy + services cost',v['auto_cost']+v['energy_cost']+v['services_cost'],v['cost_revenue']),
    ('Revenue - cost of revenue',v['revenue']-v['cost_revenue'],v['gross_profit']),
    ('R&D + SG&A + restructuring',v['rd']+v['sga']+v['restructuring'],v['opex']),
    ('Gross profit - operating expenses',v['gross_profit']-v['opex'],v['operating_income']),
    ('Operating income + interest income + signed interest expense + other income',v['operating_income']+v['interest_income']+v['signed_interest_expense']+v['other_income'],v['pretax']),
    ('Pretax income - signed tax provision',v['pretax']-v['tax'],v['net_income']),
    ('Net income - income attributable to NCI',v['net_income']-v['net_nci'],v['net_common'])
  ]:add(p,q,calc,rep)
 v={k:x[0] for k,x in bal.items()};balances[per]=v
 for k,x in v.items():baseline.append([f,bi,1,per,k,x,'USD million'])
 add(per,'Cash + short-term investments + receivables + inventory + prepaid = current assets',sum(v[k] for k in ('cash','shortterm_investments','receivables','inventory','prepaid')),v['current_assets'])
 add(per,'Current liabilities components',sum(v[k] for k in ('payable','accruals','current_deferred_revenue','current_debt')),v['current_liabilities'])
 add(per,'Liabilities + redeemable NCI + parent equity + NCI = total assets',sum(v[k] for k in ('liabilities','redeemable_nci','equity','nci')),v['assets'])
 add(per,'Assets = reported total liabilities and equity',v['assets'],v['liabilities_and_equity'])
 cp=periods if f.startswith('FY') or f.startswith('Q1') else periods[2:]
 for j,p in enumerate(cp):
  v={k:x[j] for k,x in cf.items()}
  for k,x in v.items():baseline.append([f,ci,j+1,p,k,x,'USD million'])
  if p.endswith('-comparative') or p in ('FY2021','FY2022'):continue
  cash[p]=v
  add(p,'CFO + CFI + CFF + FX = net cash change',sum(v[k] for k in ('cfo','cfi','cff','fx')),v['net_cash_change'])
  add(p,'Opening restricted cash inclusive + change = closing',v['opening_cash_restricted']+v['net_cash_change'],v['ending_cash_restricted'])
# complete exact cumulative additive income fields; no EPS sums.
for year in ['2026','2025']:
 for k in income['Q1-'+year]:
  add('6M-'+year,'Q1+Q2 = 6M '+k,sum(income['Q'+str(i)+'-'+year][k] for i in [1,2]),income['6M-'+year][k])
  add('9M-'+year,'Q1+Q2+Q3 = 9M '+k,sum(income['Q'+str(i)+'-'+year][k] for i in [1,2,3]),income['9M-'+year][k])
# explicitly extract FY25 presentation's prior-year gross capex row and old separate solar capex; reconcile.
t=html.parse(str(src('FY2025.htm'))).xpath('//table')
fyc=cols(t[25],'CF')
for year,j in [('FY2024',1),('FY2023',2)]:
 add(year,'Old PPE capex + old separate solar capex = FY2025 comparative PPE capex',cash[year]['signed_capex']+cash[year]['signed_solar_capex'],fyc['signed_capex'][j])
 add(year,'Original investing cashflow = FY2025 comparative investing cashflow',cash[year]['cfi'],fyc['cfi'][j])
# Official Q3 deck, financial summary PDF p7 (manually reviewed exact disclosed inputs).
deck={'Q1-2026':(3937,-2493,1444,44743),'Q2-2026':(4697,-5789,-1092,43524),'Q3-2026':(6263,-4732,1531,45447)}
for p,(cfo,capex,fcf,liq) in deck.items():
 for k,v in [('cfo_deck',cfo),('signed_capex_deck',capex),('fcf_deck',fcf),('cash_plus_shortterm_deck',liq)]:baseline.append(['Q3-2026-deck.pdf','p7',p,p,k,v,'USD million'])
 add(p,'Deck CFO plus signed capex = issuer non-GAAP free cash flow',cfo+capex,fcf)
 add(p,'BS cash plus short-term investments = deck liquidity sum',balances[p]['cash']+balances[p]['shortterm_investments'],liq)
add('9M-2026','3 deck quarter cashflow values sum to 10-Q YTD CFO',sum(x[0] for x in deck.values()),cash['9M-2026']['cfo'])
add('9M-2026','3 deck quarter signed capex values sum to 10-Q YTD capex',sum(x[1] for x in deck.values()),cash['9M-2026']['signed_capex'])
add('9M-2026','3 deck FCF amounts sum to 10-Q YTD CFO + capex',sum(x[2] for x in deck.values()),cash['9M-2026']['cfo']+cash['9M-2026']['signed_capex'])
# Q3 deck operational summary PDF p8. All exact issuer-reported integer units.
ops={'Q1-2026':(394611,13775,408386,341893,16130,358023,'8.8'),'Q2-2026':(442936,8822,451758,467762,12364,480126,'13.5'),'Q3-2026':(457387,7004,464391,478237,8295,486532,'13.7')}
for per,v in ops.items():
 for k,x in zip(('model_3y_production','other_production','production','model_3y_deliveries','other_deliveries','deliveries','storage_deployed'),v):
  baseline.append(['Q3-2026-deck.pdf','p8',per,per,k,x,'GWh' if k=='storage_deployed' else 'vehicle count'])
 add(per,'Model 3/Y + other production',v[0]+v[1],v[2],'vehicles')
 add(per,'Model 3/Y + other deliveries',v[3]+v[4],v[5],'vehicles')
add('9M-2026','Summed production rounded to Q3 10-Q MD&A approximate million', (D(sum(v[2] for v in ops.values()))/1000000).quantize(D('0.01'),rounding=ROUND_HALF_UP),D('1.32'),'million vehicles')
add('9M-2026','Summed deliveries rounded to Q3 10-Q MD&A approximate million', (D(sum(v[5] for v in ops.values()))/1000000).quantize(D('0.01'),rounding=ROUND_HALF_UP),D('1.32'),'million vehicles')
for name,head,rr in [('frozen-baseline.csv',['source_file','zero_based_table_index_or_page','numeric_column','period','metric','value','units'],baseline),('calculations.csv',['scope','formula','calculated','reported','delta','units','result'],tests)]:
 with open(P/name,'w',newline='') as f:w=csv.writer(f);w.writerow(head);w.writerows(rr)
print('checks',len(tests),'PASS',sum(x[-1]=='PASS' for x in tests),'baseline',len(baseline))
print('mismatches',*[x for x in tests if x[-1]!='PASS'],sep='\n')
print('9M',income['9M-2026']);print('9M cash',cash['9M-2026']);print('Q3 BS',balances['Q3-2026'])
