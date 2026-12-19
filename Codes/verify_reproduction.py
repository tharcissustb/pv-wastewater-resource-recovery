"""Compare regenerated datasets to the frozen repository copies."""
from pathlib import Path
import hashlib
root=Path(__file__).resolve().parents[1]
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
pairs=[]
for folder in ('Evidence','Figure_Data'):
    for p in (root/'Protocol'/folder).glob('*.csv'):
        pairs.append((p,root/'Data'/'regenerated'/folder/p.name))
for p in (root/'Protocol'/'Engineering').iterdir():
    if p.name!='R3_engineering_data.csv' and p.suffix in ('.csv','.json'):
        pairs.append((p,root/'Data'/'regenerated'/'engineering'/p.name))
for p,q in pairs:
    if not q.is_file() or sha(p)!=sha(q):
        raise SystemExit(f'Mismatch or missing: {q.relative_to(root)}')
print(f'{len(pairs)} regenerated data files match the frozen SHA-256 values.')
