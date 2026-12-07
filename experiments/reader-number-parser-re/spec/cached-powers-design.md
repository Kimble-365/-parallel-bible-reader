# RE0.1.3 cached powers and long decimal conversion

## Constants and number bases

The table holds reusable arithmetic factors, not answers for individual input
strings. Decimal input has value n*10^q. Since10^q=2^q*5^q, powers of2 are absorbed
into a binary exponent and powers of5 determine the remaining significand.
A general prime-number table or factorization of the input is unnecessary.
The implementation uses unsigned binary64-bit limbs because the required result
is binary64 and Java provides efficient integer arithmetic. Eight-character tail
validation reduces scanning work without converting the whole long mantissa into
a different arbitrary-precision number base.

tools/generate_cached_powers.py calculates every entry with exact Python integers.
For each q=-342..308, it finds e=floor(log2(10^q)), E=e-63 and
T=floor(10^q/2^E). No floating-point log or Math.pow is used. It asserts
2^63<=T<2^64 and the exact rational enclosure for every entry. The651 pairs are
stored as a long mantissa and short binary shift. They are regenerated in check
mode before every build. These generated mathematical constants were not copied
from an upstream table. Values are exact for q=0..27; negative exponents and
larger positive exponents carry an explicit interval uncertainty.

## Certified conversion

For unsigned n>0, the full product L=n*T is computed in128 bits with Java8
32-bit partial products. If the cached factor is exact, n*10^q=L*2^E.
Otherwise the true value lies in [L,L+n)*2^E. The inclusive upper endpoint used
by the implementation is deliberately conservative. Both endpoints are rounded
to binary64 using guard, sticky and ties-to-even bits. A result is accepted only
if both round to identical bit patterns. Monotonicity of correctly rounded
positive values proves every point in the enclosure has that same answer.
Disagreement returns a sentinel and retains the JDK parser.

The rounder discards max(bitLength(L)-53,-1074-E) bits in one step. Therefore
subnormal values are rounded directly at their final precision, avoiding a
53-bit intermediate rounding followed by scaling. It explicitly handles limb
shifts64 and128, carries into the smallest normal, significand overflow and
infinity. Its contract is restricted to products from normalized mantissas
(nonzero products have at least64 bits); it is not a public general integer
conversion API.

For q<=-343, even UINT64_MAX*10^q is below half the smallest subnormal and rounds
to zero. For q>=309, even1*10^q overflows. These classified results are returned
only after full input grammar validation. Negative sign is applied after positive
certification, preserving negative zero. Float conversion is unchanged.

## Long input intervals

The scanner retains the first19 significant decimal digits; leading zeroes do
not consume this budget. Every prefix and prefix+1 fits unsigned64 bits.
With f fractional digits, d discarded digits and explicit exponent x, the
adjusted exponent is q=x-f+d. All-zero discarded tails represent the prefix
value exactly. Otherwise the value is strictly between prefix*10^q and
(prefix+1)*10^q. Each endpoint conversion must itself be certified and their
double values must agree before the fast result is returned.

The entire input is still scanned and validated. After the prefix, batches of
eight ASCII digits are checked using range-bit tests and a zero/nonzero summary.
Malformed late characters, repeated points or missing exponent digits are not
accepted by truncation. Whitespace<=U+0020 and Java numeric type suffixes are
handled consistently with the existing parser. Exponent saturation at2^40 is
far beyond cancellation by any int-sized input's fractional/discarded counts;
its last update stays below2^44. Long counters prevent exponent-wrap reentry.
Unsupported syntax, NaN/infinity literals, hexadecimal forms and uncertified
rounding intervals use the established JDK fallback.

## Verification scope

Fresh build verification includes the inherited1021 independent assertions,
474093 reference comparisons over30 overloads and185427 double-boundary assertions.
New CachedArithmeticTest verifies651 entries,50361 unsigned products,27219 direct
conversions and10472 full-product rounding cases against exact BigInteger and
BigDecimal specifications (91299 assertions). CachedPowerTest exercises28470
public/slice inputs and direct scanner coverage (312848 assertions). Its gate
requires long-value fast-path hits and ambiguous-halfway fallbacks; delegating
everything to the JDK cannot satisfy it. Existing intentional hex grammar/value
differences remain explicitly classified. All original notice hashes are checked.

These are bounded executable checks plus a mathematical enclosure argument, not
an exhaustive scanner proof, formal independent-team clean room, or Android/D8
integration claim. Four-version JMH measurement is described in
benchmark/LONG-README.md; report actual results only after its complete validated
run. The source-informed0.9.0 study and original rights/provenance remain under
spec/algorithm-study.md and notices/. The APK licence-packaging discrepancy is
still unresolved. No reader dependency, APK, edition/source archive, user store
or canonical feed is replaced by this standalone module.
