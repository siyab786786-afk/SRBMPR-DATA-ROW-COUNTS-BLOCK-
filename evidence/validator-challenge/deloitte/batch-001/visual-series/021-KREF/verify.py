from pathlib import Path
import csv, hashlib
p=Path(__file__).resolve().parent
rows=list(csv.DictReader((p/'independent-CECL-calculations.csv').open()))
for r in rows:
    result=sum(int(r[k]) for k in ['opening','provision','writeoffs_charged','recoveries','FX'])
    assert result==int(r['reported_closing'])==int(r['recomputed_closing'])
    assert result-int(r['reported_closing'])==int(r['delta'])==0
print(f'{len(rows)}/{len(rows)} selected arithmetic checks matched')
for line in (p/'SHA256SUMS.txt').read_text().splitlines():
    digest,name=line.split('  ',1)
    assert hashlib.sha256((p/name).read_bytes()).hexdigest()==digest, name
print('All archive file hashes matched')
