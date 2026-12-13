from pathlib import Path
import json,hashlib
root=Path(__file__).resolve().parents[1]
m=json.loads((root/'MANIFEST.json').read_text())
for x in m['files']:
 p=root/x['path']
 assert hashlib.sha256(p.read_bytes()).hexdigest()==x['sha256'],str(p)
n=json.loads((root/'notebooks/research_log_with_outputs.ipynb').read_text())
assert len(n['cells'])==158
assert sum(len(c.get('outputs',[])) for c in n['cells'])==1544
print('Verified compact archive, 158 cells and 1544 saved outputs. No research code executed.')
