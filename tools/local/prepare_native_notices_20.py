"""Prepare locally readable notices and exact per-crate source exports; no user stores."""
from pathlib import Path
import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import tempfile
from audit_native_rights_20 import audit, write_report
from verify_native_rights_review_20 import verify as verify_review

LIMIT=25*1024*1024


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def export_name(name):
    result=re.sub(r'[^A-Za-z0-9._-]','_',name)
    if not result or result.startswith('.') or len(result)>120:
        raise ValueError('Unsupported source export name')
    return result


def stage(root,out,report,texts,cache):
    if Path(out).is_symlink():raise ValueError('Generated output must not be a symlink')
    root,out,cache=Path(root).resolve(),Path(out).resolve(),Path(cache).resolve()
    if out!=root/'apps/native-20/native-notices':
        raise ValueError('Output must be generated native build data')
    lock=root/'apps/native-20/src-tauri/Cargo.lock'
    if sha(lock)!=report['lock_sha256'] or not report['all_archive_checksums_verified']:
        raise ValueError('Stale or unverified lock inventory')
    review=json.loads((root/'editor-notes/research/native-notice-review-20.json').read_text(encoding='utf-8'))
    statuses={(p['name'],p['version']):p['status'] for p in review['cases']}
    if out.exists():shutil.rmtree(out)
    out.mkdir(parents=True)
    write_report(report,texts,out)
    packages=[]
    for p in report['packages']:
        name=p['archive']
        if Path(name).name!=name or '\\' in name:raise ValueError('Unsafe source filename')
        matches=[f for f in cache.glob('*/'+name) if not f.is_symlink() and f.resolve().is_relative_to(cache) and sha(f)==p['archive_sha256']]
        if not matches:raise ValueError('Missing or altered source archive: '+name)
        source=matches[0]
        if source.stat().st_size>LIMIT:raise ValueError('Source exceeds the existing native export limit')
        target=out/'crates'/name;target.parent.mkdir(exist_ok=True);shutil.copyfile(source,target)
        packages.append({'name':p['name'],'version':p['version'],'license':p['declared_license'],
                         'path':'crates/'+name,'sha256':p['archive_sha256'],'bytes':source.stat().st_size,
                         'exportName':export_name(name),'reviewStatus':statuses.get((p['name'],p['version']),'archive-notice-present'),
                         'upstream':p['source_archive_url']})
    ui=root/'apps/native-20/notice-ui'
    for name in ('index.html','notices.js'):shutil.copyfile(ui/name,out/name)
    for p in review['sources']:
        source=root/p['path']
        if source.is_symlink() or not source.resolve().is_relative_to(root) or sha(source)!=p['sha256']:
            raise ValueError('Upstream snapshot identity differs')
        target=out/'upstream'/Path(p['path']).name;target.parent.mkdir(exist_ok=True);shutil.copyfile(source,target)
    shutil.copyfile(root/'editor-notes/research/native-notice-review-20.json',out/'UPSTREAM-REVIEW.json')
    shutil.copyfile(root/'LICENSE',out/'PROJECT-LICENSE.txt')
    index={'sourceCommit':report['source_commit'],'lockSha256':report['lock_sha256'],
           'noticeSha256':sha(out/'ARCHIVED-NOTICES.txt'),'packages':packages,
           'publicReleaseApproved':False,'scope':'Complete locked Cargo source inventory, including build/platform-only dependencies. Other native/system/SDK/font/Scripture terms remain separate.'}
    (out/'source-index.json').write_text(json.dumps(index,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    files=[{'path':p.relative_to(out).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)} for p in sorted(out.rglob('*')) if p.is_file()]
    manifest={'source_commit':report['source_commit'],'lock_sha256':report['lock_sha256'],'public_release_approved':False,'files':files}
    (out/'ASSET-MANIFEST.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
    verify_assets(out,report['lock_sha256'])
    print(json.dumps({'native_notice_files':len(files)+1,'source_archives':len(packages),
                      'source_bytes':sum(p['bytes'] for p in packages),'largest_source_bytes':max((p['bytes'] for p in packages),default=0),
                      'notice_sha256':index['noticeSha256'],'asset_manifest_sha256':sha(out/'ASSET-MANIFEST.json'),'public_release_approved':False}))
    return index


def verify_assets(out,lock_sha):
    out=Path(out).resolve()
    m=json.loads((out/'ASSET-MANIFEST.json').read_text(encoding='utf-8'))
    if m['lock_sha256']!=lock_sha or m['public_release_approved'] is not False:raise ValueError('Notice asset identity/clearance differs')
    expected={p['path']:p for p in m['files']}
    if len(expected)!=len(m['files']):raise ValueError('Duplicate notice asset')
    actual={p.relative_to(out).as_posix() for p in out.rglob('*') if p.is_file()}-{'ASSET-MANIFEST.json'}
    if actual!=expected.keys():raise ValueError('Notice asset inventory differs')
    for name,item in expected.items():
        p=out/name
        if p.is_symlink() or not p.resolve().is_relative_to(out) or p.stat().st_size!=item['bytes'] or sha(p)!=item['sha256']:
            raise ValueError('Notice asset bytes differ')
    return m


def main():
    root=Path(__file__).resolve().parents[2]
    out=root/'apps/native-20/native-notices'
    source_commit=os.environ.get('GITHUB_SHA') or subprocess.check_output(['git','rev-parse','HEAD'],cwd=root,text=True).strip()
    result=subprocess.run(['cargo','metadata','--locked','--format-version','1','--manifest-path','apps/native-20/src-tauri/Cargo.toml'],cwd=root,capture_output=True,encoding='utf-8',check=True)
    cache=Path(os.environ.get('CARGO_HOME',str(Path.home()/'.cargo')))/'registry/cache'
    with tempfile.TemporaryDirectory() as temporary:
        metadata=Path(temporary)/'metadata.json';metadata.write_text(result.stdout,encoding='utf-8')
        report,texts=audit(metadata,root/'apps/native-20/src-tauri/Cargo.lock',cache,source_commit)
        inventory=Path(temporary)/'inventory';write_report(report,texts,inventory)
        verify_review(root,inventory/'DEPENDENCY-RIGHTS.json')
        stage(root,out,report,texts,cache)


if __name__=='__main__':main()
