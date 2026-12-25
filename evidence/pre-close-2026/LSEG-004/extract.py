from pathlib import Path
import csv,re,subprocess
from decimal import Decimal as D
from lxml import html
rows={}
def add(p,b,k,v,f,loc,unit='GBP million'):
 rows[b,p,k]=(D(str(v)),f,loc,unit)
def block(p,b,f,loc,keys,vals,unit='GBP million'):
 for k,v in zip(keys.split(),vals):add(p,b,k,v,f,loc+': '+k,unit)
I='revenue treasury other income cost gross opex disposal remeasure investments associate ebitda da operating financeincome financecost digital pretax tax profit attributable nci'
B='noncurrentassets currentassets assets currentliab noncurrentliab liab netassets equityholders ncinterest equity'
C='cashgenerated interestreceived interestpaid taxespaid cfo cfi cff cashchange fx cashstart cashend'
A='exrecoveries recoveries adjebitda adjoperating nonunderbefore nonunderda adjda'
for y,i,b,c,a in [
(2023,[8061,289,29,8379,-1143,7236,-3806,0,69,15,0,3514,-2143,1371,159,-335,0,1195,-247,948,761,187],[35371,769639,805010,768578,10488,779066,25944,23807,2137,25944],[3223,148,-212,-217,2942,-1369,-1086,487,-116,3209,3580],[8009,370,3777,2862,263,1228,915]),
(2024,[8579,266,13,8858,-1173,7685,-3771,8,0,27,-4,3945,-2482,1463,175,-380,0,1258,-337,921,685,236],[34777,698042,732819,696535,11131,707666,25153,23013,2140,25153],[3971,145,-325,-395,3396,-1279,-2164,-47,-58,3580,3475],[8494,364,4148,3165,203,1499,983]),
(2025,[9081,257,8,9346,-1113,8233,-3869,0,0,0,1,4365,-2238,2127,153,-340,29,1969,-463,1506,1249,257],[33134,763570,796704,763515,11021,774536,22168,19779,2389,22168],[4205,117,-304,-396,3622,-2046,-1061,515,-41,3475,3949],[8986,360,4523,3506,158,1221,1017])]:
 p=f'FY{y}';f=p+'.pdf'; pages={2023:[171,173,175,44],2024:[164,166,168,42],2025:[118,120,122,28]}[y]
 block(p,'IFRS',f,'printed p'+str(pages[0]),I,i);block(p,'IFRS',f,'printed p'+str(pages[1]),B,b);block(p,'IFRS',f,'printed p'+str(pages[2]),C,c)
 block(p,'APM',f,'Financial review and non-underlying bridge',A,a)
 add(p,'APM','margin',[47.2,48.8,50.3][y-2023],f,'Financial review: adjusted EBITDA margin','percent')
for y,i,b,c,a in [
(2025,[4540,128,4,4672,-602,4070,-1915,0,0,0,0,2155,-1094,1061,91,-161,0,991,-230,761,649,112],None,[1782,54,-141,-213,1482,-674,-757,51,-74,3475,3452],[4489,183,2223,1726,68,597,497]),
(2026,[4838,143,4,4985,-576,4409,-1894,0,0,0,0,2515,-1087,1428,65,-215,0,1278,-319,959,814,145],[32891,863438,896329,862367,12891,875258,21071,18701,2370,21071],[2135,58,-164,-244,1785,-528,-1159,98,9,3949,4056],[4799,186,2527,2008,12,568,519])]:
 p=f'H1{y}';f='H1-2026.pdf';block(p,'IFRS',f,'printed p31',I,i)
 if b:block(p,'IFRS',f,'printed p33',B,b)
 block(p,'IFRS',f,'printed p35',C,c)
 block(p,'APM',f,'p1 summary / Note 2.2 adjusted EBITDA bridge',A,a)
 add(p,'APM','margin',{2025:49.5,2026:52.7}[y],f,'p1 headline adjusted EBITDA margin','percent')
# Q3 issuer table p10 re-presented history, exact rows. All are published actual, not estimates.
t=subprocess.check_output(['pdftotext','-layout','Q3-2026.pdf','-'],text=True)
pg=next(x for x in t.split('\f') if x.lstrip().startswith('Total income and gross profit by quarter'))
labels={'workflows':'Workflows','datafeeds':'Data & Feeds','analytics':'Analytics','da':'Data & Analytics1','sub':'Subscription','asset':'Asset-based','ftse':'FTSE Russell','risk':'Risk Intelligence','subbusinesses':'Subscription Businesses2','equities':'Equities','fixed':'Fixed Income, Derivatives & Other','fx':'FX','otc':'OTC Derivatives','securities':'Securities & Reporting','noncash':'Non-cash collateral','treasury':'Net treasury income','markets':'Markets','other':'Other','exrecoveries':'Total income (excl. recoveries)','recoveries':'Recoveries','income':'Total income (incl. recoveries)','cost':'Cost of sales','gross':'Gross profit'}
periods='Q12025 Q22025 Q32025 Q42025 FY2025 Q12026 Q22026 Q32026 9M2026'.split()
for k,label in labels.items():
 line=next(x for x in pg.splitlines() if re.match(r'^\s*'+re.escape(label)+r'\s{2,}',x))
 nums=re.findall(r'\(?\d[\d,]*\)?',line[len(line)-len(line.lstrip()):][len(label):])
 assert len(nums)==9,(k,nums)
 for p,v in zip(periods,nums):add(p,'TRADING',k,v.replace(',','').replace('(','-').replace(')',''),'Q3-2026.pdf','p10 re-presented table: '+label)
# original Q1 contemporaneous comparable group totals, before later reallocation; preserve separately.
a=html.parse('Q1-2026.html')
for tr in a.xpath('//table//tr'):
 c=[' '.join(td.text_content().split()) for td in tr.xpath('./td|./th')]
 lookup={'Total income (excl. recoveries)':'exrecoveries','Recoveries':'recoveries','Total income (incl. recoveries)':'income','Cost of sales':'cost','Gross profit':'gross'}
 if c and c[0] in lookup:
  for p,v in zip(('Q12026','Q12025'),c[1:3]):add(p,'Q1_ORIGINAL',lookup[c[0]],v.replace(',','').replace('(','-').replace(')',''),'Q1-2026.html','original trading table: '+c[0])
with open('frozen-baseline.csv','w') as out:
 w=csv.writer(out);w.writerow(['basis','period','metric','value','source_file','source_locator','unit'])
 for (b,p,k),(v,f,l,u) in sorted(rows.items()):w.writerow([b,p,k,v,f,l,u])
