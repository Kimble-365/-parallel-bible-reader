"""Build the standalone RE successor; test oracle is optional and never bundled."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import struct
import subprocess
import zipfile

ROOT=Path(__file__).resolve().parent
ORACLE_SHA='51fab7aad51ed588482edc507fd542747936c5094d1ab76ed21ddb63b96b610d'

def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def run(command):
    p=subprocess.run(command,cwd=ROOT,text=True,capture_output=True)
    if p.stderr: print(p.stderr,end='')
    if p.returncode: raise RuntimeError('Command failed: '+str(command)+'\n'+p.stdout)
    print(p.stdout,end='');return p.stdout

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--oracle',type=Path);args=parser.parse_args()
    if args.oracle and digest(args.oracle)!=ORACLE_SHA: raise ValueError('Reference JAR SHA-256 mismatch')
    run([__import__('sys').executable,'tools/generate_cached_powers.py','--check'])
    manifest=json.loads((ROOT/'notices/provenance.json').read_text())
    for item in manifest['files']:
        if digest(ROOT/item['path'])!=item['sha256']: raise ValueError('Original notice bytes changed: '+item['path'])
    out=ROOT/'build';out.mkdir(exist_ok=True)
    for folder in ('classes','test-classes'):
        shutil.rmtree(out/folder,ignore_errors=True);(out/folder).mkdir()
    javac=[shutil.which('javac')] if shutil.which('javac') else ['java','com.sun.tools.javac.Main']
    run(javac+['-source','8','-target','8','-d',str(out/'classes')]+[str(p) for p in sorted((ROOT/'src/main/java').rglob('*.java'))])
    run(javac+['-source','8','-target','8','-classpath',str(out/'classes'),'-d',str(out/'test-classes')]+[str(p) for p in sorted((ROOT/'src/test/java').rglob('*.java'))])
    import os
    classpath=os.pathsep.join(map(str,[out/'classes',out/'test-classes']))
    independent=run(['java','-cp',classpath,'IndependentTest'])
    arithmetic=run(['java','-Xmx1g','-cp',classpath,'CachedArithmeticTest'])
    version_info=subprocess.run(['java','-version'],capture_output=True,text=True,check=True)
    evidence={'version':'0.1.3','java':version_info.stdout+version_info.stderr,
              'independent':json.loads(independent.strip().splitlines()[-1]),'oracle_sha256':ORACLE_SHA if args.oracle else None,
              'compatibility':None,'double_boundaries':None,'cached_arithmetic':json.loads(arithmetic.strip().splitlines()[-1]),'cached_public':None,'license_files_verified':len(manifest['files']),
              'runtime_dependency':'Java standard library only','apk_dependency_replaced':False}
    if args.oracle:
        comparison=run(['java','-Xmx1g','-cp',classpath+os.pathsep+str(args.oracle.resolve()),'CompatibilityTest'])
        evidence['compatibility']=json.loads(comparison.strip().splitlines()[-1])
        boundaries=run(['java','-Xmx1g','-cp',classpath+os.pathsep+str(args.oracle.resolve()),'DoubleFastPathTest'])
        evidence['double_boundaries']=json.loads(boundaries.strip().splitlines()[-1])
        cached=run(['java','-Xmx1g','-cp',classpath+os.pathsep+str(args.oracle.resolve()),'CachedPowerTest','org.kimble365.reader.re.numbers.DoubleParserRE','org.kimble365.reader.re.numbers.DoubleFast','tryParse','require-long-hits'])
        evidence['cached_public']=json.loads(cached.strip().splitlines()[-1])
    jar=out/'ReaderNumberParserRE-0.1.3.jar'
    with zipfile.ZipFile(jar,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        def add(name,data):
            info=zipfile.ZipInfo(name,(1980,1,1,0,0,0));info.compress_type=zipfile.ZIP_DEFLATED;info.external_attr=0o100644<<16;z.writestr(info,data)
        add('META-INF/MANIFEST.MF',b'Manifest-Version: 1.0\r\nImplementation-Title: ReaderNumberParserRE\r\nImplementation-Version: 0.1.3\r\n\r\n')
        for p in sorted((out/'classes').rglob('*.class')):
            data=p.read_bytes()
            if len(data)<8 or struct.unpack('>H',data[6:8])[0]!=52: raise ValueError('Expected Java8 bytecode: '+str(p))
            if b'com/fasterxml/jackson' in data or b'fastdoubleparser' in data: raise ValueError('Original runtime linkage found')
            add(p.relative_to(out/'classes').as_posix(),data)
        for p in [ROOT/'LICENSE',ROOT/'NOTICE.md',*sorted((ROOT/'notices').rglob('*'))]:
            if p.is_file(): add('META-INF/'+p.relative_to(ROOT).as_posix(),p.read_bytes())
    evidence['jar_sha256']=digest(jar);evidence['jar_bytes']=jar.stat().st_size
    (out/'validation.json').write_text(json.dumps(evidence,indent=2)+'\n')
    print(json.dumps({'jar':str(jar),'sha256':evidence['jar_sha256'],'bytes':evidence['jar_bytes']}))
if __name__=='__main__':main()
