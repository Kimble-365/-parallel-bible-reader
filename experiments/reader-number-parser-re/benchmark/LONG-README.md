# Long-significand double benchmark

This benchmark compares four implementations with identical input rotation and dispatch:

| Parameter | Implementation | Preserved project source |
|---|---|---|
| `baseline` | ReaderNumberParserRE 0.1.1 | `684cd7abea03d2394458a0aebbfb04a5f4f1a4d3` |
| `previous` | ReaderNumberParserRE 0.1.2 | `bd2c327a82dcd45501557d2a56457f88f75f8a02` |
| `optimized` | Current built candidate | Exact class-file hashes recorded per run |
| `original` | FastDoubleParser shaded in Jackson core 2.15.3 | Exact oracle JAR SHA-256 checked per run |

The runner checks all six baseline and seven previous-version source files against canonical SHA-256 hashes, after reversing only their package relocation. `double-baseline-src/` and `previous-baseline-src/` allow the versions to coexist. Main sources are not changed by the runner. Both preserved versions and the benchmark harness are compiled with Java 8 source/target settings, matching the candidate module's class-file target.

Each of five workloads contains eight rotating fixtures, tested separately as String and char-array inputs. `short`, `mixed` and `hard` preserve the fixtures from `DoubleAlgorithmBenchmark.java`. `long` adds 20–80 significant digits with finite results. `thousand` adds 1,000-digit mantissas with compensating exponents: ordinary values, an exact midpoint and its greater neighbour, near-normal and subnormal values, a near-maximum finite result, and overflow. The exact fixtures and their construction are in `LongNumberBenchmark.java`; they are not generated during timed operations. Trial setup compares each selected implementation's String and char-array results with the JDK's raw double bits before measurement begins. This fixture check supplements the module's separate correctness tests.

With Python 3.9+ and a JDK (Java 17+ recommended for measurements), run from the module directory:

```sh
python build.py --oracle /path/to/jackson-core-2.15.3.jar
python benchmark/run-long.py --oracle /path/to/jackson-core-2.15.3.jar
```

The full run has 40 combinations: four implementations × five workloads × two input shapes. It uses JMH 1.37, one thread, average time in ns/op, three one-second warmup iterations, five one-second measurement iterations, two fresh JVM forks, GC allocation profiling and a fixed 256 MiB heap. The runner explicitly specifies these settings. It validates every expected combination, both timing and allocation samples from each fork, iteration counts/durations, finite metrics, JMH version and heap settings. Failed forks, missing results or changed candidate classes cause failure. Full output is `long-results.json`, `long-jmh.log` and `long-environment.json`; the latter records JVM/platform, both source baselines, candidate class hashes, dependencies and compiler/measurement commands.

The oracle must match SHA-256 `51fab7aad51ed588482edc507fd542747936c5094d1ab76ed21ddb63b96b610d`. Missing JMH dependencies are downloaded from the URLs in `dependencies.json` and checked against their pinned hashes. The oracle and benchmark dependencies are not bundled in the successor runtime JAR. Standard JMH forks need local loopback sockets.

A shorter tuning run uses one fork, two 300 ms warmups and three 300 ms measurements. A selected workload subset can also be measured without changing source:

```sh
python benchmark/run-long.py --oracle /path/to/jackson-core-2.15.3.jar --pilot
python benchmark/run-long.py --oracle /path/to/jackson-core-2.15.3.jar --workloads long,thousand
```

Pilot files use `long-pilot-*`; subset filenames include the canonical selected workload names, for example `long-long-thousand-results.json`. Their environment records the selected workloads and expected result count. A pilot or subset must not be reported as a complete 40-combination run.

Retain raw results and confidence errors when reporting timing. Short and fallback-heavy workloads are included to expose regressions while improving long inputs. There is no timing pass/fail threshold. These repeated eight-value sets train branches and keep data hot; one shared host/run, fixed parameter order, one JDK and only String/char-array input shapes limit generalization. Measurements do not establish universal speedups, Android/ARM performance, byte-array performance or slice performance. Results must be attributed to their actual recorded candidate classes.

## Final measured results (one shared Java21 host)

| Input/workload | RE0.1.1 ns/op | RE0.1.2 ns/op | RE0.1.3 ns/op | Original ns/op | Speed ratio vs0.1.2 | RE0.1.2 ->0.1.3 B/op |
|---|---:|---:|---:|---:|---:|---:|
| characters/short | 25.57 | 17.87 | 17.20 | 12.23 | 1.04x | 0.0 -> 0.0 |
| characters/mixed | 113.35 | 104.56 | 40.79 | 29.71 | 2.56x | 236.0 -> 0.0 |
| characters/hard | 248.26 | 259.41 | 127.44 | 140.17 | 2.04x | 479.0 -> 126.0 |
| characters/long | 331.48 | 323.12 | 122.95 | 114.35 | 2.63x | 738.0 -> 0.0 |
| characters/thousand | 14405.33 | 14446.42 | 3307.73 | 8341.89 | 4.37x | 7420.1 -> 1431.0 |
| strings/short | 21.61 | 18.58 | 19.07 | 14.07 | 0.97x | 0.0 -> 0.0 |
| strings/mixed | 105.07 | 99.68 | 58.70 | 40.00 | 1.70x | 203.0 -> 0.0 |
| strings/hard | 241.08 | 261.48 | 126.27 | 144.64 | 2.07x | 415.0 -> 100.0 |
| strings/long | 323.90 | 314.84 | 161.00 | 97.46 | 1.96x | 638.0 -> 0.0 |
| strings/thousand | 14393.56 | 14458.74 | 4340.75 | 8902.09 | 3.33x | 6372.1 -> 1169.0 |

All confidence errors and raw timing/allocation samples remain in long-results.json. Ratios compare means for these fixtures, not guaranteed universal improvements. Eight reused inputs/workload, trained branches/hot caches, fixed parameter order, two forks, one shared x86_64 Java21 host and String/char[] only limit generalization. Thousand-digit fixtures include two deliberately ambiguous midpoint cases that retain JDK fallback; no claim that every long input avoids allocation. No Android/ARM, byte-array, slice, cold-start or whole-reader speed claim.
