"""Prepare exact reader and local notice/source assets; Cargo fetches locked sources, never user data."""
from pathlib import Path
import sys,shutil,json,hashlib
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'tools'))
from package_reader_20 import inventory,digest
from prepare_native_notices_20 import main as prepare_notices, verify_assets
def main():
 prepare_notices()
 notices=ROOT/'apps/native-20/native-notices'
 verify_assets(notices,digest(ROOT/'apps/native-20/src-tauri/Cargo.lock'))
 out=ROOT/'apps/native-20/dist';files=inventory(ROOT)
 for p in notices.rglob('*'):
  if p.is_file():files['native-notices/'+p.relative_to(notices).as_posix()]=p
 if out.exists():shutil.rmtree(out) # Generated build output only, never application/profile data.
 out.mkdir(parents=True)
 for name,source in files.items():
  target=out/name;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(source,target)
 (out/'index.html').write_text('<!doctype html><html lang="en"><meta charset="utf-8"><title>Parallel Bible Reader 2.0</title><a href="releases/v2.0/">Open Reader 2.0</a><script>location.replace("releases/v2.0/"+location.search+location.hash)</script></html>')
 report={'version':'2.0.0','files':[{'path':n,'bytes':p.stat().st_size,'sha256':digest(p)} for n,p in files.items()],'private_data_included':False,'dataset_version_preserved':True}
 (out/'NATIVE-ASSET-MANIFEST.json').write_text(json.dumps(report,indent=2)+'\n')
 print('Prepared native 2.0:',len(files),'verbatim runtime/source files;',sum(p.stat().st_size for p in files.values()),'bytes')
if __name__=='__main__':main()
