import json,shutil,subprocess,sys,tempfile,zipfile,re
from pathlib import Path
root=Path(__file__).resolve().parents[1];records=[]
old=(root/'tools/fixtures/build-before-guards.py').read_text()
child='''import importlib.util,sys
from pathlib import Path
s=importlib.util.spec_from_file_location('candidate_build',Path('build.py').resolve());m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
original=m.run
def mutate(command):
    result=original(command)
    if '-d' in command and Path(command[command.index('-d')+1]).name=='classes':
        path=next((m.ROOT/'build/classes').rglob('*.class'));data=bytearray(path.read_bytes());data[6:8]=(53).to_bytes(2,'big');path.write_bytes(data)
    return result
m.run=mutate;sys.argv=['build.py'];m.main()
'''
for before in (True,False):
    for optimized in (False,True):
        with tempfile.TemporaryDirectory(prefix='re-class-guard-') as td:
            base=Path(td)/'module'
            shutil.copytree(root,base,ignore=shutil.ignore_patterns('build','benchmark','spec','__pycache__','*.class','*.pyc'))
            if before:(base/'build.py').write_text(old)
            command=[sys.executable]+(['-O'] if optimized else [])+['-c',child]
            r=subprocess.run(command,cwd=base,text=True,capture_output=True)
            row={'guard':'class_major','implementation':'before' if before else 'after','python_optimized':optimized,'exit_code':r.returncode,'error_tail':r.stderr.strip().splitlines()[-1] if r.stderr.strip() else ''}
            if r.returncode==0:
                with zipfile.ZipFile(base/'build/ReaderNumberParserRE-0.1.3.jar') as z:
                    row['packaged_non_java8_class']=any(int.from_bytes(z.read(n)[6:8],'big')!=52 for n in z.namelist() if n.endswith('.class'))
            records.append(row)
            if before and optimized:
                if r.returncode!=0 or not row.get('packaged_non_java8_class'):raise RuntimeError('Original optimized bypass was not reproduced: '+repr(row))
            elif r.returncode==0:raise RuntimeError('Class-version corruption was accepted: '+repr(row))
            if not before and 'Expected Java8 bytecode' not in row['error_tail']:raise RuntimeError('Unexpected failure: '+repr(row))
for optimized in (False,True):
    with tempfile.TemporaryDirectory(prefix='re-power-guard-') as td:
        base=Path(td);(base/'tools').mkdir();shutil.copyfile(root/'tools/generate_cached_powers.py',base/'tools/generate_cached_powers.py')
        target=base/'src/main/java/org/kimble365/reader/re/numbers/CachedPowers.java';target.parent.mkdir(parents=True)
        source=(root/'src/main/java/org/kimble365/reader/re/numbers/CachedPowers.java').read_text()
        target.write_text(re.sub(r'0x[0-9a-f]{16}L','0x0000000000000000L',source,count=1))
        r=subprocess.run([sys.executable]+(['-O'] if optimized else [])+['tools/generate_cached_powers.py','--check'],cwd=base,text=True,capture_output=True)
        if r.returncode==0 or 'differs from exact generated values' not in r.stderr:raise RuntimeError('Corrupt cached table was not rejected')
        records.append({'guard':'cached_table_corruption','python_optimized':optimized,'exit_code':r.returncode,'error_tail':r.stderr.strip().splitlines()[-1]})
result={'fixtures':len(records),'failures':0,'before_bypass_reproduced':True,'after_rejects_in_both_modes':True,'records':records}
(root/'spec/validation-guard-fixtures.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result))
