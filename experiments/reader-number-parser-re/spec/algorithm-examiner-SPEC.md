# ReaderNumberParserRE0.1.2 algorithm evidence

- **Run:** `a3ec41fe68ac`
- **Generated:** 2026-12-07 19:20
- **Evidence rows:** 9 (CONFIRMED 6 / INFERRED 1 / GAP 2)

---

## CONFIRMED

### actual_ci_checks (1)

- `RE0.1.2` — {"run": 47898733442, "project_run": 47898733373, "source_commit": "bd2c327a82dcd45501557d2a56457f88f75f8a02", "java": [8, 17, 21], "conclusion": "success"}  
  *lähde: GitHub actual job logs · verification*

### local_verification (1)

- `RE0.1.2` — {"independent": 1021, "compatibility": 474093, "additional_double_assertions": 185427, "additional_double_cases": 20572, "failures": 0}  
  *lähde: Examiner0.1.0 + source/test evidence · algorithm-review*

### measured_double_results (1)

- `RE0.1.2` — {"characters/short": {"baseline": {"ns_per_op": 25.102583605024137, "jmh_error_ns": 0.527044295877356, "bytes_per_op": 106.0001734165484}, "optimized": {"ns_per_op": 19.09341784343956, "jmh_error_ns": 1.36061872238335, "bytes_per_op": 0.00013060424498895088}, "original": {"ns_per_op": 12.90519985992…  
  *lähde: JMH1.37 · verification*

### observed_paths (1)

- `original algorithm` — ["exact-operand Clinger shortcut", "cached power mantissas and full multiplication", "ambiguity/range fallback", "truncated interval agreement"]  
  *lähde: Examiner0.1.0 + source/test evidence · algorithm-review*

### preserved (1)

- `original notices` — {"files": 7, "manifest": "notices/provenance.json", "apk_mit_apache_discrepancy": "unresolved"}  
  *lähde: Examiner0.1.0 + source/test evidence · algorithm-review*

### source_identity (1)

- `FastDoubleParser0.9.0` — {"sha256": "6ef08b4bf069d4f3ed7e05c9d34b2201741217d420b498a96e2f94b41e314583", "pom_commit": "80e6c424ef876f31f07d3ce12c68ecd5294fe004"}  
  *lähde: Examiner0.1.0 + source/test evidence · algorithm-review*

## INFERRED

### correctly_rounded_subset (1)

- `RE0.1.2` — {"max_significand": 9007199254740992, "exponent_range": [-22, 22], "one_strict_operation": true}  
  *lähde: Examiner0.1.0 + source/test evidence · algorithm-review*

## Open questions (GAP)

- [ ] `RE0.1.2`: android_apk_integration
- [ ] `RE0.1.2`: exhaustive_scanner_proof_and_universal_speedup
