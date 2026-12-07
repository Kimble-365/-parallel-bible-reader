"""Hash-pinned JMH comparison of RE 0.1.1, RE 0.1.2, the candidate and original."""
import argparse
import hashlib
import itertools
import json
import math
import os
import platform
from pathlib import Path
import shutil
import subprocess
import urllib.request

B = Path(__file__).resolve().parent
ROOT = B.parent
ORACLE_SHA = '51fab7aad51ed588482edc507fd542747936c5094d1ab76ed21ddb63b96b610d'
BASELINE_COMMIT = '684cd7abea03d2394458a0aebbfb04a5f4f1a4d3'
PREVIOUS_COMMIT = 'bd2c327a82dcd45501557d2a56457f88f75f8a02'
WORKLOADS = ('short', 'mixed', 'hard', 'long', 'thousand')
# SHA-256 of exact repository sources at BASELINE_COMMIT, before package relocation.
BASELINE_SHA = {
    'DecimalParserRE.java': 'cd6e50f7c0f447a841f1f54c04c384830ef518928fb101f1e985d4be8552d2b1',
    'DoubleParserRE.java': 'c47b99257c2848b6dced24ebc3dfdbe40e568d0821f128c24394f6e4ab2c3b6e',
    'FloatParserRE.java': '3cdd9c184854db9291f4c521d5e523ebba0ceab66c3d8ac82d87407620579066',
    'Inputs.java': 'ac0a720db93b8199e70b22290c5caaff24df4cfd1d7da488431711edade6462f',
    'IntegerParserRE.java': '41bbec4744c0af072e9a70881210f718e5a138a9966607ccc850deea6c29f6a0',
    'Numbers.java': '144a228db64edf4fc28da0c82f0f8d0f9101646a0601b3442ed296c6fcb5c8c6',
}
PREVIOUS_SHA = dict(BASELINE_SHA, **{
    'DoubleFast.java': 'f7124899844c411a1b866619a24c67bec990f38294a8311b292da8c42d61506b',
    'Numbers.java': '60cb5d45de17741e2d03c59b083ec6c222a5c42a545d33b931149ab00c4c69c9',
})


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verify_sources(folder, namespace, expected):
    paths = sorted((B / folder).glob('*.java'))
    if {p.name for p in paths} != set(expected):
        raise ValueError('Preserved baseline file set differs: ' + folder)
    for path in paths:
        data = path.read_bytes()
        relocated = ('package ' + namespace + ';').encode('ascii')
        if data.count(relocated) != 1:
            raise ValueError('Invalid baseline package relocation: ' + str(path))
        original = data.replace(relocated, b'package org.kimble365.reader.re.numbers;', 1)
        if hashlib.sha256(original).hexdigest() != expected[path.name]:
            raise ValueError('Preserved baseline source hash mismatch: ' + str(path))
    return paths


def validate_results(path, pilot, workloads=WORKLOADS):
    rows = json.loads(path.read_text())
    expected = set(itertools.product(('characters', 'strings'),
                                    ('baseline', 'previous', 'optimized', 'original'),
                                    workloads))
    observed = set()
    for row in rows:
        key = (row['benchmark'].removeprefix('benchmark.LongNumberBenchmark.'),
               row['params']['implementation'], row['params']['workload'])
        if key in observed or key not in expected:
            raise ValueError('Unexpected/duplicate JMH combination: ' + str(key))
        observed.add(key)
        forks, warmups, measurements = (1, 2, 3) if pilot else (2, 3, 5)
        if (row['forks'], row['warmupIterations'], row['measurementIterations']) != (forks, warmups, measurements):
            raise ValueError('JMH settings differ from requested run: ' + str(key))
        duration = '300 ms' if pilot else '1 s'
        if row['threads'] != 1 or row['warmupTime'] != duration or row['measurementTime'] != duration:
            raise ValueError('JMH duration/thread settings differ: ' + str(key))
        if row['jmhVersion'] != '1.37' or row['jvmArgs'] != ['-Xms256m', '-Xmx256m']:
            raise ValueError('JMH version/heap settings differ: ' + str(key))
        metric = row['primaryMetric']
        if row['mode'] != 'avgt' or metric['scoreUnit'] != 'ns/op' or not math.isfinite(metric['score']) or metric['score'] <= 0:
            raise ValueError('Invalid JMH timing: ' + str(key))
        samples = metric['rawData']
        if len(samples) != forks or any(len(fork) != measurements for fork in samples):
            raise ValueError('Missing fork/measurement samples: ' + str(key))
        if any(not math.isfinite(value) or value <= 0 for fork in samples for value in fork):
            raise ValueError('Invalid raw JMH sample: ' + str(key))
        allocation = row['secondaryMetrics']['gc.alloc.rate.norm']
        if allocation['scoreUnit'] != 'B/op' or not math.isfinite(allocation['score']) or allocation['score'] < 0:
            raise ValueError('Missing/invalid GC allocation measurement: ' + str(key))
        gc_samples = allocation['rawData']
        if len(gc_samples) != forks or any(len(fork) != measurements for fork in gc_samples):
            raise ValueError('Missing allocation fork/measurement samples: ' + str(key))
        if any(not math.isfinite(value) or value < 0 for fork in gc_samples for value in fork):
            raise ValueError('Invalid raw allocation sample: ' + str(key))
    if observed != expected:
        raise ValueError('Incomplete JMH result set; missing: ' + str(sorted(expected - observed)))
    return len(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--oracle', type=Path, required=True, help='Exact Jackson core 2.15.3 JAR; checked by SHA-256')
    parser.add_argument('--pilot', action='store_true', help='Short exploratory run; not the full measurement protocol')
    parser.add_argument('--workloads', default=','.join(WORKLOADS),
                        help='Comma-separated subset: short,mixed,hard,long,thousand (default: all five)')
    args = parser.parse_args()
    selected = args.workloads.split(',')
    if not selected or len(selected) != len(set(selected)) or any(x not in WORKLOADS for x in selected):
        parser.error('--workloads must list unique supported names separated by commas')
    workloads = tuple(x for x in WORKLOADS if x in selected)
    if digest(args.oracle) != ORACLE_SHA:
        raise ValueError('Reference JAR SHA-256 mismatch')
    baseline = verify_sources('double-baseline-src', 'benchmark.baseline', BASELINE_SHA)
    previous = verify_sources('previous-baseline-src', 'benchmark.previous', PREVIOUS_SHA)
    candidate = sorted((ROOT / 'build/classes').rglob('*.class'))
    if not candidate:
        raise ValueError('Build candidate first: python build.py --oracle /path/to/jackson-core-2.15.3.jar')
    candidate_hashes = {p.relative_to(ROOT).as_posix(): digest(p) for p in candidate}
    (B / 'deps').mkdir(exist_ok=True)
    lock = json.loads((B / 'dependencies.json').read_text())
    jars = []
    for item in lock:
        path = B / 'deps' / item['name']
        if not path.exists():
            urllib.request.urlretrieve(item['url'], path)
        if digest(path) != item['sha256']:
            raise ValueError('Benchmark tool SHA-256 mismatch: ' + item['name'])
        jars.append(path)
    jars.append(args.oracle.resolve())
    classes = B / 'long-classes'
    shutil.rmtree(classes, ignore_errors=True)
    classes.mkdir()
    cp = os.pathsep.join(map(str, jars + [ROOT / 'build/classes', classes]))
    compiler = [shutil.which('javac')] if shutil.which('javac') else ['java', 'com.sun.tools.javac.Main']
    compile_args = compiler + ['-source', '8', '-target', '8', '-cp', cp, '-processorpath', os.pathsep.join(map(str, jars)),
                               '-d', str(classes)] + list(map(str, baseline + previous)) + [str(B / 'LongNumberBenchmark.java')]
    subprocess.run(compile_args, check=True)
    prefix = 'long' + ('-' + '-'.join(workloads) if workloads != WORKLOADS else '') + ('-pilot' if args.pilot else '')
    results = B / (prefix + '-results.json')
    logfile = B / (prefix + '-jmh.log')
    results.unlink(missing_ok=True)
    forks, warmups, measurements, duration = (1, 2, 3, '300ms') if args.pilot else (2, 3, 5, '1s')
    command = ['java', '-cp', cp, 'org.openjdk.jmh.Main', 'benchmark.LongNumberBenchmark',
               '-p', 'workload=' + ','.join(workloads), '-t', '1',
               '-foe', 'true', '-bm', 'avgt', '-tu', 'ns', '-f', str(forks), '-wi', str(warmups),
               '-i', str(measurements), '-w', duration, '-r', duration, '-prof', 'gc',
               '-rf', 'json', '-rff', str(results), '-jvmArgs', '-Xms256m -Xmx256m']
    environment = {
        'java': subprocess.check_output(['java', '-version'], stderr=subprocess.STDOUT, text=True),
        'platform': platform.platform(), 'machine': platform.machine(), 'processor': platform.processor(),
        'baseline_version': '0.1.1', 'baseline_commit': BASELINE_COMMIT,
        'baseline_canonical_source_sha256': BASELINE_SHA,
        'previous_version': '0.1.2', 'previous_commit': PREVIOUS_COMMIT,
        'previous_canonical_source_sha256': PREVIOUS_SHA,
        'workloads': workloads, 'expected_combinations': 8 * len(workloads),
        'logical_cpu_count': os.cpu_count(),
        'candidate_class_sha256': candidate_hashes,
        'benchmark_source_sha256': digest(B / 'LongNumberBenchmark.java'),
        'runner_sha256': digest(Path(__file__)),
        'dependencies': [{'name': p.name, 'sha256': digest(p)} for p in jars],
        'compile_command': compile_args, 'command': command, 'pilot': args.pilot,
        'method': 'JMH 1.37 average time; rotating 8-value fixtures; same host/run; GC profiler; fixed 256MiB heap; no performance gate',
    }
    environment_path = B / (prefix + '-environment.json')
    environment_path.write_text(json.dumps(environment, indent=2) + '\n')
    with logfile.open('w') as log:
        subprocess.run(command, stdout=log, stderr=subprocess.STDOUT, check=True)
    logtext = logfile.read_text(errors='replace')
    if '<forked VM failed' in logtext or '<failure>' in logtext:
        raise ValueError('JMH fork failed; inspect ' + str(logfile))
    count = validate_results(results, args.pilot, workloads)
    if candidate_hashes != {p.relative_to(ROOT).as_posix(): digest(p) for p in sorted((ROOT / 'build/classes').rglob('*.class'))}:
        raise ValueError('Candidate class files changed during the benchmark')
    environment.update({'validated_combinations': count, 'results_sha256': digest(results), 'log_sha256': digest(logfile)})
    environment_path.write_text(json.dumps(environment, indent=2) + '\n')
    print('Long-number JMH completed and validated: ' + str(count) + ' workload/implementation/input combinations' + (' (pilot)' if args.pilot else ''))


if __name__ == '__main__':
    main()
