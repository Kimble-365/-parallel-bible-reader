# Android immutable APK component and notice assessment

The exact prior Android debug APK was inspected successfully on both the workspace and a read-only Actions runner. This assessment does not execute, sign, publish or approve the application. Code source is 1f7f1ee6fcaaa948ed33dd1802f43e4462c4e8f9; audit source is 0fd160184654d3f4195e70fb5dbf832a2a443dd3. The measured JSON preserves actual class-definition package counts, all 50 version-marker values, original notice bytes/base64/hashes, native link names, symbol-search limitations and aapt2 output. The assessment JSON records applicability and unresolved distribution work.

## Download repair

Two separate 403 paths were measured. GitHub API authentication works (302), but the workspace proxy refuses CONNECT to redirected Azure artifact storage. A provider-minted file reference works with a fresh signature (HTTP 200); reusing it after its explicit expiry yields 403. The successful fresh download is 490626027 bytes and matches outer SHA-256 7ea0c539f613130d3ec4a0a37d240ede2d08257d56606fa2e334a3572eda157f. A previous 20-second attempt was incomplete and not accepted; a fresh 60-second transfer completed. Signed URLs and signatures are not persisted in the repository.

The new workflow fetches the existing artifact by immutable artifact ID with the standard GitHub token, then requires outer and APK SHA-256 matches before inspection. No access settings or proxy policy were changed; no platform block was bypassed. No native build is needed for this audit. Its triggers are limited to this helper, its tests and its own workflow on project/parallel-reader. Only contents/actions read permissions and review-artifact upload are used.

## Actual shipped evidence

The APK is 490311531 bytes / 933 entries, SHA-256 e0418e908c379103daff9d766d7b477115da697df3cfd68fbc0698933253ae58. Its sole ARM64 .so matches the previous SHA-256. It dynamically needs libandroid.so, libdl.so, liblog.so, libm.so and libc.so. They are platform dependencies, not separate packaged .so files; this is not proof that no NDK/runtime code is statically linked.

Ten DEX files define 9445 classes. Class definitions, rather than all referenced descriptors, establish shipped Java families. AndroidX, Material, Tauri Android bridges, Kotlin/coroutines, Jackson and shaded doubleparser code are represented. Fifty META-INF markers retain their exact values; arch.core core-runtime's marker is a Gradle task description and must not be interpreted as a version. The three Jackson PackageVersion static initializers in classes.dex (code offsets 3307500, 3532564, 3976204) explicitly use 2.15.3, matching the original locked tauri 2.12.5 Android Gradle declaration. These are component identity evidence, not proof that every byte matches the upstream JAR.

Actual min SDK is 24, compile/target SDK 37 and Android Gradle Plugin 9.3.1. Installing platform35 in the build workflow did not pin the effective APK SDK. The archived Tauri Android library build file itself declares compile36/min21; app and library SDK settings are distinct. Freeze effective generated Gradle/SDK/dependency identities for future candidates; do not infer them from setup commands.

## Original notice and licence findings

Five actual APK notice files are preserved byte-for-byte in android-apk-evidence-20261207, with hashes and origin paths. AndroidX annotation and lifecycle-common contain Apache-2.0 terms. bigint contains BSD-2-Clause terms and a 2022 Tim Buktu copyright; FastDoubleParser NOTICE refers to 2020. Preserve both attributions.

FastDoubleParser NOTICE identifies MIT and an exact upstream revision, while FastDoubleParser-LICENSE contains Apache-2.0. Jackson-core 2.15.3's original source NOTICE independently states that its shaded FastDoubleParser copy uses MIT. The original source JAR SHA and original notice are preserved as provenance. This is an unresolved mismatch, not permission to rename the component, strip attribution, choose a convenient licence or silently replace either original file. Exact shaded-source reconciliation and applicable MIT/Apache/BSD notices are still required before distribution.

All five locked MPL candidates remain conservatively in scope from the existing Android target graph. nm found no named definitions matching the five crate prefixes. Inlining, generated code, stripping and embedded archive/assets mean this does not prove absence or dismiss source obligations. Existing 482 original source archives and local Cargo notice/source exports are preserved. Durable corresponding-source availability and applicable source/notice obligations remain open. The 36-case cross-platform register is not erased; Apple/Windows/Linux-specific absence from this Android graph does not clear other platforms.

The APK contains Java families beyond Cargo's inventory. Original Java notice presence is not a complete effective Maven SBOM or locally readable product notice integration. These concrete remediation findings are recorded separately from completion of this measured APK assessment. Native GUI/device/clipboard/share and public release readiness are not established.

## Reproduction

```sh
python -m unittest discover -s tests -p test_android_components.py
python tools/inspect_android_components.py /path/to/verified.apk --aapt2 /path/to/aapt2 --out /tmp/android-components.json
```

The default expected hash is the immutable APK above; a mismatch fails before ZIP parsing. Original text bytes, including line endings, survive in base64 and archived text evidence. The first defined-class enhancement rejected legal R8 hyphens; the regression fixture and parser were corrected, and successful run 47887220192 supersedes failed run 47886571464. Actual runner logs and immutable evidence artifact are recorded in the progress report.
