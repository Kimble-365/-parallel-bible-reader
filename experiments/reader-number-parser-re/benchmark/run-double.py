"""Hash-pinned JMH comparison of RE 0.1.1, the candidate and the original oracle."""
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
# SHA-256 of exact repository sources at BASELINE_COMMIT, before package relocation.
BASELINE_SHA = {
    'DecimalParserRE.java': 'cd6e50f7c0f447a841f1f54c04c384830ef518928fb101f1e985d4be8552d2b1',
    'DoubleParserRE.java': 'c47b99257c2848b6dced24ebc3dfdbe40e568d0821f128c24394f6e4ab2c3b6e',
    'FloatParserRE.java': '3cdd9c184854db9291f4c521d5e523ebba0ceab66c3d8ac82d87407620579066',
    'Inputs.java': 'ac0a720db93b8199e70b22290c5caaff24df4cfd1d7da488431711edade6462f',
    'IntegerParserRE.java': '41bbec4744c0af072e9a70881210f718e5a138a9966607ccc850deea6c29f6a0',
    'Numbers.java': '144a228db64edf4fc28da0c82f0f8d0f9101646a0601b3442ed296c6fcb5c8c6',
}


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verify_baseline():
    paths = sorted((B / 'double-baseline-src').glob('*.java'))
    if {p.name for p in paths} != set(BASELINE_SHA):
        raise ValueError('Expected exactly six preserved RE 0.1.1 baseline sources')
    for path in paths:
        data = path.read_bytes()
        relocated = b'package benchmark.baseline;'
        if data.count(relocated) != 1:
            raise ValueError('Invalid baseline package relocation: ' + path.name)
        original = data.replace(relocated, b'package org.kimble365.reader.re.numbers;', 1)
        if hashlib.sha256(original).hexdigest() != BASELINE_SHA[path.name]:
            raise ValueError('RE 0.1.1 baseline source hash mismatch: ' + path.name)
    return paths


def validate_results(path, pilot):
    rows = json.loads(path.read_text())
    expected = set(itertools.product(('characters', 'strings'),
                                    ('baseline', 'optimized', 'original'),
                                    ('short', 'mixed', 'hard')))
    observed = set()
    for row in rows:
        key = (row['benchmark'].removeprefix('benchmark.DoubleAlgorithmBenchmark.'),
               row['params']['implementation'], row['params']['workload'])
        if key in observed or key not in expected:
            raise ValueError('Unexpected/duplicate JMH combination: ' + str(key))
        observed.add(key)
        forks, warmups, measurements = (1, 2, 3) if pilot else (2, 3, 5)
        if (row['forks'], row['warmupIterations'], row['measurementIterations']) != (forks, warmups, measurements):
            raise ValueError('JMH settings differ from requested run: ' + str(key))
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
    if observed != expected:
        raise ValueError('Incomplete JMH result set; missing: ' + str(sorted(expected - observed)))
    return len(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--oracle', type=Path, required=True, help='Exact Jackson core 2.15.3 JAR; checked by SHA-256')
    parser.add_argument('--pilot', action='store_true', help='Short exploratory run; not the full measurement protocol')
    args = parser.parse_args()
    if digest(args.oracle) != ORACLE_SHA:
        raise ValueError('Reference JAR SHA-256 mismatch')
    baseline = verify_baseline()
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
    classes = B / 'double-classes'
    shutil.rmtree(classes, ignore_errors=True)
    classes.mkdir()
    cp = os.pathsep.join(map(str, jars + [ROOT / 'build/classes', classes]))
    compiler = [shutil.which('javac')] if shutil.which('javac') else ['java', 'com.sun.tools.javac.Main']
    compile_args = compiler + ['-source', '8', '-target', '8', '-cp', cp, '-processorpath', os.pathsep.join(map(str, jars)),
                               '-d', str(classes)] + list(map(str, baseline)) + [str(B / 'DoubleAlgorithmBenchmark.java')]
    subprocess.run(compile_args, check=True)
    prefix = 'double-pilot' if args.pilot else 'double'
    results = B / (prefix + ('-results.json' if not args.pilot else '.json'))
    logfile = B / (prefix + ('-jmh.log' if not args.pilot else '.log'))
    results.unlink(missing_ok=True)
    forks, warmups, measurements, duration = (1, 2, 3, '300ms') if args.pilot else (2, 3, 5, '1s')
    command = ['java', '-cp', cp, 'org.openjdk.jmh.Main', 'benchmark.DoubleAlgorithmBenchmark',
               '-foe', 'true', '-bm', 'avgt', '-tu', 'ns', '-f', str(forks), '-wi', str(warmups),
               '-i', str(measurements), '-w', duration, '-r', duration, '-prof', 'gc',
               '-rf', 'json', '-rff', str(results), '-jvmArgs', '-Xms256m -Xmx256m']
    environment = {
        'java': subprocess.check_output(['java', '-version'], stderr=subprocess.STDOUT, text=True),
        'platform': platform.platform(), 'machine': platform.machine(), 'processor': platform.processor(),
        'baseline_version': '0.1.1', 'baseline_commit': BASELINE_COMMIT,
        'baseline_canonical_source_sha256': BASELINE_SHA,
        'candidate_class_sha256': candidate_hashes,
        'benchmark_source_sha256': digest(B / 'DoubleAlgorithmBenchmark.java'),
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
    count = validate_results(results, args.pilot)
    if candidate_hashes != {p.relative_to(ROOT).as_posix(): digest(p) for p in sorted((ROOT / 'build/classes').rglob('*.class'))}:
        raise ValueError('Candidate class files changed during the benchmark')
    environment.update({'validated_combinations': count, 'results_sha256': digest(results), 'log_sha256': digest(logfile)})
    environment_path.write_text(json.dumps(environment, indent=2) + '\n')
    print('Double JMH completed and validated: 18 workload/implementation/input combinations' + (' (pilot)' if args.pilot else ''))


if __name__ == '__main__':
    main()
