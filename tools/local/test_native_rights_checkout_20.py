"""Actual Git checkout with Windows autocrlf must preserve pinned lock/notice bytes."""
import json, subprocess, tempfile
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]

def main():
    review=json.loads((ROOT/'editor-notes/research/native-notice-review-20.json').read_text())
    paths=['apps/native-20/src-tauri/Cargo.lock']+sorted({s['path'] for s in review['sources']})
    with tempfile.TemporaryDirectory() as temporary:
        root=Path(temporary)/'repo';out=Path(temporary)/'checkout';root.mkdir()
        def git(*args):return subprocess.run(['git',*args],cwd=root,check=True,capture_output=True)
        git('init','-q');git('config','core.autocrlf','false')
        for name in ['.gitattributes',*paths]:
            target=root/name;target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes((ROOT/name).read_bytes())
        git('add','.');git('config','core.autocrlf','true')
        git('checkout-index','--all','--prefix='+out.as_posix()+'/')
        for name in paths:
            assert (out/name).read_bytes()==(ROOT/name).read_bytes(), 'Windows checkout changed pinned bytes: '+name
    print('PASS actual Git autocrlf=true checkout:',len(paths),'pinned Cargo lock/upstream source files preserved byte-for-byte')

if __name__=='__main__':main()
