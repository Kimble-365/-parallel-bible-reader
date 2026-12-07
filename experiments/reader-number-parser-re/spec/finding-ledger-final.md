# Examiner finding ledger

| Finding | Confidence | Evidence | Search boundary |
|---|---|---|---|
| Exact reference is Jackson2.15.3 shaded facade family | CONFIRMED | fingerprint, API text, SHA in provenance | this JAR; no all-version claim |
|30 static parsing overloads | CONFIRMED | api-signatures.txt, differential test surface assertion | four public parser facades |
|IEEE result/BD scale compatibility | CONFIRMED | final-build-test-log.txt | deterministic curated/random/boundary corpus only |
|Unsafe original malformed radix16 acceptance | CONFIRMED | hex-invalid-character-probe.txt, hex-byte-domain.txt | observed corpus/256-byte single-position sweep; no source algorithm reconstruction claim |
|RE deliberately rejects malformed hexadecimal syntax | CONFIRMED | IndependentTest and differential strict-difference count | explicit semantic improvement; not full malformed-input equivalence |
|CharSequence fallback end-index quirk | CONFIRMED | differential failures and repaired regression | tested non10/non16 radices and slices |
|Exponent limit regression fixed | CONFIRMED | first/final differential traces, IndependentTest | observed int-magnitude boundary |
|No original runtime dependency | CONFIRMED | independent tests without oracle; built class constant-pool check | built successor classes, standard JVM run |
|Original notices retained | CONFIRMED | provenance manifest and JAR byte/hash verification | seven immutable original texts plus project MIT licence |
|Identical speed/allocation | GAP | not measured | no performance claim |
|Android packaging/device behavior | GAP | not executed | no APK integration claim |

Implementation interpretation: a new Java standard-library compatibility facade, not copied FastDoubleParser code and not a claim that reverse engineering removes upstream rights.

Cross-JDK addition (CONFIRMED): run47892204056 Java8/17 failed with8 exact valid mixed-case hex reference rejections; Java21 succeeded. The two numeric values were independently asserted; corpus and difference classifier now pin those exact cases. Superseding matrix result is recorded in the final project report. No original runtime code changed.
