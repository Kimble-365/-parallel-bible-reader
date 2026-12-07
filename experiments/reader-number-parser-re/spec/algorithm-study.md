# Original algorithm study and RE 0.1.2

## Evidence identity

The reference executed by the tests is Jackson-core 2.15.3, SHA-256
`51fab7aad51ed588482edc507fd542747936c5094d1ab76ed21ddb63b96b610d`.
Jackson's release tag resolves to commit
`80e6c424ef876f31f07d3ce12c68ecd5294fe004`; its pom.xml declares
`ch.randelshofer:fastdoubleparser:0.9.0` and the relocation into
`com.fasterxml.jackson.core.io.doubleparser`. The ordinary Jackson sources JAR
does not contain these dependency implementation sources.

The implementation inspected is the Maven Central artifact
<https://repo.maven.apache.org/maven2/ch/randelshofer/fastdoubleparser/0.9.0/fastdoubleparser-0.9.0-sources.jar>,
SHA-256 `6ef08b4bf069d4f3ed7e05c9d34b2201741217d420b498a96e2f94b41e314583`.
The relevant original files and SHA-256 hashes are:

| File in ch/randelshofer/fastdoubleparser | SHA-256 |
|---|---|
| FastDoubleMath.java | 7f704c9c1ebd015061af9ef259da2e6f4e303c3ed84eae618a537a0eace6a552 |
| AbstractJavaFloatingPointBitsFromCharSequence.java | 407b75cdafe786b1e225f8c6d4d4aa3cada884e4d36be870f447e855ff3eccfc |
| JavaDoubleBitsFromCharSequence.java | c0e9d6f724872b549581e480ed97831b6fafe0d66d4c57c412699be4cf83f5db |
| FastDoubleSwar.java | 76823cf9adf4b990ff8aa1da5eaf8cd3e08e85c17bbc5c0173ec333ee26dde5f |

This is source-informed analysis, superseding any assumption that 0.1.2 was
developed without seeing upstream source. Historical 0.1.0/0.1.1 evidence stays
unchanged. No implementation listings or approximate mantissa tables are
redistributed in RE. New code implements a published mathematical principle;
this is not a novel conversion theorem or an independent-team clean-room claim.

## Why the original is fast (CONFIRMED source observations)

1. Type-specific scanners read the original arrays or CharSequence. The common
   path does not first construct a String or arbitrary-precision number.
2. FastDoubleMath.tryDecToDoubleWithFastAlgorithm, around lines820–842, applies
   Clinger's exact-operand shortcut: small integer significand and decimal power
   in [-22,22] need one binary64 operation. It avoids general decimal conversion.
3. Outside that shortcut, cached power mantissas and a full 64-by-64 product
   produce a binary significand. Explicit rounding/ambiguity/range tests guard
   the result. Uncertain cases return a sentinel and use the JDK fallback.
4. For a truncated long significand the parser tries both ends of a containing
   interval. It accepts a fast result only when both give the same double.
5. SWAR helpers process several characters per machine word on applicable
   input paths. Their presence does not mean every decimal overload uses SIMD:
   the inspected CharSequence decimal four-digit loop is commented out.

These are mechanisms visible in source. JMH measures end-to-end parsing and
does not isolate a causal percentage for each mechanism or establish a universal
throughput figure.

## Implemented improvement and rounding argument

The old RE double path always adapted input and delegated conversion. The new
DoubleFast scanner independently implements just the small exact-operand case.
It reads ASCII digits, one optional point and an optional signed exponent
directly from the supplied slice. It consumes all grammar before returning.

Let the decimal be n*10^q. At most16 digits are accumulated, so the intermediate
long cannot overflow. We require 0<=n<=2^53 and -22<=q<=22. Every such integer n
is exactly representable. 10^k is exactly representable for k<=22: after removing
the factor2^k, 5^22=2384185791015625 fits within53 significant bits. 5^23 does not.
The upstream shortcut uses n<2^53. The inclusive endpoint n=2^53 is an intentional, justified extension here because that endpoint is also exact. Therefore the cast and the selected constant introduce no rounding. One strict
binary64 multiplication (q>0) or division (q<0) gives exactly the rounded decimal
value. q=0 needs only the exact cast. Negation is exact; negative zero is explicit.
Accepted nonzero results are normal and finite, avoiding an extra range-rounding
step. Java8 strictfp semantics prevent extended intermediate precision.

Anything unproved by these conditions falls back to the existing JDK path.
The scanner does not truncate digits, replace division by an approximate
reciprocal, or use Math.pow for conversion. The18-character admission limit
bounds wasted scanning before fallback. It is a performance policy only;
longer valid inputs still parse normally through the JDK. An initial32-character
pilot and the selected18-character pilot are retained as exploratory evidence;
only the full final JMH run supports reported timing results.

## Verification and limits

Existing474093 differential comparisons cover30 facade overloads. The additional
DoubleFastPathTest covers20572 cases /185427 assertions, including84 independently
derived expected halfway/neighbour values, raw signed-zero bits, both sides of
2^53, exponent limits, malformed syntax, subnormal/overflow boundaries, slices,
arrays and StringBuilder. The build rejects any changed oracle or original
notice bytes. Tests preserve the already documented intentional hex differences.

The six preserved RE0.1.1 benchmark sources were fetched from immutable commit
684cd7abea03d2394458a0aebbfb04a5f4f1a4d3 and compared byte-for-byte after reversing
only the benchmark package rename. The new runner pins their canonical hashes.

The broader cached-power algorithm has not been reimplemented. The original
remains faster on broad measured double inputs. Android/D8/APK compatibility,
an exhaustive proof of scanner behavior, and universal speed improvements are
GAPs. This module has not replaced any reader dependency.

## Rights

The0.9.0 source JAR's MIT LICENSE hash is
5f7260e2124be5a560d2c5ec1824475f76bb02dcb352b7f4848a1d702948007c;
its NOTICE hash is2ab080dba155f30307a3ad98a6b0ab6526fd1f6745de92436ad54dba8a7940f9.
They match the already preserved upstream MIT text and original APK NOTICE.
The APK's Apache-text FastDoubleParser-LICENSE is a different preserved file.
That packaging discrepancy is still unresolved; source inspection and renaming
do not select a licence or remove obligations. All seven preserved notices and
their existing provenance manifest remain byte-for-byte unchanged.
