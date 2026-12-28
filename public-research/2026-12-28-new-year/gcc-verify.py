#!/usr/bin/env python3
"""Recheck the arithmetic of the packaged, manually transcribed observations."""
import csv,json
from decimal import Decimal as D, ROUND_HALF_UP
from pathlib import Path
p=Path(__file__).resolve().parent
with (p/'gcc-real-estate-observations.csv').open(encoding='utf-8',newline='') as f:rows=list(csv.DictReader(f))
def value(country,metric):
 a=[D(r['reported_value']) for r in rows if r['country']==country and r['metric']==metric]
 assert len(a)==1,(country,metric)
 return a[0]
assert sum(value('Bahrain',x) for x in ['Capital governorate sales','Muharraq governorate sales','Northern governorate sales','Southern governorate sales'])==value('Bahrain','Sale transactions')
assert sum(value('Oman',x) for x in ['Sales contract value','Mortgage contract value','Barter contract value'])==value('Oman','Traded property value')
assert value('Saudi Arabia','Residential transaction value')+value('Saudi Arabia','Non-residential transaction value')==D('25.27')
print('Arithmetic checks passed. These checks do not validate underlying transactions.')
