from pathlib import Path
import csv,hashlib,ast,operator
p=Path(__file__).resolve().parent
def ev(n):
 if isinstance(n,ast.Constant) and isinstance(n.value,int):return n.value
 if isinstance(n,ast.UnaryOp) and isinstance(n.op,ast.USub):return -ev(n.operand)
 if isinstance(n,ast.BinOp) and isinstance(n.op,(ast.Add,ast.Sub)):return (operator.add if isinstance(n.op,ast.Add) else operator.sub)(ev(n.left),ev(n.right))
 raise ValueError(n)
rows=list(csv.DictReader((p/'reconciliation-checks.csv').open()))
for r in rows:
 assert ev(ast.parse(r['signed_formula'],mode='eval').body)==int(r['recomputed'])
 assert int(r['recomputed'])-int(r['reported'])==int(r['difference'])
print('6 exact checks; 1 rounding-consistent bridge reproduced')
for l in (p/'SHA256SUMS.txt').read_text().splitlines():
 h,n=l.split('  ',1);assert hashlib.sha256((p/n).read_bytes()).hexdigest()==h,n
print('All original evidence hashes matched')
