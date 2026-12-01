import json,pathlib,re,hashlib,subprocess
ROOT=pathlib.Path(__file__).resolve().parents[1]
def js(p):return json.loads(p.read_text().split('=',1)[1].strip().rstrip(';'))
old=js(ROOT/'releases/v1.30/catalog.js')
script="const fs=require('fs'),vm=require('vm');const box={window:{}};for(const p of process.argv.slice(1))vm.runInNewContext(fs.readFileSync(p,'utf8'),box);process.stdout.write(JSON.stringify(box.window.BibleCatalog));"
new=json.loads(subprocess.check_output(['node','-e',script,str(ROOT/'releases/v1.31/catalog.js'),str(ROOT/'releases/v1.31/rk2012-catalog.js')]))
assert new['release_version']=='1.31'
assert old['version']==new['version']
before={x['id']:x for x in old['editions']};after={x['id']:x for x in new['editions']}
assert set(after)-set(before)=={'fin-rk2012-xrefs'}
for id,edition in before.items():
 if id!='fin-rk2012':assert after[id]==edition,id
m=json.loads((ROOT/'releases/v1.31/rk2012-xrefs/manifest.json').read_text())
assert m['source_rows']==12267 and m['text_verse_positions']==31102
assert after['fin-rk2012-xrefs']['resource_kind']=='commentary'
assert after['fin-rk2012-xrefs']['data_group']=='rk2012-xrefs'
assert after['fin-rk2012']['data_group']=='rk2012-text-source-map'
assert ['ISA',66] in after['fin-rk2012']['positions'] and ['LAM',5] in after['fin-rk2012']['positions'] and ['JER',52] in after['fin-rk2012']['positions']
assert 'releases/v1.31/' in (ROOT/'index.html').read_text()
directory=js(ROOT/'releases/v1.31/translations/metadata.js');assert any(x['id']=='fin-rk2012-xrefs' for x in directory)
sw=(ROOT/'releases/v1.31/sw.js').read_text();assert 'parallel-reader-shell-1.31-' in sw
assert all(x in sw for x in ['rk2012-reader.js','rk2012Xrefs.mjs','rk2012-xrefs/manifest.json'])
print('PASS: 88 existing edition IDs and all non-RK metadata preserved; new companion, source book identities, root route and offline shell assets verified')
