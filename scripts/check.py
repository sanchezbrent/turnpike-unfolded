"""Check source-coordinate fidelity, complete selections and deploy assets."""
import hashlib, json, math, re, subprocess, os, shutil
from pathlib import Path

root=Path(__file__).resolve().parents[1]
tracked_build_files=['dist/index.html','dist/styles.css','dist/app.js','dist/data.json','research/group-crosswalk.json','research/provenance.json']
expected={name:(root/name).read_bytes() for name in tracked_build_files}
subprocess.run([__import__('sys').executable,str(root/'source/build.py')],check=True)
changed=[name for name,content in expected.items() if (root/name).read_bytes()!=content]
assert not changed, 'Generated files differ; rebuild and commit: '+', '.join(changed)
data=json.loads((root/'dist/data.json').read_text())
baseline=json.loads((root/'verification/source-baseline.json').read_text())
for key in ['source_sha256','record_count','vertex_count','group_count']:
 assert data['meta'][key]==baseline[key], f'Unexpected source-baseline change: {key}'
raw=(root/'research/njdot-source.json').read_bytes()
source={str(f['attributes']['OBJECTID']):f for f in json.loads(raw)['features']}
assert data['meta']['source_sha256']==hashlib.sha256(raw).hexdigest()
ids=set()
for r in data['records']:
 assert r['id'] not in ids
 ids.add(r['id'])
 original=[[[p[0],p[1]] for p in path] for path in source[r['id']]['geometry']['paths']]
 assert r['paths']==original, f"Altered geometry: {r['id']}"
 assert r['vertices']==sum(map(len,original))
 assert all(math.isfinite(c) for path in r['paths'] for p in path for c in p)
 assert source[r['id']]['attributes']['ACTIVE']=='Y'
assert len(ids)==182 and sum(r['vertices'] for r in data['records'])==9705
assert len(data['groups'])==25
group_ids=[id for g in data['groups'] for id in g['records']]
assert len(group_ids)==len(set(group_ids))==len(ids)
assert set(group_ids)==ids
for name in ['index.html','app.js','styles.css']:
 assert (root/'source'/name).read_bytes()==(root/'dist'/name).read_bytes()
html=(root/'dist/index.html').read_text()
for name in re.findall(r'(?:src|href)="([^"#]+)"',html):
 if ':' not in name: assert (root/'dist'/name).is_file(),name
node=os.environ.get('NODE_BIN') or shutil.which('node')
assert node, 'Node.js is required for JavaScript syntax checks; install Node.js or set NODE_BIN.'
subprocess.run([node,'--check',str(root/'dist/app.js')],check=True)
print('PASS: 182 complete source features; all 9,705 original vertices; 25 unique groups; active source roads; matching build assets; JS syntax.')
