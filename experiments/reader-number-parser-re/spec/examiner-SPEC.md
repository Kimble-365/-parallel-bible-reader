# FastDoubleParser RE evidence

- **Run:** `8e3ec03fa2cb`
- **Generated:** 2026-12-07 18:33
- **Evidence rows:** 9 (CONFIRMED 8 / INFERRED 0 / GAP 1)

---

## CONFIRMED

### observed_artifact (4)

- `01-inventory/examiner-fingerprint.json` — {"bytes": 178, "sha256": "1a8e40554ce32cfc3277b4104b7eb43fe34ffc1ccb7227abdd561439ddc1af02"}  
  *lähde: Examiner0.1.0 and Java21 oracle harness · characterization*
- `06-traces/oracle-characterization.txt` — {"bytes": 10587, "sha256": "69966a900792bace75c133776a76f343f2301901d10c6eb9c935ac95a10f5947"}  
  *lähde: Examiner0.1.0 and Java21 oracle harness · characterization*
- `06-traces/oracle-edges.txt` — {"bytes": 9590, "sha256": "0dd2f949c523c889f10dcbd7994c5da66addfca35e4f6672a7a1f26bb329f6c8"}  
  *lähde: Examiner0.1.0 and Java21 oracle harness · characterization*
- `07-clone-spec.md` — {"bytes": 2359, "sha256": "19410305004a5ef0ac2300e5cd4bf3155f2dcd553c28604018f973f25e5abd80"}  
  *lähde: Examiner0.1.0 and Java21 oracle harness · characterization*

### verified_artifact (4)

- `06-traces/hex-invalid-character-probe.txt` — {"bytes": 2241, "sha256": "1b81bb36d960856f89c41ee2eeb780e91c4038c9c2cea9d08faa197187784346"}  
  *lähde: Java21 runtime probes and RE comparison · differential-validation*
- `06-traces/hex-byte-domain.txt` — {"bytes": 7073, "sha256": "6f04c6db71288cbd919934d4ef7b4f419e27fc094459acbd6468b9224bb5f29d"}  
  *lähde: Java21 runtime probes and RE comparison · differential-validation*
- `06-traces/final-build-test-log.txt` — {"bytes": 1009, "sha256": "2f9271d74e55ad1f72e6dfa36063e17f3b3e1646e26408af483f519b37e1de67"}  
  *lähde: Java21 runtime probes and RE comparison · differential-validation*
- `finding-ledger.md` — {"bytes": 1830, "sha256": "40e62312fd7be291e68aa0594db75753bda26305855dfe359f1c0727f80a03e1"}  
  *lähde: Java21 runtime probes and RE comparison · differential-validation*

## Open questions (GAP)

- [ ] `performance`: benchmark_equivalence
