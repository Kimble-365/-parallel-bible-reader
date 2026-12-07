# Independent cached-power and long-decimal regression suite

`CachedPowerTest.java` is Java 8 source/API compatible. It contains test generators and no copied parser algorithm or cached-power implementation.

The 28,470 distinct inputs produce 284,700 assertions through the public facade. Eight candidate input forms are checked: whole String, StringBuilder, char[] and byte[], and slices of each with invalid prefix/suffix sentinels. Every value is also checked with the JDK and the original shaded parser from the hash-pinned Jackson-core 2.15.3 JAR.

For 28,130 cases, an exact `BigDecimal` of the decimal source supplies an additional `doubleValue()` oracle. Exact halfway and overflow-boundary probes instead have independently derived raw-bit expectations, including ties-to-even and signed zero. Enormous exponent cases have explicit zero/infinity expectations. Malformed long input must fail. The corpus contains:

- Decimal exponents -400 through 400, including values outside a normal cached-power table range, crossed with signed/unsigned 64-bit boundaries and 19/20-digit significands.
- 19/20/21-digit decimal-point placements and exponent accounting.
- Long significands with all-zero, all-nine and sparse nonzero tails through 1000 discarded digits.
- Exact halfway values and perturbations 80, 400 and 1200 decimal places below their last exact decimal digit, across zero, subnormal/normal boundaries, ordinary finite values and max-finite overflow.
- Deterministic random significands of 19, 20, 21, 32, 64, 100 and 1000 digits.
- Leading-zero exponents up to 1500 characters, integer-overflow exponents, enormous saturated exponents, negative zero and invalid long tails.

Compile and run (replace the candidate class directory as appropriate):

```bash
CANDIDATE_CLASSES=/workspace/parser-table/build/classes
ORACLE_JAR=/tmp/jackson-core-2.15.3.jar
printf '%s  %s\n' 51fab7aad51ed588482edc507fd542747936c5094d1ab76ed21ddb63b96b610d "$ORACLE_JAR" | sha256sum -c -
mkdir -p /workspace/table-tests/classes
javac -source 8 -target 8 -d /workspace/table-tests/classes /workspace/table-tests/CachedPowerTest.java
java -Xmx1g -cp "/workspace/table-tests/classes:$CANDIDATE_CLASSES:$ORACLE_JAR" CachedPowerTest
```

If only the compiler module is available, use `java com.sun.tools.javac.Main` in place of `javac`. On a complete JDK 9 or later installation, `--release 8` is preferable to `-source 8 -target 8` for compile-time API enforcement.

The default facade class is `org.kimble365.reader.re.numbers.DoubleParserRE`. Supply an alternate facade as the first argument if renamed. An optional second argument names a package-private scanner class with `static double tryParse(Object,int,int)`; an optional third argument changes that method name. Reflection then verifies every handled result and counts NaN-sentinel fallback results, failing if either handled or fallback coverage is absent. The JSON includes handled/fallback counts for each corpus group. This hook does not prove which internal conversion stage handled a result. For a cached-power candidate, add `tryParse require-long-hits` after the scanner class; this additionally requires nonzero handled counts for long-significand intervals and random long decimals, plus nonzero ambiguous halfway fallback coverage. The baseline intentionally does not meet that stronger coverage requirement.

Example direct scanner probe:

```bash
java -Xmx1g -cp "/workspace/table-tests/classes:$CANDIDATE_CLASSES:$ORACLE_JAR" CachedPowerTest \
  org.kimble365.reader.re.numbers.DoubleParserRE \
  org.kimble365.reader.re.numbers.DoubleFast
```

Baseline characterization with RE 0.1.2: 28,470 cases / 284,700 assertions / zero failures, 0.85 seconds on this workspace's OpenJDK 21. This is a compatibility check, not a throughput benchmark or proof of a universal speed claim. Candidate results must be recorded separately after the new code is compiled. `baseline-result.json` and `baseline-errors.txt` retain the baseline run.


## Independent arithmetic and table checks

`CachedArithmeticTest.java` reflects the package-private `DecimalBinary` and `CachedPowers` APIs. It checks all generated table entries against an independent exact-rational `BigInteger` specification, unsigned 64-bit high multiplication against full integer products, accepted cached conversions against exact decimal `BigDecimal` values, and full 128-bit product rounding against exact binary rational values represented as `BigDecimal`. Its test expectations do not reproduce the converter's limb arithmetic or rounding algorithm.

```bash
javac -source 8 -target 8 -d /workspace/table-tests/classes /workspace/table-tests/CachedArithmeticTest.java
java -Xmx1g -cp "/workspace/table-tests/classes:$CANDIDATE_CLASSES" CachedArithmeticTest
```

An optional first argument overrides the package prefix `org.kimble365.reader.re.numbers`. The arithmetic test requires both certified results and uncertain converter fallbacks. For `roundedBits`, it tests its documented nonzero normalized-product contract of 64..128 bits; arbitrary smaller products are outside that internal contract.

Executed cached-power candidate results in this workspace:

- Public facade plus scanner coverage gate: 28,470 distinct inputs, 312,848 assertions, zero failures. Scanner handled 28,148 values and conservatively fell back for 322, including 222 deep halfway cases and all 14 overflow-midpoint cases. Both long-significand interval and random-long groups exercise the new path.
- Arithmetic suite: 91,299 assertions, zero failures. This includes 651 table entries, 50,361 unsigned multiplications, 27,219 direct conversions (27,207 certified results / 12 safe fallbacks), and 10,472 product-rounding cases. It covers every product width 64..128, limb shift boundaries and carry into normal/infinity results.

The respective test-body elapsed times were 0.91 s and 0.30 s on OpenJDK 21. These are execution-cost observations, not parser throughput benchmarks. See `candidate-result.json`, `arithmetic-result.json` and the empty corresponding stderr files. The baseline intentionally fails `require-long-hits`, confirming that the gate detects a missing long-number fast path.
