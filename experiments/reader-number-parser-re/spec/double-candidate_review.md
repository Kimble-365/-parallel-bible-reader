# Independent DoubleFast review

Reviewed candidate source: `/workspace/parser-algo/src/main/java/org/kimble365/reader/re/numbers/DoubleFast.java`

Source SHA-256: `f7124899844c411a1b866619a24c67bec990f38294a8311b292da8c42d61506b`

Compiled class SHA-256: `229562f28de76ab580d2f2ae5d8350dda0816692ad06f30c11ddd6e4f1550a56`. An independent compilation of all current candidate sources with the same Java 8 source/target settings produced byte-for-byte identical `DoubleFast.class`, confirming the tested build contains the current 18-character admission guard. The first review used a 32-character guard; this record and the test result have been refreshed for the final 18-character guard.

No concrete correctness defect was found in the reviewed implementation.

## Exactness

- The inclusive significand limit 9,007,199,254,740,992 is 2^53, an exactly representable double. Every nonnegative integer at or below it is exactly representable. The scanner accumulates at most 16 decimal digits, so its intermediate `long` arithmetic cannot overflow.
- Every table entry 10^q for q in 0..22 is exactly representable. Removing its factor of 2 leaves 5^q, and 5^22 = 2,384,185,791,015,625 needs only 52 significant binary bits. In contrast, 5^23 = 11,920,928,955,078,125 exceeds the double significand's 53-bit capacity; exponent 23 is correctly excluded.
- Casting the accepted significand and loading the selected power introduce no error. Exactly one binary multiplication or division computes the exact decimal input value followed by the required IEEE-754 rounding. Applying a negative sign afterward is exact and preserves the symmetric rounding result.
- `strictfp` applies to `tryParse` under Java 8 semantics. A direct class-file inspection confirms major version 52 and method flags `0x0808`, including `ACC_STRICT`. The reviewed compiled candidate therefore preserves the intended strict floating-point behavior on older VMs. The run described below itself used OpenJDK 21, not Java 8.
- Nonzero accepted inputs lie well within the normal finite double range, so no additional subnormal or overflow rounding operation enters this path. Boundary cases are delegated to the established parser.

## Exponent and grammar safety

- The exponent accumulator stops growing once it reaches at least 1000. Immediately before its last permitted update it is at most 999, so its maximum is 9999. Fractional digit count is at most 16. Applying exponent sign and subtracting the fractional count cannot overflow `int` or turn a saturated exponent into an accepted value in -22..22.
- The entire significand/exponent syntax must be consumed before a zero is returned. Malformed strings such as `0e+`, `0e999x`, multiple dots or signs, and trailing data fall back and are rejected by the established parser. Huge valid zero exponents retain the input sign.
- Unsupported valid syntax, including whitespace, hexadecimal input, suffixes, NaN and infinity, returns the sentinel and takes the established fallback. NaN cannot collide with a successful fast-path conversion because only decimal finite values enter that conversion.
- Public entry points validate bounds before the fast path. Inputs larger than 18 characters and significands larger than 16 digits fall back safely. Leading zeros count toward that digit cap; this limits coverage but does not reduce accuracy.

## Executed independent tests

Command:

```bash
java -Xmx1g -cp /workspace/algo-tests/classes:/workspace/parser-algo/build/classes:/tmp/jackson-core-2.15.3.jar DoubleFastPathTest
```

Result: 20,572 textual cases, 185,427 assertions, zero candidate failures and zero disagreements between the JDK and original shaded Jackson 2.15.3 oracle. There are also 84 signed halfway/neighbour inputs with independently derived expected raw bits, checked against all three implementations. Full output is in `candidate-result.json`; stderr was empty in `candidate-errors.txt`. Bytecode evidence is in `candidate-bytecode.json`.

`spec/algorithm-study.md` accurately describes the checked exact-operand rounding argument and the 18-character policy as a performance guard. The source-informed provenance and the limitation that the broader cached-power algorithm was not reimplemented are explicit. This check does not independently establish its external-source or licence identities.

The corpus verifies compatibility for tested inputs; it is not an exhaustive proof of scanner behavior or a throughput benchmark. This review changed no candidate or repository source.
