import csv
from decimal import Decimal
from pathlib import Path
for r in csv.DictReader(open(Path(__file__).parent/'calculations.csv')):
 v=sum(Decimal(x) for x in r['inputs_inr'].split(' + '))
 assert v==Decimal(r['recalculated_inr'])==Decimal(r['reported_inr'])
 print(r['test'],str(v),'EXACT')
