"""Independent package roundtrip, provenance and actual stored endpoint checks."""
import argparse,base64,gzip,hashlib,json,pathlib,collections
p=argparse.ArgumentParser();p.add_argument('--package',type=pathlib.Path,required=True);p.add_argument('--rows',type=pathlib.Path,required=True);p.add_argument('--bible',type=pathlib.Path,required=True);p.add_argument('--peer',type=pathlib.Path);a=p.parse_args();m=json.loads((a.package/'manifest.json').read_text())
assert not m['proposals_applied'] and not m['semantic_exhaustive_review_complete']
assert hashlib.sha256(a.rows.read_bytes()).hexdigest()==m['source_rows_sha256']
assert hashlib.sha256(a.bible.read_bytes()).hexdigest()==m['rk_text_sha256']
original=[json.loads(l) for l in a.rows.read_text().splitlines()];known_ids={r['id'] for r in original};verses=json.loads(a.bible.read_text())['verses'];aliases=m['source_book_aliases']
stored={(aliases[v['book']],v['chapter'],v['verse']) for v in verses};assert len(stored)==31102
all_sources=[];runtime=[]
def get(part):
 z=base64.b64decode((a.package/part['path']).read_bytes(),validate=True);assert len(z)==part['gzip_bytes'] and hashlib.sha256(z).hexdigest()==part['sha256'];b=gzip.decompress(z);assert len(b)==part['bytes'];return json.loads(b)
for book,part in m['books'].items():
 d=get(part);assert d['book']==book and len(gzip.decompress(base64.b64decode((a.package/part['path']).read_bytes())))<=1048576
 all_sources+=get(m['sources'][book])
 for row in d['rows']:
  assert (book,row[0],row[1]) in stored
  runtime.append((book,*row))
  targets=row[2];assert len({tuple(t[:9]) for t in targets})==len(targets)
  for t in targets:
   assert (t[0],t[5],t[6]) in stored and (t[0],t[7],t[8]) in stored
   assert t[9] and all(rid in known_ids for rid in t[9])
assert sorted(all_sources,key=lambda r:r['id'])==sorted(original,key=lambda r:r['id'])
assert len(runtime)==31102 and len({(r[0],r[1],r[2]) for r in runtime})==31102
unlinked=get(m['unlinked']);assert len(unlinked)==m['unlinked_records'];reviews=get(m['review']);assert len(reviews)==101
if a.peer:
 files=[p.relative_to(a.package) for p in a.package.rglob('*') if p.is_file()]
 for f in files:assert (a.package/f).read_bytes()==(a.peer/f).read_bytes(),str(f)
report={'passed':True,'source_rows_preserved':len(all_sources),'stored_rows':len(runtime),'unique_navigable_ranges':sum(len(r[3]) for r in runtime),'quarantined_technical_records':len(unlinked),'all_target_endpoints_resolve':True,'duplicates_removed_with_all_source_ids_preserved':True,'peer_package_identical':bool(a.peer),'semantic_exhaustive_review_complete':False}
print(json.dumps(report,indent=2))
