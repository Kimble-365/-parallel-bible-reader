# OmniShell numeric parsing review

Read-only review of Kimble-365/OmniShell commit
`f6e9566c7049eeecc953f6781d89126a082fc170`, titled
`feat: extend Supershell compatibility and add CCRE 0.29`.
Every source file cited here was read at that exact commit through GitHub connectors.
No repository, Git reference, Action, permission or deployment was changed.
This document is a local review artifact, not new execution evidence for OmniShell.

## Result for the Java numeric parser

No faster decimal-to-binary64 conversion algorithm was found to port from the
inspected Supershell implementation. Its C floating-literal path duplicates the
token text and calls the host `strtod` (`c/supershell.c:352–358`); the JSON
floating-number path also allocates a token string and calls `strtod` (line 1292).
The new independently implemented Java cached-power interval path should remain
the numeric fast path. Supershell provides useful testing and portable arithmetic
patterns, with a different semantic target.

Useful verified methods:

- `c/supershell.c:988–1009` implements unsigned 32-bit limbs with 64-bit
  intermediates, explicit carry/borrow, six-limb 192-bit arithmetic, and decimal
  ties-to-even reduction. This is a useful design reference for portable exact
  arithmetic without requiring compiler-specific 128-bit types. Its bit-at-a-time
  division and repeated division by ten are not evidence of faster parsing.
- `python/supershell.py:107–140` rounds exact integer ratios using quotient,
  remainder and quotient parity. When fitting Decimal precision it re-rounds the
  original coefficient at the selected final scale; it does not repeatedly round
  already-rounded candidates. The general one-final-rounding principle supports
  the Java subnormal rounding design, but these Decimal functions are not a
  binary64 parser.
- `tests/Test-Supershell.ps1:262–340` uses immutable raw IEEE patterns, ULP
  neighbors near notation boundaries, deterministic generation and round-trip
  spellings. Independently generated equivalent cases are useful additions to
  numeric compatibility corpora. Its expected output is PowerShell-specific;
  Java raw binary64 expectations must continue to use the intended Java contract.
- The process helper (lines 86–107) uses argument arrays, asynchronously drains
  stdout/stderr, applies a ten-second deadline and kills the process tree on
  timeout. Separate correctness-tool orchestration can use these principles.

## Accuracy and platform boundaries

`SPEC.md:352–385` targets System.Decimal's signed 96-bit coefficient and scale
0–28, including observed 15-digit Double and 7-digit Single mediation.
`c/supershell.c:1023–1052` implements that mediation. It must not replace exact
Java decimal-to-binary64 conversion: its deliberate target precision differs.
Likewise the invariant G15 text projection and JSON notation policy are
PowerShell output contracts, not numeric parsing optimizations.

`SPEC.md:413–415` explicitly states that shortest-roundtrip C formatting depends
on the host `snprintf` and `strtod`; its evidence covers the pinned Windows oracle
and tested Clang/GCC toolchains, not every platform C library.

`oracle.json` identifies PowerShell 7.6.10, .NET 10.0.15, Win32NT and
`FLE Standard Time`, with executable SHA-256
`e94166ed9f376559c1359bafb08bc49e463a494c330f67644ec1d9f1ffeb5ee5`.
The runner checks version, edition, platform and timezone (lines 53–62); that
check does not verify the recorded executable hash. These Windows/.NET-specific
conformance results do not establish Java 8, Android, macOS or iOS compatibility.

## What the evidence establishes

The inspected runner compares outputs and failure codes, compiles C with
`-std=c11 -O2 -Wall -Wextra -Werror`, and launches separate Python/native processes
per fixture. It contains no parser timing, throughput measurement, warm-up or
JMH-equivalent benchmark. Such process startup timings would measure orchestration
as well as parsing. No numeric-parser speedup claim is justified by these files.

`ORACLE-MIGRATION.md` distinguishes the earlier 1,034-case/398-refusal isolated
runtime comparison from the subsequently changed 1,036-case/401-refusal candidate;
it explicitly requires a fresh frozen-source regression for final acceptance.
`integrations/reconstruction-completion.json` records `IN_PROGRESS`,
`completionClaim:false`, and Supershell `PARTIAL`. Its cited execution receipts
are ignored local artifacts rather than readable files at this commit. The
combined commit-status endpoint returned no statuses. This review did not execute
the pinned Windows runtime or establish a new conformance PASS.

## Rights and source identities

No explicit Supershell implementation licence was found in the complete root and
component directory listings, checked manifests or inspected source headers.
`provenance.json` identifies PowerShell's MIT licence for an oracle/public-identity
reference, explicitly with no copied source, and MicrosoftDocs' CC-BY-4.0/MIT
reference material. These are not a licence grant for the independently written
Supershell implementation. Preserve that unresolved distinction; mathematical
principles and independently implemented test strategies do not require copying
the implementation or assigning it an inferred licence.

All paths below are relative to the exact commit above. Identities are Git blob
object IDs, not SHA-256 file digests.

| Path | Git blob object ID |
| --- | --- |
| integrations/supershell/c/supershell.c | 3f1e86a3419340fb375fa5cf5ca44aa188285756 |
| integrations/supershell/python/supershell.py | e9328b6c9616af6dc138d32b3fad27095f8f6eab |
| integrations/supershell/tests/Test-Supershell.ps1 | 3b940772211db7cca24359960502c3e63486a9a0 |
| integrations/supershell/SPEC.md | 8b6410716790f7d719576902d48d31cf6596e7da |
| integrations/supershell/oracle.json | 00edf4351f8dfe023857b70a8bc837bdb7c307d9 |
| integrations/supershell/provenance.json | 9bd9430a7d3cc5c4d31c5e5579cf8c94c5a4cd7d |
| integrations/supershell/ORACLE-MIGRATION.md | 37c52edebd87d094c0c895ac81dc11224be0a65f |
| integrations/reconstruction-completion.json | df5494157bf250757ff08bda4246e3fb0a6a3fdc |

Source URL prefix:
<https://github.com/Kimble-365/OmniShell/blob/f6e9566c7049eeecc953f6781d89126a082fc170/>.

## Applied independently in ReaderNumberParserRE

The fail-closed validation principle also appears in OmniShell's docs/windows-c-compiler-re-plan.md:64-65: Python optimization flags must not disable acceptance checks. ReaderNumberParserRE now uses explicit exceptions for its Java8 class-target check and generated-power invariants. Six end-to-end local fixtures reproduce the historical -O class-version bypass, verify that the strengthened guard rejects it in both modes, and reject a corrupt table in both modes. No OmniShell source was copied; the measured Java implementation and JAR bytes are unchanged. Reproduce with tools/test_validation_guards.py on JDK17/21.

Additional pinned review source: docs/windows-c-compiler-re-plan.md, Git blob505fab75ea413f3d0fd43ea6734b492aead81b89 (explicit validation checks at lines64-65).
