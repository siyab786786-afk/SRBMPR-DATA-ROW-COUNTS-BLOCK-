#!/usr/bin/env python3
"""Extract all India-jurisdiction records from a GLEIF golden-copy CSV ZIP.
Usage: python3 extract_india_lei.py GOLDEN_COPY.zip REGISTRATION_AUTHORITIES.csv OUTPUT_DIR
The selected source fields are preserved. The right-side checks are local arithmetic
and reference-list checks, not confirmation of a licence or an independent audit.
"""
import csv, io, zipfile, sys, json, hashlib, re, collections
from pathlib import Path
src, authorities, out = map(Path, sys.argv[1:4])
out.mkdir(parents=True, exist_ok=True)
def digest(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(8*1024*1024),b''): h.update(b)
 return h.hexdigest()
def checksum(lei):
 if not re.fullmatch(r'[A-Z0-9]{18}[0-9]{2}',lei): return 'INVALID_FORMAT'
 n=0
 for c in lei:
  n=(n*(10 if c.isdigit() else 100)+(int(c) if c.isdigit() else ord(c)-55))%97
 return 'PASS' if n==1 else 'FAIL'
with authorities.open(encoding='utf-8-sig',newline='') as f:
 ra={r['Registration Authority Code']:r for r in csv.DictReader(f)}
fields=['LEI','Entity.LegalName','Entity.LegalJurisdiction','Entity.EntityCategory',
 'Entity.EntityStatus','Entity.RegistrationAuthority.RegistrationAuthorityID',
 'Entity.RegistrationAuthority.OtherRegistrationAuthorityID',
 'Entity.RegistrationAuthority.RegistrationAuthorityEntityID',
 'Entity.LegalForm.EntityLegalFormCode','Entity.EntityCreationDate',
 'Registration.InitialRegistrationDate','Registration.LastUpdateDate',
 'Registration.RegistrationStatus','Registration.ValidationSources']
counts=collections.Counter(); status=collections.Counter(); jurisdiction_ra=collections.Counter()
seen=set(); total=0
extra=['source_row','lei_checksum','ra_code_in_gleif_list','ra_country_code','ra_website',
       'duplicate_lei_in_india','selected_fields_sha256']
with zipfile.ZipFile(src) as z, (out/'india-lei-register.csv').open('w',encoding='utf-8',newline='') as dest:
 name=z.namelist()[0]
 with io.TextIOWrapper(z.open(name),encoding='utf-8-sig',newline='') as f:
  reader=csv.reader(f); header=next(reader); index={k:header.index(k) for k in fields}
  writer=csv.DictWriter(dest,fieldnames=fields+extra);writer.writeheader()
  for total,row in enumerate(reader,1):
   if not row[index['Entity.LegalJurisdiction']].startswith('IN'): continue
   # GLEIF jurisdictions are ISO 3166 codes, either IN or IN-xx.
   j=row[index['Entity.LegalJurisdiction']]
   if j!='IN' and not j.startswith('IN-'): continue
   d={k:row[i] for k,i in index.items()}; lei=d['LEI']
   ra_code=d['Entity.RegistrationAuthority.RegistrationAuthorityID']; a=ra.get(ra_code,{})
   check=checksum(lei); duplicate=lei in seen;seen.add(lei)
   counts['india_records']+=1;counts['checksum_'+check]+=1
   counts['ra_code_in_list' if a else 'ra_code_missing_or_unlisted']+=1
   if duplicate:counts['duplicate_lei']+=1
   status[(d['Entity.EntityStatus'],d['Registration.RegistrationStatus'])]+=1
   jurisdiction_ra[ra_code]+=1
   canonical=json.dumps(d,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()
   d.update(source_row=total,lei_checksum=check,ra_code_in_gleif_list='YES' if a else 'NO',
    ra_country_code=a.get('Country Code',''),ra_website=a.get('Website',''),
    duplicate_lei_in_india='YES' if duplicate else 'NO',
    selected_fields_sha256=hashlib.sha256(canonical).hexdigest())
   writer.writerow(d)
   if counts['india_records']%25000==0: print('India',counts['india_records'],'global rows',total,flush=True)
summary={'source_records_read':total,'india_jurisdiction_records':counts['india_records'],
 'counts':dict(counts),'status_counts':[{'entity_status':k[0],'registration_status':k[1],'count':v} for k,v in sorted(status.items())],
 'distinct_lei':len(seen),'distinct_registration_authority_codes':len(jurisdiction_ra),
 'source_zip_sha256':digest(src),'registration_authorities_sha256':digest(authorities),
 'output_sha256':digest(out/'india-lei-register.csv'),
 'scope':'GLEIF snapshot records with LegalJurisdiction IN or IN-*; not all Indian companies, licences or listed securities.',
 'checks':'ISO 17442 LEI format and MOD 97; lookup of code in GLEIF authority list. No direct registrar confirmation, valuation or price verification.'}
(out/'india-lei-summary.json').write_text(json.dumps(summary,indent=2,ensure_ascii=False)+'\n')
print(json.dumps(summary,indent=2),flush=True)
