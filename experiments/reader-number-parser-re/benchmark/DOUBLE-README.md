# Double conversion benchmark

This separate benchmark compares RE 0.1.1, the current built RE candidate, and the original FastDoubleParser shaded in Jackson core 2.15.3. It tests String and char-array inputs with eight rotating values in each of three workloads: short ordinary decimals, a mixed corpus, and difficult conversions. The exact fixtures are in `DoubleAlgorithmBenchmark.java`.

The RE 0.1.1 baseline is preserved in `double-baseline-src/`. The runner checks all six files against SHA-256 identities from project source commit `684cd7abea03d2394458a0aebbfb04a5f4f1a4d3`, after reversing only the package relocation used to load both versions. The earlier RE 0.1.0 benchmark retains its own `baseline-src/` directory and `run.py`.

From the module directory, with Python 3.9+ and a JDK (Java 17+ recommended for measurements):

```sh
python build.py --oracle /path/to/jackson-core-2.15.3.jar
python benchmark/run-double.py --oracle /path/to/jackson-core-2.15.3.jar
```

The oracle must match SHA-256 `51fab7aad51ed588482edc507fd542747936c5094d1ab76ed21ddb63b96b610d`. The runner downloads missing JMH dependencies from the URLs in `dependencies.json` and checks every dependency hash. `javac` is used when available; the Java compiler module is a fallback. Build the candidate before benchmarking; it is not rebuilt silently.

The full protocol uses JMH 1.37, average time in ns/op, three one-second warmup iterations, five one-second measurement iterations, two fresh JVM forks, GC allocation profiling, and a fixed 256 MiB heap. The runner explicitly specifies these settings. JMH needs local loopback sockets for its forked processes. Results are saved in `double-results.json`, the complete log in `double-jmh.log`, and VM, source, class, dependency and invocation identities in `double-environment.json`. All 18 combinations, both forks, all measurements and GC allocation results must be present; a failed fork, partial result or changed candidate causes failure.

For tuning only, an optional shorter run uses one fork, two 300 ms warmups and three 300 ms measurements:

```sh
python benchmark/run-double.py --oracle /path/to/jackson-core-2.15.3.jar --pilot
```

Pilot output has the `double-pilot` prefix and must not be presented as the full measurement protocol. Retain confidence errors and raw measurements when reporting either run. These bounded fixtures on one shared host do not establish universal performance or Android performance; there is no timing pass/fail threshold. Original oracle and JMH dependencies are not bundled in the successor runtime JAR.

Both preserved baseline and benchmark harness are compiled with -source8 -target8, matching the candidate bytecode target. Compiler commands and runtime identities are recorded in double-environment.json. A preliminary full run with default-target benchmark classes is retained under double-first-* for transparency; reported final numbers use matched targets. No byte-array, slice, cold-input or device performance is measured.

## Final matched-target measurements (Java21, one shared host)

| Input/workload | RE0.1.1 ns/op | RE0.1.2 ns/op | Original ns/op | RE speed ratio | RE B/op before -> after |
|---|---:|---:|---:|---:|---:|
| characters/short | 25.10 | 19.09 | 12.91 | 1.31x | 106.0 -> 0.0 |
| characters/mixed | 111.89 | 100.01 | 29.41 | 1.12x | 290.0 -> 236.0 |
| characters/hard | 250.90 | 253.50 | 141.08 | 0.99x | 479.0 -> 479.0 |
| strings/short | 21.50 | 18.47 | 14.04 | 1.16x | 57.0 -> 0.0 |
| strings/mixed | 102.85 | 96.82 | 42.49 | 1.06x | 232.0 -> 203.0 |
| strings/hard | 232.52 | 252.08 | 144.47 | 0.92x | 415.0 -> 415.0 |

Errors and all raw fork samples are retained in double-results.json. Ratios compare means, not guaranteed improvements. Mixed and difficult fallback timing varies and may regress; the original remains faster in these workloads. The measured allocation reduction applies only to admitted cases. Eight reused values, trained branches/hot caches, fixed run order, two forks, one shared x86_64 Java21 host and no byte[]/slice/device benchmarks limit generalization. No global performance claim or timing CI gate.
