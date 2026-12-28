#!/usr/bin/env python3
"""Verify the exported annual records against their preserved SEC fact objects."""
import csv, gzip, json, hashlib, sys
from datetime import date
from decimal import Decimal
from pathlib import Path
root=Path(sys.argv[1] if len(sys.argv)>1 else Path(__file__).resolve().parent)
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for block in iter(lambda:f.read(1048576),b''):h.update(block)
 return h.hexdigest()
with (root/'annual-filer-records.csv').open(encoding='utf-8',newline='') as f: rows=list(csv.DictReader(f))
with gzip.open(root/'annual-source-facts.jsonl.gz','rt',encoding='utf-8') as f: facts=[json.loads(s) for s in f]
assert len(rows)==len(facts)==len({r['cik'] for r in rows})
for r,e in zip(rows,facts):
 assert r['cik']==e['cik'] and r['source_member_sha256']==e['source_member_sha256']
 assert r['taxonomy']==e['taxonomy'] and r['currency']==e['currency']
 assert r['revenue_tag']==e['revenue_tag'] and r['income_tag']==e['income_tag']
 for label in ('revenue','income'):
  fact=e[label+'_fact']
  assert Decimal(r[label])==Decimal(str(fact['val']))
  assert r['fiscal_start']==fact['start'] and r['fiscal_end']==fact['end']
  assert r['accession']==fact['accn'] and r['form']==fact['form'] and r['filed']==fact['filed']
 duration=(date.fromisoformat(r['fiscal_end'])-date.fromisoformat(r['fiscal_start'])).days+1
 assert 330<=duration<=400
summary=json.loads((root/'annual-summary.json').read_text())
assert len(rows)==summary['extracted_filer_records']
for name,digest in summary['output_sha256'].items():assert sha(root/name)==digest
print(json.dumps({'result':'PASS','records':len(rows),'scope':'export and preserved fact consistency'},indent=2))
