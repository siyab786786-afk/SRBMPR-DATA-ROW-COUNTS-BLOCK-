#!/usr/bin/env python3
"""Build and independently recheck a 10,000-record India LEI reference sample.
Input is the SRBMPR selected-fields export of the GLEIF 2026-12-28 golden copy.
No prices, valuations, annual financial statements or registrar queries are checked.
Usage: python3 build_verify.py INDIA_LEI_CSV OUTPUT_DIRECTORY
"""
import csv,hashlib,json,re,sys
from pathlib import Path
source,out=map(Path,sys.argv[1:3]);out.mkdir(parents=True,exist_ok=True)
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def check_lei(s):
 if not re.fullmatch('[A-Z0-9]{18}[0-9]{2}',s):return False
 n=0
 for c in s:n=(n*(10 if c.isdigit() else 100)+(int(c) if c.isdigit() else ord(c)-55))%97
 return n==1
cin_pattern=re.compile(r'[UL][0-9]{5}[A-Z]{2}[0-9]{4}[A-Z]{3}[0-9]{6}')
seen_cin=set();seen_lei=set();count=0
fields=['serial','legal_name','lei','cin_as_reported','entity_status_as_reported','registration_status_as_reported',
 'gleif_source_row','source_selected_fields_sha256','lei_checksum','cin_pattern','authority_code','source_api_record','annual_market_data_status']
target=out/'india-10000-reference-checks.csv'
with source.open(encoding='utf-8',newline='') as f,target.open('w',encoding='utf-8',newline='') as g:
 w=csv.DictWriter(g,fieldnames=fields);w.writeheader()
 for r in csv.DictReader(f):
  cin=r['Entity.RegistrationAuthority.RegistrationAuthorityEntityID'];lei=r['LEI']
  if not (r['Entity.RegistrationAuthority.RegistrationAuthorityID']=='RA000394' and
    r['Entity.EntityStatus']=='ACTIVE' and r['Registration.RegistrationStatus']=='ISSUED' and
    cin_pattern.fullmatch(cin) and check_lei(lei) and cin not in seen_cin and lei not in seen_lei):continue
  selected={k:r[k] for k in ['LEI','Entity.LegalName','Entity.LegalJurisdiction','Entity.EntityCategory','Entity.EntityStatus',
   'Entity.RegistrationAuthority.RegistrationAuthorityID','Entity.RegistrationAuthority.OtherRegistrationAuthorityID',
   'Entity.RegistrationAuthority.RegistrationAuthorityEntityID','Entity.LegalForm.EntityLegalFormCode','Entity.EntityCreationDate',
   'Registration.InitialRegistrationDate','Registration.LastUpdateDate','Registration.RegistrationStatus','Registration.ValidationSources']}
  digest=hashlib.sha256(json.dumps(selected,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()
  if digest!=r['selected_fields_sha256']:raise ValueError('Source selected-field hash mismatch')
  seen_cin.add(cin);seen_lei.add(lei);count+=1
  w.writerow(dict(zip(fields,[count,r['Entity.LegalName'],lei,cin,r['Entity.EntityStatus'],r['Registration.RegistrationStatus'],
   r['source_row'],digest,'PASS','PASS','RA000394','https://api.gleif.org/api/v1/lei-records/'+lei,'NOT_CHECKED'])))
  if count==10000:break
if count!=10000:raise ValueError('Fewer than 10000 qualifying unique records')
# A second pass tests the output, including independent counts and uniqueness.
with target.open(encoding='utf-8',newline='') as f:
 rows=list(csv.DictReader(f))
assert len(rows)==len({r['lei'] for r in rows})==len({r['cin_as_reported'] for r in rows})==10000
assert all(check_lei(r['lei']) and cin_pattern.fullmatch(r['cin_as_reported']) for r in rows)
summary={'records':len(rows),'distinct_lei':len({r['lei'] for r in rows}),'distinct_cin':len({r['cin_as_reported'] for r in rows}),
 'input_sha256':sha(source),'output_sha256':sha(target),'scope':'First 10000 qualifying records in GLEIF India source order; ACTIVE/ISSUED, RA000394, unique structurally valid CIN and LEI.',
 'checks':['LEI format and MOD 97','CIN format only','selected source-field SHA-256','unique LEI and CIN within output'],
 'not_checked':['direct MCA register match or current licence','2026 company financial statements or valuation','one-year prices, trades, dividends, options or bonds'],
 'source':'GLEIF Golden Copy 2026-12-28, CC0; RA000394 is the GLEIF Companies Register code for India.',
 'byline':['Siyab Raheman Gulwadi Abbushet — Founder, SRBMPR','Raziya Raheman — Co-Founder & Time Researcher']}
(out/'summary.json').write_text(json.dumps(summary,indent=2,ensure_ascii=False)+'\n')
print(json.dumps(summary,indent=2))
