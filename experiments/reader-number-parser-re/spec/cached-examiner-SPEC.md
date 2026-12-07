# ReaderNumberParserRE0.1.3 cached-power evidence

- **Run:** `f2c4ee3af8b6`
- **Generated:** 2026-12-07 20:03
- **Evidence rows:** 15 (CONFIRMED 11 / INFERRED 2 / GAP 2)

---

## CONFIRMED

### actual_local_runtime_matrix (2)

- `RE0.1.3` — {"versions": [8, 17, 21], "assertions_each": 1064688, "jar_sha256": "a3c613c7294a390a5b46261f4c645884d490b67eb7eb5351ca519e9e310a0a28", "failures": 0}  
  *lähde: Actual pinned JREs8/17 and installedJDK21 · verification*
- `RE0.1.3` — {"versions": [8, 17, 21], "assertions_each": 1064688, "jar_sha256": "a3c613c7294a390a5b46261f4c645884d490b67eb7eb5351ca519e9e310a0a28", "failures": 0}  
  *lähde: Actual pinned JREs8/17 and installedJDK21 · verification*

### generated_exact_intervals (1)

- `cached powers` — {"entries": 651, "q_range": [-342, 308], "width_bits": 64, "exact_exponents": [0, 27], "arithmetic": "Python exact integers; floor, remainder and enclosure asserted for every entry", "java_source_sha256": "573b4aff0773fb5f3f14659a21b82417e98f10681254dffd710ede78431e3d84"}  
  *lähde: Examiner0.1.0 + source/test evidence · cached-power-review*

### github_ci_observation (2)

- `RE0.1.3` — {"source_commit": "909580ec063a02b37fa7b617f0eeaddbbe20fb1a", "run_id": 47903900750, "all_passed": true, "jobs": [{"java": 8, "job_id": 146923580698, "source_commit": "909580ec063a02b37fa7b617f0eeaddbbe20fb1a", "conclusion": "success", "results": [{"entries": 651, "q_range": [-342, 308], "width_bits…  
  *lähde: GitHub API · verification*
- `RE0.1.3` — {"source_commit": "909580ec063a02b37fa7b617f0eeaddbbe20fb1a", "run_id": 47903900750, "all_passed": true, "jobs": [{"java": 8, "job_id": 146923580698, "source_commit": "909580ec063a02b37fa7b617f0eeaddbbe20fb1a", "conclusion": "success", "results": [{"entries": 651, "q_range": [-342, 308], "width_bits…  
  *lähde: GitHub API · verification*

### local_verification (1)

- `RE0.1.3` — {"independent": 1021, "arithmetic": 91299, "compatibility": 474093, "boundary": 185427, "cached_public": 312848, "failures": 0}  
  *lähde: Examiner0.1.0 + source/test evidence · cached-power-review*

### measured_results (2)

- `RE0.1.3` — {"characters/short": {"baseline": {"ns_per_op": 25.57279624743801, "jmh_error_ns": 1.6192548084341254, "bytes_per_op": 106.00017665214796}, "previous": {"ns_per_op": 17.866135358397354, "jmh_error_ns": 0.36444612162272866, "bytes_per_op": 0.00012285008109219487}, "optimized": {"ns_per_op": 17.203782…  
  *lähde: JMH1.37 · verification*
- `RE0.1.3` — {"characters/short": {"baseline": {"ns_per_op": 25.57279624743801, "jmh_error_ns": 1.6192548084341254, "bytes_per_op": 106.00017665214796}, "previous": {"ns_per_op": 17.866135358397354, "jmh_error_ns": 0.36444612162272866, "bytes_per_op": 0.00012285008109219487}, "optimized": {"ns_per_op": 17.203782…  
  *lähde: JMH1.37 · verification*

### measured_scanner_coverage (1)

- `RE0.1.3` — {"cases": 28470, "direct_hits": 28148, "fallbacks": 322, "deep_halfway_fallbacks": 222, "malformed_long_fallbacks": 54}  
  *lähde: Examiner0.1.0 + source/test evidence · cached-power-review*

### preserved (1)

- `original notices` — {"files": 7, "manifest": "notices/provenance.json", "apk_mit_apache_discrepancy": "unresolved"}  
  *lähde: Examiner0.1.0 + source/test evidence · cached-power-review*

### route_counts_per_eight (1)

- `benchmark fixtures` — {"short": {"small": 8}, "mixed": {"small": 4, "wide": 4}, "hard": {"wide": 5, "fallback": 3}, "long": {"wide": 8}, "thousand": {"wide": 6, "fallback": 2}}  
  *lähde: Examiner0.1.0 + source/test evidence · cached-power-review*

## INFERRED

### certification_argument (1)

- `DecimalBinary` — "Round both exact enclosing endpoints once; equal rawbits certify all enclosed values; otherwise fallback"  
  *lähde: Examiner0.1.0 + source/test evidence · cached-power-review*

### long_input_argument (1)

- `DoubleFast` — "19 significant digits + decimal exponent cancellation; discarded nonzero tails require certified endpoint agreement"  
  *lähde: Examiner0.1.0 + source/test evidence · cached-power-review*

## Open questions (GAP)

- [ ] `RE0.1.3`: android_apk_integration
- [ ] `RE0.1.3`: exhaustive_scanner_proof_and_universal_speedup
