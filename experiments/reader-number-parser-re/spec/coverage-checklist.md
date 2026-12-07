# Examiner question checklist

| Question | Evidence required | Status |
|---|---|---|
| Exact reference identity and container? | SHA-256, Examiner fingerprint | answered |
| Which public parsing APIs? | binary public signatures; 30 overloads | answered |
| Accepted decimal/hex/special syntax? | oracle invocation traces | answered for recorded corpus |
| Floating rounding, signed zero, NaN? | raw IEEE bits in differential tests | answered for measured corpus |
| Slice/null/radix failures? | exception observations for each input shape | answered for recorded cases; differential recorded |
| BigDecimal scale and BigInteger radices? | value/scale comparisons | answered for measured corpus |
| Replacement functional equivalence? | all mapped overloads, adversarial/random corpus | answered for measured corpus |
| Exact speed/allocation equivalence? | benchmarks | gap; no claim |
| Android integration/device behavior? | packaged application tests | out of scope; standalone successor only |
| Original notices retained? | original-byte SHA verification | answered for measured corpus |

No original parsing algorithm source or decompiler implementation listing is used to write the successor. This is a behavior-based implementation, not a claim of organizational clean-room certification.
