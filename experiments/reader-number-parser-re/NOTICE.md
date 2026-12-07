# ReaderNumberParserRE 0.1.3

New namespace: org.kimble365.reader.re.numbers. The new compatibility facade uses Java standard numeric conversion and newly written input/grammar adaptation code. Version0.1.2 implements the published exact-operand Clinger principle in newly written code. FastDoubleParser0.9.0 source was inspected for analysis; upstream implementation code and approximate mantissa tables were not copied. There is no Jackson/FastDoubleParser runtime linkage. Source identities and the mathematical argument are in spec/algorithm-study.md. New files follow this repository's MIT licence (LICENSE).

The shaded FastDoubleParser classes from Jackson-core 2.15.3 are a separately fetched, hash-pinned differential test oracle. Their original identities, terms and copyright holders are preserved, not renamed away. The original JAR is not included in the successor JAR or downloadable source package.

notices/apk-originals preserves the five actual Android APK notice files unchanged: FastDoubleParser-LICENSE (Apache-2.0 text), FastDoubleParser-NOTICE (MIT attribution and upstream links), bigint-LICENSE (BSD-2-Clause), and both AndroidX Apache-2.0 texts. The Jackson original source NOTICE and the exact MIT text at FastDoubleParser revision 522be16e145f43308c43b23094e31d5efcaa580e are included as additional provenance, not replacements for the APK originals. Their hashes and origins are recorded in notices/provenance.json.

This new implementation does not retroactively resolve the old APK's inconsistent notice packaging or any other component's source/distribution duties. It is not a relabelled claim of ownership of upstream code. No formal independent-team clean-room certification, performance parity or Android integration validation is asserted.

Version0.1.3 adds newly written interval conversion and a power-of-ten table generated from exact mathematical integer arithmetic by tools/generate_cached_powers.py. No upstream lookup table or implementation listing was copied. The original APK notice discrepancy remains unresolved; all preserved original notice bytes and provenance remain unchanged.
