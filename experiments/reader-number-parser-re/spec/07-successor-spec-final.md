# ReaderNumberParserRE 0.1.0 specification

Reference: the shaded FastDoubleParser public API in jackson-core 2.15.3,
SHA-256 51fab7aad51ed588482edc507fd542747936c5094d1ab76ed21ddb63b96b610d.
Examiner 0.1.0 source pin: Kimble-365/E-REVELATION at 798fe90cdc0a8c680ba7051458c21bad8be31ada.

New namespace: org.kimble365.reader.re.numbers. New class mapping:
JavaDoubleParser -> DoubleParserRE, JavaFloatParser -> FloatParserRE,
JavaBigDecimalParser -> DecimalParserRE, JavaBigIntegerParser -> IntegerParserRE.
Keep parseDouble/parseFloat/parseBigDecimal/parseBigInteger method names and return types.
The first three have CharSequence/char[]/byte[] whole-input and offset/length overloads.
BigInteger additionally has whole-input radix and offset/length/radix overloads: 30 total.

CONFIRMED from oracle-characterization.txt and oracle-edges.txt:
- Floating syntax accepts Java decimal/hex literals, suffix f/d, signed NaN/Infinity and surrounding ASCII characters <=32; Unicode numeric digits are rejected. Compare raw IEEE bit patterns, not decimal formatting.
- BigDecimal uses ASCII decimal/exponent grammar without whitespace/suffixes, preserving scale. Valid grammatical input with exponent/scale beyond representable limits throws NumberFormatException 'value exceeds limits'; malformed grammar uses 'illegal syntax'.
- BigInteger decimal/hex paths accept ASCII digits only; other radices use platform BigInteger behavior, including Unicode digit handling on char input. Byte values map one-to-one to Latin-1 characters.
- Floating/BigInteger slice bounds fail with IllegalArgumentException. BigDecimal's invalid slice behavior is observed separately and has type-specific index exceptions. BigInteger empty full input also has type-specific index exceptions; zero-length slice of a nonempty source can return zero.
- char[] radix16 with a character >255 can raise ArrayIndexOutOfBoundsException; preserve observed edge behavior and document it.

Implementation constraint: write a new wrapper/grammar compatibility layer over Java standard numeric primitives, no dependency on original library at runtime. Original code is a test oracle only. No speed equivalence, replacement of app dependency, certification for all future library versions, or arbitrary memory-limit equivalence is asserted. Do not copy upstream algorithm tables/implementation code.

## Observed corrections after differential validation

The original eight-hex-digit path accepts some malformed characters; the successor intentionally rejects those inputs, counted separately (2742 of473937 comparisons locally). This is an explicit stricter-grammar difference, not a clone bug hidden by ignoring failures. All valid tested values and other observed contracts have no unexplained mismatches.

For non10/non16 BigInteger CharSequence slice fallback the original passes length as an end index; RE explicitly preserves this bounded legacy quirk. char[] and byte[] follow offset/length. Exception classes are compared generally, while exception-message identity is only asserted in selected dedicated regressions; JDK-derived messages can vary.

## Cross-JDK reference defect ledger

Java8 and17 reference implementations reject two valid mixed-case hexadecimal strings in CharSequence/char[] paths: 02eDF241E3D and C25CCdeF49. The RE implementation accepts their independently checked numeric values201312181821 and834780655433. Java21 reference accepts them. These exact defects are regression-tested and counted separately; arbitrary new divergences still fail. The final corpus contains474093 comparisons and1017 independent assertions; local Java21 has2742 strict malformed-hex differences and no valid-hex differences. Matrix counts can differ because reference paths and float formatting vary by JDK. Exception message text is not compared generally.
