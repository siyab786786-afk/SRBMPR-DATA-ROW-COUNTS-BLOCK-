from decimal import Decimal as D
from lxml import html
from openpyxl import load_workbook
import csv,re,subprocess
from pathlib import Path
rows={}
def add(p,k,v,s,l,b='US GAAP'):
 rows[b,p,k]=(D(str(v)),s,l)
def parse(s,labels,n):
 vals={}
 for k,l in labels.items():
  m=re.search(re.escape(l)+r'\s+((?:\(?[\d,]+\.\d\)?|—|–)(?:\s+(?:\(?[\d,]+\.\d\)?|—|–)){'+str(n-1)+'})',s)
  if not m: 
   if k=='gain': continue
   raise ValueError(l)
  vals[k]=[D(x.replace(',','').replace('(','-').replace(')','')) if x not in ('—','–') else D(0) for x in m[1].split()]
 return vals
op=dict(system='Net system sales',service='Net service and field option sales',sales='Total net sales',cost='Total cost of sales',gross='Gross profit',rd='Research and development costs',sga='Selling, general and administrative costs',operating='Income from operations',gain='Gain (loss) on equity investments',interest='Interest and other, net',pretax='Income before income taxes',tax='Income tax expense',aftertax='Income after income taxes',equityprofit='Profit related to equity method investments',net='Net income')
bs=dict(currentassets='Total current assets',noncurrentassets='Total non-current assets',assets='Total assets',currentliab='Total current liabilities',noncurrentliab='Total non-current liabilities',liab='Total liabilities',equity='Total shareholders’ equity',liabequity='Total liabilities and shareholders’ equity')
cf=dict(cfo='Net cash provided by (used in) operating activities',cfi='Net cash provided by (used in) investing activities',cff='Net cash provided by (used in) financing activities',flow='Net cash flows',fx='Effect of changes in exchange rates on cash',cashchange='Net increase (decrease) in cash and cash equivalents',cashstart='Cash and cash equivalents at beginning of the period',cashend='Cash and cash equivalents at end of the period',ppe='Purchase of property, plant and equipment',intangible='Purchase of intangible assets',dividend='Dividend paid',repurchase='Purchase of treasury shares')
for q in (1,2,3):
 f=f'Q{q}-statements.htm'; a=html.parse(f).xpath('//font')
 periods=[f'Q{q}2025',f'Q{q}2026']+([] if q==1 else [f'{3*q}M2025',f'{3*q}M2026'])
 for i,lab in [(2,op),(5,cf)]:
  vals=parse(' '.join(a[i].text_content().split()),lab,len(periods))
  for k,vs in vals.items():
   for p,v in zip(periods,vs): add(p,k,v,f,f'font block {i}: {lab[k]}')
 for k,vs in parse(' '.join(a[4].text_content().split()),bs,2).items(): add(f'Q{q}2026',k,vs[1],f,f'font block 4: {bs[k]}')
# Annual workbooks original SEC source
for y in (2023,2024):
 f=f'FY{y}.xlsx'; w=load_workbook(f,read_only=True,data_only=True); p=f'FY{y}'
 for sn,lab in [('Consolidated Statements of Oper',dict(op,equityprofit='Profit from equity method investments')),('Consolidated Balance Sheets',bs),('Consolidated Statements of Cash',dict(cf,cfo='Net cash provided by operating activities',cfi='Net cash used in investing activities',cff='Net cash used in financing activities',cashstart='Cash and cash equivalents at beginning of the year',cashend='Cash and cash equivalents at end of the year'))]:
  raw=list(w[sn].values)
  if sn.endswith('Oper'):
   sales=[(i,r) for i,r in enumerate(raw,1) if r[0]=='Total net sales' and isinstance(r[2],(int,float))]
   for k,(i,r) in zip(('system','service'),sales[1:]): add(p,k,r[2],f,f'{sn}!C{i}')
  for k,l in lab.items():
   for i,r in enumerate(raw,1):
    if re.sub(r' \([^)]*\)', '', str(r[0]))==re.sub(r' \([^)]*\)', '', l) and isinstance(r[2],(int,float)): add(p,k,r[2],f,f'{sn}!C{i}'); break
   else:
    if k not in ('system','service','gain'): raise ValueError((y,k,l))
# Annual FY25 PDF, last number in each labeled row; verified page-specific table layouts
f='FY2025-annual-USGAAP.pdf'
def pdfpage(n): return subprocess.check_output(['pdftotext','-f',str(n),'-l',str(n),'-layout',f,'-'],text=True)
s=pdfpage(276)
for k,l in dict(op,rd='Research and development (R&D) costs',sga='Selling, general and administrative (SG&A) costs',equityprofit='Profit from equity method investments').items():
 if k=='gain': continue
 line=next(x for x in s.splitlines() if x.strip().startswith(l))
 vals=re.findall(r'\(?[\d,]+\.\d+\)?',line); add('FY2025',k,vals[-1].replace(',','').replace('(','-').replace(')',''),f,f'p276: {l}')
# verified values read from printed official balance sheet
for k,v in zip(bs.keys(),[30616.1,19950.5,50566.6,24263.9,6690.5,30954.4,19612.2,50566.6]): add('FY2025',k,v,f,f'p278: {bs[k]}')
for k,v in zip(cf.keys(),[12658.5,-3777.8,-8670.5,210.2,-30.1,180.1,12735.9,12916,-1573.6,-57.6,-2550.3,-5950]): add('FY2025',k,v,f,f'p281: {cf[k]}')
# IFRS direct original statutory interim PDF p12. Distinct basis.
for p,vs in [('6M2025',[11336.5,4096.7,15433.2,-7209.8,8223.4,-1768.2,-579.4,5875.8,136.2,-62.2,5949.8,-1040.4,4909.4,121.8,5031.2]),('6M2026',[12844.2,5249.2,18093.4,-8888,9205.4,-2475.9,-605,6124.5,114.2,-43.3,6195.4,-1105.4,5090,145.7,5235.7])]:
 for k,v in zip(('system','service','sales','cost','gross','rd','sga','operating','financeincome','financecost','pretax','tax','aftertax','equityprofit','net'),vs): add(p,k,v,'IFRS-2026-interim.pdf',f'p12: {k}','IFRS')
# IFRS annual original statutory financial statements SEC Exhibit 99.1, p270.
for p,vs in [('FY2023',[21938.6,5619.9,27558.5,-13784.1,13774.4,-3113.1,-1149.4,9511.9,193.9,-152.7,9553.1,-1629.2,7923.9,191.3,8115.2]),('FY2024',[21768.7,6494.2,28262.9,-13979.1,14283.8,-3181,-1165.7,9937.1,182.4,-162.6,9956.9,-1817.7,8139.2,209.8,8349.0]),('FY2025',[24474.3,8193,32667.3,-15735.9,16931.4,-3619.6,-1257.8,12054,223,-118.3,12158.7,-2162.4,9996.3,216.7,10213])]:
 for k,v in zip(('system','service','sales','cost','gross','rd','sga','operating','financeincome','financecost','pretax','tax','aftertax','equityprofit','net'),vs): add(p,k,v,'FY2025-IFRS.htm',f'p270, font block 269: {k}','IFRS')
with open('frozen-baseline.csv','w') as out:
 w=csv.writer(out);w.writerow(['basis','period','metric','EUR_millions','source_file','source_locator'])
 for (b,p,k),(v,s,l) in sorted(rows.items()): w.writerow([b,p,k,v,s,l])
