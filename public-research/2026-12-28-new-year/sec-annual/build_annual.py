#!/usr/bin/env python3
"""Extract same-filing, annual-period SEC revenue and income facts from a local Company Facts ZIP.
Usage: python3 build_annual.py COMPANYFACTS_ZIP PRIOR_BALANCE_CSV OUTPUT_DIR [--limit 10000]
No network requests. Records are SEC filer CIKs, not globally deduplicated companies.
"""
import argparse, csv, gzip, hashlib, json, re
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from datetime import date
from decimal import Decimal, InvalidOperation
from pathlib import Path
from zipfile import ZipFile

REVENUE = {
 'us-gaap':['RevenueFromContractWithCustomerExcludingAssessedTax','Revenues','SalesRevenueNet','RevenueFromContractWithCustomerIncludingAssessedTax'],
 'ifrs-full':['Revenue'],
}
INCOME = {'us-gaap':['NetIncomeLoss','ProfitLoss'], 'ifrs-full':['ProfitLoss','ProfitLossAttributableToOwnersOfParent']}
FIELDS = ['row','cik','entity_name','tickers','fiscal_start','fiscal_end','filed','form','accession','currency',
          'taxonomy','revenue_tag','revenue','income_tag','income','balance_check','balance_residual',
          'source_member_sha256','source_api','filing_index','market_prices_status']
Z = None
def init(path):
 global Z
 Z = ZipFile(path)
def pick(tags, taxonomy, unit, ctx):
 """Choose the first available standard tag with an unambiguous annual duration."""
 for tag in tags:
  records = taxonomy.get(tag,{}).get('units',{}).get(unit,[])
  matches=[]
  for r in records:
   if (r.get('accn')!=ctx['accession'] or r.get('form')!=ctx['form']
       or r.get('end')!=ctx['fiscal_end'] or r.get('filed')!=ctx['filed'] or not r.get('start')):continue
   try: duration=(date.fromisoformat(r['end'])-date.fromisoformat(r['start'])).days+1
   except (ValueError,TypeError):continue
   if 330<=duration<=400:matches.append(r)
  if not matches:continue
  keys={(r.get('start'),str(r.get('val'))) for r in matches}
  if len(keys)!=1:return None
  try:
   val=Decimal(str(matches[0]['val']))
   if not val.is_finite():return None
  except (KeyError,InvalidOperation):return None
  return tag,format(val,'f'),matches[0]
 return None
def process(ctx):
 member=ctx['source_member']
 raw=Z.read(member)
 digest=hashlib.sha256(raw).hexdigest()
 if digest!=ctx['source_member_sha256']:return None,'SOURCE_HASH_MISMATCH'
 doc=json.loads(raw)
 if str(doc.get('cik','')).zfill(10)!=ctx['cik']:return None,'CIK_MISMATCH'
 tax=ctx['taxonomy']
 if tax not in REVENUE:return None,'UNSUPPORTED_TAXONOMY'
 facts=doc.get('facts',{}).get(tax,{})
 rev=pick(REVENUE[tax],facts,ctx['currency'],ctx)
 inc=pick(INCOME[tax],facts,ctx['currency'],ctx)
 if not rev or not inc:return None,'ANNUAL_REVENUE_OR_INCOME_UNAVAILABLE_OR_AMBIGUOUS'
 if rev[2]['start']!=inc[2]['start']:return None,'PERIOD_MISMATCH'
 row={k:ctx[k] for k in ['cik','entity_name','tickers','fiscal_end','filed','form','accession','currency',
                           'taxonomy','source_member_sha256','source_api','filing_index']}
 row.update(fiscal_start=rev[2]['start'],revenue_tag=rev[0],revenue=rev[1],income_tag=inc[0],income=inc[1],
            balance_check=ctx['status'],balance_residual=ctx['residual'],market_prices_status='NOT_CHECKED')
 evidence={'cik':ctx['cik'],'source_member':member,'source_member_sha256':digest,
           'taxonomy':tax,'currency':ctx['currency'],'revenue_tag':rev[0],'revenue_fact':rev[2],
           'income_tag':inc[0],'income_fact':inc[2],'filing_index':ctx['filing_index']}
 return (row,evidence),'EXTRACTED'
def main():
 p=argparse.ArgumentParser()
 p.add_argument('bulk');p.add_argument('balance_csv');p.add_argument('out')
 p.add_argument('--limit',type=int,default=10000);p.add_argument('--workers',type=int,default=6)
 a=p.parse_args();out=Path(a.out);out.mkdir(parents=True,exist_ok=True)
 with open(a.balance_csv,encoding='utf-8',newline='') as f:
  candidates=[r for r in csv.DictReader(f) if r['fiscal_end'] and r['accession'] and r['currency'] and r['taxonomy']]
 # Most recent fiscal period first. This includes historical periods if recent records are insufficient.
 candidates.sort(key=lambda r:(r['fiscal_end'],r['filed'],r['status']=='MATCH',r['cik']),reverse=True)
 counts=Counter();years=Counter();balance=Counter();seen=set();n=0
 with ProcessPoolExecutor(max_workers=a.workers,initializer=init,initargs=(a.bulk,)) as pool, \
      (out/'annual-filer-records.csv').open('w',encoding='utf-8',newline='') as f, \
      gzip.open(out/'annual-source-facts.jsonl.gz','wt',encoding='utf-8') as g:
  w=csv.DictWriter(f,fieldnames=FIELDS);w.writeheader()
  for i in range(0,len(candidates),256):
   for result,status in pool.map(process,candidates[i:i+256],chunksize=8):
    counts[status]+=1
    if not result:continue
    row,evidence=result
    if row['cik'] in seen:raise ValueError('Duplicate CIK')
    seen.add(row['cik']);n+=1;row['row']=n;w.writerow(row)
    g.write(json.dumps(evidence,separators=(',',':'),ensure_ascii=False)+'\n')
    years[row['fiscal_end'][:4]]+=1;balance[row['balance_check']]+=1
    if n>=a.limit:break
   if n>=a.limit:break
 def sha(path):
  h=hashlib.sha256()
  with open(path,'rb') as f:
   for b in iter(lambda:f.read(1048576),b''):h.update(b)
  return h.hexdigest()
 summary={'extracted_filer_records':n,'distinct_ciks':len(seen),'fiscal_end_years':dict(sorted(years.items())),
          'balance_check_counts':dict(balance),'candidate_outcomes':dict(counts),
          'source':'SEC Company Facts bulk and local balance-check register',
          'balance_register_sha256':sha(a.balance_csv),
          'output_sha256':{p.name:sha(p) for p in [out/'annual-filer-records.csv',out/'annual-source-facts.jsonl.gz']},
          'limits':['Same-filing reported annual facts extracted; no independent audit of the financial statements.',
                    'Balance checks are arithmetic only. Filer CIKs are not globally deduplicated companies.',
                    'Fiscal periods vary. No prices, dividends, options, bonds or market valuations checked.']}
 (out/'annual-summary.json').write_text(json.dumps(summary,indent=2)+'\n')
 print(json.dumps(summary,indent=2))
if __name__=='__main__':main()
