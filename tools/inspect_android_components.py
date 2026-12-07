"""Read an immutable review APK; never execute its contents or grant release approval."""
import argparse
import base64
import collections
import hashlib
import json
from pathlib import Path
import re
import struct
import subprocess
import tempfile
import zipfile

APK_SHA = 'e0418e908c379103daff9d766d7b477115da697df3cfd68fbc0698933253ae58'
SOURCE = '1f7f1ee6fcaaa948ed33dd1802f43e4462c4e8f9'

def sha(data): return hashlib.sha256(data).hexdigest()

def dex_packages(data):
    if not data.startswith(b'dex\n'): raise ValueError('Not a DEX file')
    count, offset = struct.unpack_from('<II', data, 56)
    groups = collections.Counter()
    for i in range(count):
        at = struct.unpack_from('<I', data, offset + 4*i)[0]
        for _ in range(5):
            value = data[at]; at += 1
            if value < 128: break
        else: raise ValueError('Invalid DEX length')
        end = data.index(b'\0', at)
        text = data[at:end].decode('utf-8', errors='replace')
        if re.fullmatch(r'L[\w$/]+;', text):
            package = text[1:-1].rsplit('/', 1)[0].replace('/', '.')
            groups[package] += 1
    return dict(sorted(groups.items()))

def inspect(path, expected_sha, aapt2=None):
    raw = Path(path).read_bytes()
    if sha(raw) != expected_sha: raise ValueError('APK SHA-256 mismatch')
    result = dict(source_commit=SOURCE, apk_sha256=sha(raw), apk_bytes=len(raw),
                  notices=[], version_markers=[], native_libraries=[], dex=[],
                  public_release_approved=False)
    with zipfile.ZipFile(path) as archive, tempfile.TemporaryDirectory() as temp:
        names = archive.namelist()
        if len(names) != len(set(names)): raise ValueError('Duplicate APK entries')
        result['members'] = len(names)
        manifest = []
        for name in sorted(names):
            if name.startswith('/') or '..' in Path(name).parts: raise ValueError('Unsafe APK path')
            if name.endswith('/'): continue
            data = archive.read(name)
            item = dict(path=name, bytes=len(data), sha256=sha(data))
            manifest.append(item)
            if any(word in name.lower() for word in ('license','licence','notice','copyright')):
                result['notices'].append(dict(item, original_base64=base64.b64encode(data).decode()))
            if name.startswith('META-INF/') and name.endswith('.version'):
                result['version_markers'].append(dict(item, value=data.decode('utf-8')))
            if name.endswith('.dex'):
                result['dex'].append(dict(item, descriptor_packages=dex_packages(data)))
            if name.startswith('lib/') and name.endswith('.so'):
                p = Path(temp)/'library.so'; p.write_bytes(data)
                output = subprocess.run(['readelf','--dynamic','--wide',str(p)],check=True,capture_output=True,text=True).stdout
                result['native_libraries'].append(dict(item, needed=re.findall(r'\(NEEDED\).*?\[(.*?)\]',output)))
        result['member_manifest_sha256'] = sha(json.dumps(manifest,sort_keys=True,separators=(',',':')).encode())
    if aapt2:
        result['android_badging'] = subprocess.run([aapt2,'dump','badging',str(path)],check=True,capture_output=True,text=True).stdout
    return result

def main():
    p=argparse.ArgumentParser();p.add_argument('apk',type=Path);p.add_argument('--expected-sha',default=APK_SHA);p.add_argument('--aapt2');p.add_argument('--out',type=Path,required=True);a=p.parse_args()
    report=inspect(a.apk,a.expected_sha,a.aapt2);a.out.write_text(json.dumps(report,indent=2)+'\n')
    print('ANDROID_COMPONENT_REPORT_BEGIN');print(json.dumps(report,sort_keys=True));print('ANDROID_COMPONENT_REPORT_END')
if __name__=='__main__': main()
