# ReaderNumberParserRE 0.1.3

A separately named, behavior-based Java successor to the four public FastDoubleParser parser facades shaded in Jackson-core 2.15.3. Examiner 0.1.0 was used for fingerprinting, confidence-tagged evidence storage and specification synthesis. The initial facade was behavior-based. For 0.1.2, FastDoubleParser 0.9.0 implementation source was inspected to understand its speed; source code and upstream mantissa tables were not copied. The new exact-range path implements the published Clinger principle. See spec/algorithm-study.md for identities and reasoning. This is not a relabelled upstream build and not an organizational clean-room certification.

## API mapping

| Original shaded class | New class in `org.kimble365.reader.re.numbers` |
|---|---|
| JavaDoubleParser | DoubleParserRE |
| JavaFloatParser | FloatParserRE |
| JavaBigDecimalParser | DecimalParserRE |
| JavaBigIntegerParser | IntegerParserRE |

All 30 public parsing overloads are represented: CharSequence, char[] and byte[]; whole input and offset/length; BigInteger radix overloads. Method names/return types stay parseDouble, parseFloat, parseBigDecimal, parseBigInteger. Renaming requires source-level import/adapter changes; this is **not binary drop-in replacement** for already compiled Jackson classes. The reader's current dependencies and APK remain unchanged.

The runtime depends only on the Java standard library. The implementation uses standard numeric conversion plus newly written grammar/input adaptation. Classes target Java 8 bytecode; CI checks Java 8, 17 and 21. Android/D8/device integration is not claimed. Source/readable notices are bundled; see NOTICE.md and notices/provenance.json.

## Compatibility boundaries

The oracle is the shaded reference actually associated with the APK's Jackson 2.15.3 identity, not every newer/older standalone FastDoubleParser release. Reference JAR SHA-256: `51fab7aad51ed588482edc507fd542747936c5094d1ab76ed21ddb63b96b610d`.

- Differential tests compare IEEE raw double/float bits (signed zero and NaN included), exact BigInteger values, BigDecimal unscaled value **and scale**, and exception classes. Exception message text is not a general compatibility contract; selected stable error messages have independent regression assertions.
- The original radix16 bulk path sometimes accepts malformed input (for example `1234567.` becomes `1234566e` hexadecimal). RE intentionally rejects non-hex input. Those differences are counted separately, never presented as identical behavior. New parser consumers must accept this stricter grammar.
- Java8/17 reference paths reject two valid mixed-case hex regression inputs: `02eDF241E3D` and `C25CCdeF49`. RE returns 201312181821 and 834780655433 respectively. Exact known reference defects are counted separately; arbitrary differences still fail. Java21 reference accepts these values.
- The original CharSequence BigInteger fallback for radices other than10/16 uses length as an end index, unlike char[]/byte[] and the other APIs. RE explicitly preserves that observed quirk. For ordinary offset/length semantics use the array overloads or slice a CharSequence first and use its whole-input overload. It is documented, tested, and not silently 'fixed'.
- BigDecimal exponent magnitudes above Integer.MAX_VALUE are rejected as observed even if a newer JDK would represent the resulting scale. Some original empty-input/invalid-bounds/type-specific exceptions are retained. Extreme memory/size limits, adversarial CharSequence mutation, identical allocations and performance are not established.
- The bounded decimal double fast path described below avoids temporary allocations for accepted inputs. Unsupported inputs use JDK conversion. Performance depends on the workload; the original parser remains faster on the measured broad double workloads. RE has not been substituted into the reader.

Current local Java21 verification: 185427 additional double-boundary assertions over20572 textual cases, plus474093 comparisons across30 overloads; matching results/exceptions and intentional differences are counted separately, with zero unexplained mismatches on the measured Java21 run; 1021 independent checks including concurrency, without the reference JAR. Random seed5391692 is fixed. CI results are recorded in the project progress report rather than assumed here.

## Build and test

Requires Python3 and a JDK (Java8 or newer). A runtime with the jdk.compiler module can also compile through `java com.sun.tools.javac.Main` when no javac launcher is on PATH.

```sh
python build.py
# Builds and runs independent tests without upstream code or network access.

curl -fL https://repo.maven.apache.org/maven2/com/fasterxml/jackson/core/jackson-core/2.15.3/jackson-core-2.15.3.jar -o /tmp/jackson-core-2.15.3.jar
python build.py --oracle /tmp/jackson-core-2.15.3.jar
# Refuses a reference JAR with a different SHA-256.
```

Outputs: build/ReaderNumberParserRE-0.1.3.jar and build/validation.json. Original notice hashes are verified before compilation and the reference JAR is never bundled. Build JAR entries have fixed ZIP timestamps. Compiler/runtime versions can produce different class bytes; no cross-compiler byte-identical claim.

Example:

```java
import org.kimble365.reader.re.numbers.DoubleParserRE;
import org.kimble365.reader.re.numbers.DecimalParserRE;
// 3.0 and BigDecimal with scale4:
double value = DoubleParserRE.parseDouble("0x1.8p1");
java.math.BigDecimal exact = DecimalParserRE.parseBigDecimal("1.2300");
```

Examiner outputs, coverage checklist, finding ledger, probes and specification are under spec/. The original tool is privately owned Kimble-365/E-REVELATION at commit798fe90cdc0a8c680ba7051458c21bad8be31ada; its implementation is not redistributed here. The JSON evidence export can be inspected without access to the tool. A SQLite evidence DB is included in the downloadable work package, not required by the runtime.

## Preserved 0.1.1 allocation optimizations

Valid String inputs reuse the original String (whole input) or substring directly, avoiding StringBuilder/copy chains. BigDecimal's ASCII grammar and exponent bound are validated in one allocation-free pass; conversion still delegates to Java BigDecimal. Syntax errors retain priority over an overflowing exponent. These 0.1.1 changes do not alter floating conversion; 0.1.2 adds the bounded path below. See benchmark/README.md for measured speed/allocation results and limitations. Historical Examiner0.1.0 observations remain under spec/.

## 0.1.2 exact decimal double path

For ASCII decimal inputs up to18 characters, the new scanner reads the supplied String/CharSequence/char[]/byte[] slice directly. At most16 digits are accumulated in a long. When the integer significand is at most2^53 and the effective exponent is between-22 and22, both operands are exactly representable in binary64. One strict IEEE-754 multiplication or division gives the correctly rounded result. Powers10^0..22 are mathematical constants, not copied approximation tables. Signed zero is preserved. The18-character limit is a cost guard, not a syntax limit: longer inputs take the established fallback.

All unsupported cases retain the JDK fallback, including long significands, hexadecimal syntax, type suffixes, whitespace and extreme exponents. No approximate conversion or weakened rounding check is introduced. Java8 strictfp semantics are required and checked on the actual compiled class. New DoubleFastPathTest covers ties-to-even with independently derived expected bits, both sides of2^53 and exponent22, subnormal/overflow boundaries, malformed syntax, all six double overloads and slices. The oracle build runs it automatically. See benchmark/DOUBLE-README.md for the dedicated RE0.1.1/RE0.1.2/original comparison and reproducible commands. The earlier decimal benchmark remains historical0.1.1 evidence.

## 0.1.3 generated cached powers and long decimal intervals

The new table contains651 normalized64-bit power-of-ten intervals for exponents-342..308, generated entirely with exact Python integer arithmetic. These are reusable arithmetic factors, not a database of answers for particular inputs. The build re-generates every value in check mode. New cached-power source is generated locally rather than copied from upstream tables. A64-by64 product produces128 bits using Java8 primitives. Both exact interval endpoints must round to the same binary64 result before the result is accepted; ambiguous conversions retain JDK fallback. Subnormals are rounded once at their final precision, avoiding double rounding.

The scanner keeps19 significant digits from arbitrarily long decimal inputs. It tracks the decimal exponent, discarded digits and whether the discarded tail is zero. Nonzero tails define a containing interval; both certified prefix endpoints must agree. Tail validation processes eight ASCII digits together. The original source is fully validated, including malformed late digits; no unchecked truncation is accepted. Leading zeroes, suffixes, whitespace and exponent cancellation are handled explicitly. The exact-operand short path from0.1.2 remains.

The build always runs CachedArithmeticTest (exact BigInteger/BigDecimal oracles for the table, unsigned products, direct conversion and rounding). With --oracle it also runs CachedPowerTest over long values and every cached exponent, including a gate that fails if the scanner handles no long values or never falls back on ambiguous halfway cases. No timing threshold or universal/device performance claim is made. The dedicated four-version benchmark is documented in benchmark/LONG-README.md; historical0.1.1/0.1.2 results are retained.

Validation guards use explicit exceptions rather than Python assert: class-file target checks and generated-interval invariants remain enforced under python -O. The source-pinned OmniShell review is in spec/omnishell-review.md; no OmniShell implementation code was imported.

To reproduce the compiler-target corruption and cached-table rejection fixtures on JDK17/21, run python tools/test_validation_guards.py. It builds isolated temporary copies, including the retained project-owned pre-fix guard fixture; it never changes the measured main classes. Normal and -O modes must reject the corrupt current build/table; the historical -O bypass is reproduced explicitly. Also run python -O build.py --oracle /path/to/jackson-core-2.15.3.jar.
