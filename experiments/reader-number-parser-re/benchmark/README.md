# ReaderNumberParserRE 0.1.1 benchmark

Measured locally with JMH1.37 on Java21: 3x1s warmup,5x1s measurement,2 fresh forks per combination,256MiB fixed heap,GC allocation profiler. Eight rotating numeric fixtures; see ParserBenchmark.java. Results are workload/host-specific, not a universal speed or Android claim. The baseline is the preserved0.1.0 code at ac0720bb5581dd4ec636370451b07d082b4ad798 (only package renamed for co-loading); original is the same hash-pinned Jackson2.15.3 shaded oracle. Both baseline core source files were compared against that exact Git commit before the run.

| Workload | RE0.1.0 ns/op | RE0.1.1 ns/op | Original ns/op | RE speedup | RE B/op before → after |
|---|---:|---:|---:|---:|---:|
| decimalChars | 212.02 | 114.69 | 84.85 | 1.85x | 565 → 277 |
| decimalSlice | 213.03 | 90.06 | 97.06 | 2.37x | 565 → 217 |
| decimalString | 208.29 | 83.81 | 92.64 | 2.49x | 565 → 159 |
| doubleString | 144.73 | 104.28 | 42.39 | 1.39x | 350 → 232 |

Allocation decreased for all four workloads. Original FastDoubleParser remains substantially faster for doubleString and is faster for decimalChars. Optimized RE is not globally faster than the original. JMH confidence errors/raw fork measurements are preserved in results.json, with complete log and dependency/VM identities. Timing is not a CI pass/fail threshold. Shared-host load and the bounded fixture mix limit generalization.

These are historical0.1.1 measurements. Reproduce from commit684cd7abea03d2394458a0aebbfb04a5f4f1a4d3 (JDK17+ for benchmark tools); running this harness against currentclasses measures the currentcandidate instead. For0.1.2 use DOUBLE-README.md:

```sh
python build.py --oracle /path/to/jackson-core-2.15.3.jar
python benchmark/run.py --oracle /path/to/jackson-core-2.15.3.jar
```

The runner downloads four hash-pinned JMH/tool dependencies if missing; they are not shipped in the successor JAR or source package. Standard JMH forks require local loopback sockets. No original implementation source or tables are copied. The benchmark baseline is project-owned RE0.1.0 under the project MIT licence.
