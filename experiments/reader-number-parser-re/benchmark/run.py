"""Reproducible local JMH comparison; fetched tools are never bundled in the runtime JAR."""
import argparse,hashlib,json,os,subprocess,urllib.request
from pathlib import Path
b=Path(__file__).resolve().parent
root=b.parent
parser=argparse.ArgumentParser();parser.add_argument('--oracle',type=Path,required=True);args=parser.parse_args()
if hashlib.sha256(args.oracle.read_bytes()).hexdigest()!='51fab7aad51ed588482edc507fd542747936c5094d1ab76ed21ddb63b96b610d':raise ValueError('Oracle hash mismatch')
(b/'deps').mkdir(exist_ok=True)
lock=json.loads((b/'dependencies.json').read_text())
for item in lock:
 p=b/'deps'/item['name']
 if not p.exists():urllib.request.urlretrieve(item['url'],p)
 if hashlib.sha256(p.read_bytes()).hexdigest()!=item['sha256']:raise ValueError('Benchmark tool hash mismatch: '+item['name'])
jars=[b/'deps'/item['name'] for item in lock]+[args.oracle.resolve()]
cp=os.pathsep.join(map(str,jars+[root/'build/classes',b/'classes']))
(b/'classes').mkdir(exist_ok=True)
subprocess.run(['java','com.sun.tools.javac.Main','-cp',cp,'-processorpath',os.pathsep.join(map(str,jars)),'-d',str(b/'classes')]+[str(p) for p in (b/'baseline-src').glob('*.java')]+[str(b/'ParserBenchmark.java')],check=True)
manifest={'dependencies':[{'name':p.name,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in jars], 'java':subprocess.check_output(['java','-version'],stderr=subprocess.STDOUT,text=True),'baseline_commit':'ac0720bb5581dd4ec636370451b07d082b4ad798','method':'JMH1.37 average time,3x1s warmup,5x1s measurements,2 fresh forks,gc profiler,same fixture/host/run; no performance gate'}
(b/'environment.json').write_text(json.dumps(manifest,indent=2)+'\n')
with (b/'jmh.log').open('w') as log:
 subprocess.run(['java','-cp',cp,'org.openjdk.jmh.Main','benchmark.ParserBenchmark','-prof','gc','-rf','json','-rff',str(b/'results.json'),'-jvmArgs','-Xms256m -Xmx256m'],stdout=log,stderr=subprocess.STDOUT,check=True)
result=json.loads((b/'results.json').read_text())
if len(result)!=12:raise ValueError('Incomplete JMH result set; inspect jmh.log')
print('JMH completed: 12 workload/implementation combinations')
