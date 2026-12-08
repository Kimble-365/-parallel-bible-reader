# Parallel Reader project progress

Working branch: `project/parallel-reader`. Development target: **1.28**, reading-font milestone verified against maintained reader 1.27 r2. Nothing is merged or deployed. Baseline main: `89afb00cfa94b7630bf8e48419d95d73bd5f5181` (84 editions). All source corpora, metadata, source IDs and user-storage namespaces are retained.

## Work rules

Read GOAL.md, this file and RUN_STATE.json every run. Skip a running owner; elapsed time is not proof of completion. Acquire ownership through an expected-head fast-forward lease, reread before mutation and release only your own guard. Existing GitHub workflows were inspected: the new reader-development workflow runs checks on this project branch only, with contents:read and no deployment steps. Never write main, merge, deploy, alter access or formally approve PRs without separate confirmation.

## M1 — translation discovery (completed and verified)

Add a separate name-search engine to the existing directory. Rank exact ISO/edition IDs before exact language names, aliases and prefixes; accept multiword edition-name queries. Fold Latin accents for catalog names only; preserve non-Latin marks and every Scripture byte. Offer bounded, explicit spelling suggestions only when the current filters yield no direct result; never select a translation automatically. Return links must preserve all four slots, intentional empty choices, text forms and reference. Cache the new engine for offline directory reading.

Local model verification passed against all 84 existing editions, including Finnish ISO, Urdu/Tamil native names, Swedish 1917 multiword lookup, transposition suggestions, filter isolation, query limits and unchanged metadata. Chromium browser and static checks passed at code commit `a79bb2c8d7b07f1252b0f3d2f4446a8a1bc05a43`, [Actions 41505810695](https://github.com/Kimble-365/-parallel-bible-reader/actions/runs/41505810695). Actual 320/390/1280px checks cover explicit suggestion click/keyboard activation and focus return, filter isolation, native queries, all four slot/empty/reference return parameters, plain-text rendering and offline reload. Static validation covers 151 cached assets and unchanged text/note stores. A measured 329px Norwegian edition title in a 288px column is now wrapped; source spelling is unchanged. Mixed Latin/Indic and Latin/Hebrew mark-preservation regressions also pass. Physical Safari/Edge review remains separate. No new Bible text, audio or scholarly evidence is acquired.

## Deferred backlog — M2 discovery-state navigation

The current directory keeps search/filter state only in the document; URL/back-forward restoration is not implemented. After M1 verification, preserve the directory query and combined filters in the directory URL, restore them on reload/back/forward and keep all four reading-slot/form/reference parameters intact. Whitelist filter values from installed metadata; never persist Bible text or private notes in URLs. Verify native queries, invalid filters, history navigation, reset and slot-return links at mobile/desktop widths and offline.

## Separate owners and later decisions

DavarQadosh and whole-WLC integration already have project branches/PRs and another automation. LXXL, Syriac and other source research are separately managed. Do not duplicate or mutate those projects. Broader source acquisition, SQLite/WASM delivery benchmarks, updated offline ZIP and scholarly review remain governed by GOAL.md and current source/rights evidence; do not claim completion from this catalog work. Final promotion/version packaging requires separate user confirmation and a check of the repository's published-site size.


Latest completed run: 2026-11-02T19:01:09Z. M2 is next. Production `main` remains `89afb00cfa94b7630bf8e48419d95d73bd5f5181`. No merge, deployment, repository-access change or formal PR approval was performed.


## 1.28 interaction work authorized; write blocker cleared (6 November 2026)

GitHub connector writes now succeed: tree creation, commit creation and an expected-head non-forced fast-forward acquired the exclusive guard. Direct native Git remains unavailable because the workspace proxy cannot be reached. This run records the newly approved 1.28 scope in GOAL.md and releases only its own guard. No application changes or feature/browser verification are claimed. Next: implement the 1.28 font/verse-action/prayer-library milestone. M2 navigation remains pending and must not be reported complete. The unavailable 1.29 source package remains separate; do not rebuild it. Keep main and deployed reader unchanged.


## 1.28 reading fonts — completed and verified (6 November 2026)

Code `55e824f4f0c1627975b51151a63a44054b007c0c` passed [Actions 42273926324](https://github.com/Kimble-365/-parallel-bible-reader/actions/runs/42273926324). New isolated `releases/v1.28/` reuses all 92 inherited 1.27 files; only README, VERSION, boot, shell, app manifest, reader version/share route and service worker differ, with two new font files. Catalog bytes and all 84 editions remain unchanged. Six choices: Reader default, system sans, Georgia book serif, Palatino classic serif, Trebuchet humanist sans and monospace. Uses device fonts with Unicode and script fallbacks; no external font service or universal glyph-coverage claim. Separate font preference preserves every prior storage key. Default retains earlier appearance.

Local model and manifest checks passed. Actual Chromium passed 320/390/1280px Settings interactions, exact source-text preservation, Hebrew/Syriac/Arabic/Japanese CSS fallback fixtures, reload persistence, corrupt-value rejection, cross-tab updates, quota feedback and offline settings. All 153 shell assets exist. Inherited 84-edition discovery/offline tests, four-column alignment, mobile grouping, independent mode, Finnish quotes, gzip fallback, Japanese ruby/Latin/copy, tracker and offline source/aid saving passed without page errors. Physical Safari/Edge and exhaustive glyph/linguistic review remain separate.

The first browser attempt exposed a test expression that returned and invoked its throwing quota function; the second exposed an omitted nested translation-directory page during packaging. Both are corrected. The complete inherited directory page is now byte-identical, and the browser test uses a bounded controller wait. Project-only CI now cancels superseded test runs and bounds the new verification step; no deployment workflow was changed.

## 1.28 verse action menu — scope (core completed below)

Replace left-gutter action icons with an accessible verse-activated menu. Reuse existing edition-aware copy/share/bookmark and Notes paths; add persistent color highlights/removal, verse-image export, Compare and Pray. Preserve exact source references, all four slots including intentional empties, native text selection, keyboard/focus and offline/user-store behavior. Then complete the separately recorded introduction/theology/salvation and original/rights-verified historic prayer library. These features and a final 1.28 package are pending, not delivered by the font milestone.

The user explicitly lifted the 1.29 waiting restriction. The existing hourly automation prompt was updated accordingly without changing its cadence. Do not reconstruct the unavailable 1.29 package or touch canonical EPUB/mobile feeds. Production remains unchanged; no merge, deployment, access change or formal PR approval. This final progress commit releases only this run's guard.


## Manual 1.29 upload inbox (6 November 2026)

Created `incoming/v1.29/README.md` on the nondeploying project branch at the user's request. It explains browser upload limits and lossless intake, and requires preserving all 1.28 improvements and subsequent work. Incoming runtime/workflow/control files must remain staged under this folder; do not overwrite releases or activate uploaded code. The package remains unreceived/unverified. Validate complete upload parts, checksums, rights, identities and counts before any integration; 85 packs is not an edition count. Continue `1.28-verse-action-menu` independently. No application/source/store/workflow changes, merge or deployment. This setup releases only its own run guard.


## 1.28 verse action menu core — verified (7 November 2026)

Code `8e6b3ac23efd0ce4490f66311bed479b84e7af47` passed [Actions 42315635956](https://github.com/Kimble-365/-parallel-bible-reader/actions/runs/42315635956). Each available verse/edition cell opens a keyboard-accessible action dialog by click/tap or Enter/Space. Left-gutter bookmark/share icons are removed in grouped and independent-source views. Native text selection suppresses menu opening. Actions: attributed clipboard copy with manual fallback, explicit clicked-edition quotation into a new existing-format Note, existing bookmark toggle, existing edition-aware Share, four saved highlight colors and removal. Highlight writes use a separate bounded store, whitelist colors, refuse corrupt data and report failed writes without claiming a saved color. No corpus/source metadata was edited; six font choices remain.

Actual Chromium at 320/390/1280px passed clipboard content, Finnish Text 3 Notes/bookmark identity, intentional empty Text 1, source-mode actions, highlight persistence/removal, native text selection, keyboard activation, slot-preserving share links, unchanged note data on failed highlight writes, mobile width and saved-text offline actions. 154 shell assets pass static validation. Inherited 84-edition catalog/discovery/offline, font settings/fallback/storage, four-column alignment/mobile, Finnish quotes, gzip fallback, Japanese ruby/Latin/copy, tracker and complete offline source/aid saving all pass with no page errors. Physical iOS/Safari/Edge and extensive scholarly/linguistic review remain separate.

Next: implement verse-image export and Compare using the selected verse/edition without filling intentionally empty slots. Then add the optional Bible/theology/salvation introduction and original/attributed rights-verified prayer library, with Pray access from the verse menu. These remaining options and a final packaged 1.28 release are not complete. Continue without waiting for 1.29; retain its separate upload inbox and never overwrite this work with incoming runtime files. No merge, deployment, access change or formal PR approval. Final progress commit releases only this run's guard.


## 1.28 verse images and selected-slot Compare — verified (7 November 2026)

Code `66ecf3273dcd96ffc8b4b63ae475e12cdcb4596a` passed [Actions 42319320612](https://github.com/Kimble-365/-parallel-bible-reader/actions/runs/42319320612). Verse menu now offers local PNG export with source reference, edition, required attribution and current device-font/theme choices. Unicode grapheme wrapping, explicit paragraphs and bounded text/canvas size prevent oversized images; browsers without safe long-token segmentation receive a Copy fallback. PNG is generated entirely on-device with no external fonts, service or text upload. This tests generation, not exhaustive glyph/scholarly validation.

Compare shows only already-selected slots from the displayed verse-label group or, in independent mode, matching labels in each displayed source chapter. It displays each source reference and a non-equivalence warning. It neither adds hidden editions nor fills intentionally empty slots, fetches additional texts, or modifies the reading selection. Comparison is by labels, not a new critical alignment.

Actual Chromium at 320/390/1280px verified downloaded PNG signatures, 1080px width and bounded heights, Finnish selected-slot export, Hebrew RTL export, Indic/Greek/Japanese Unicode generation, oversize rejection, saved-text offline PNG/Compare, one enabled Text 3 with Text 1 empty, unchanged selected slots and no external requests/page errors. All 155 cached assets exist. The complete inherited discovery, fonts, verse action/clipboard/Notes/bookmark/highlight/source-mode/selection, alignment, gzip, Japanese reading, tracker and offline tests passed. Catalog, font files, Notes model, pack manifests and incoming 1.29 inbox retain their prior blob identities. Physical Safari/Edge and exhaustive linguistic/glyph review remain separate.

Next concrete milestone: optional English Bible/theology/salvation introduction and original/rights-verified attributed prayer library with Pray access from the verse menu. Final 1.28 packaging and any production promotion remain pending. Preserve this work when integrating future 1.29 uploads. No merge, deployment, permission change or formal PR approval. Final progress commit releases only this run's guard.


## 1.28 introduction and prayer library — verified (7 November 2026)

Code `7a37fadfc29f766f0369b8575061b9c26cb50015` passed [Actions 42324819651](https://github.com/Kimble-365/-parallel-bible-reader/actions/runs/42324819651). Optional Settings library and verse-menu Pray now provide 14 English editorial resources: three short guides (Bible overview, Christian theology and salvation), eight original prayers (Scripture reflection, confession of faith/sins, growth, freedom/protection, healing, thanksgiving, praise), and three short attributed historic selections. The Jesus Prayer is identified with Eastern Orthodox tradition; two Augustine excerpts use project English renderings from verified ancient Latin. Wording/source distinctions and precise links are recorded in `releases/v1.28/PRAYER-SOURCES.md`; publisher articles, modern commentary and protected translations are not republished. These are editorial resources, not additions to the Bible catalog. Healing/protection prayers do not promise cures or diagnose demonic oppression.

Actual Chromium at 320/390/1280px passed selected Finnish Text 3 prayer context, 14 resource choices, attributed clipboard copying, guidance/source metadata, source-preserving Scripture navigation that closes the resource and Settings dialogs, all-empty reading slots, mobile width, offline library use and no external requests/page errors. All 158 shell assets pass static checks. Complete inherited fonts, 84-edition discovery/offline, verse actions/Notes/bookmarks/highlights/selection/source-mode, PNG/Compare/RTL, alignment, gzip, Japanese aids/copy, tracker and offline checks pass. Catalog, font files, Notes model, pack manifests and incoming 1.29 inbox remain byte-identical. Physical iOS/Safari/Edge and theological/linguistic review remain separate from software verification.

Next concrete milestone: audit and prepare a reproducible 1.28 release package, source/rights inventory, size and extraction/local-file limitations, numbered metadata and reviewable promotion/rollback instructions. Do not merge, publish a GitHub Release, deploy, alter access or formally approve a PR without separate confirmation. Broader GOAL items and deferred M2 remain open; passing this milestone is not completion of the whole roadmap. Preserve all 1.28 improvements when processing any future 1.29 upload. This final progress commit releases only its own guard.


## Final 1.28 package and KR33/38 correction — verified (7 November 2026)

Code `70ae0eabdd950f5c4cffabca747a9dbe7130e323` passed [Actions 42330023025](https://github.com/Kimble-365/-parallel-bible-reader/actions/runs/42330023025). The final ZIP is **174,304,492 bytes**, 2,223 files (618,932,188 bytes uncompressed), retaining all 84 editions and their actual coverage. SHA-256: `ba9fcca82f5c0a2b9a349abfbbead1b369a3035573b81ea29f92275d2fb2dd0b`. Two builds were byte-identical; every manifest-listed file matched its recorded size/hash and every verbatim repository file matched the source. The extracted archive's actual launcher and reader passed all 84 representative edition-book loads, mobile font/Notes/highlight persistence, PNG/Pray, Unicode/RTL and gzip fallback with outside-network requests blocked. Raw archives and some source-hosted study/media links remain outside this reader-only ZIP. Direct file:// use requires the supplied launcher/HTTP; iPhone requires an approved HTTPS/PWA delivery.

[Download the review artifact](https://github.com/Kimble-365/-parallel-bible-reader/actions/runs/42330023025/artifacts/13556588392) (retained until 7 December 2026). It includes the reader ZIP, checksum and machine-readable package/verification reports. This supersedes the earlier e102064 package and its checksum. The ZIP is kept outside the Pages tree; no GitHub Release publication or deployment occurred. See `docs/research/reader-128-package-audit.json` and `releases/v1.28/RELEASE-1.28.md`.

The user's Matthew 6 report was reproduced from the pinned original MAT.js blob `ba2e81d0e95ed5683cea5a6851c97f53b1e96ba7`: KR33/38 6:13 contains escaped legacy FO/Fo formatting delimiters. All 31,087 KR33/38 source rows were audited; only that row needs this adapter. Remove those delimiters in the edition-specific display/search/new-quotation paths, preserving every word, punctuation, textual brackets, other editions and original corpus bytes. Search keys include the adapter revision so old cached results cannot reintroduce the markers. Existing saved notes are preserved verbatim. A pre-fix regression fails on the original symptom; the fix passes source/Notes single-and-range models plus real 390/1280px display forms, attributed clipboard, both Notes paths, actual PNG-drawn text, search and offline reopening. The first CI attempt exposed test-only canvas instrumentation returning a function for implicit invocation; the corrected test wrapper and complete rerun passed.

All inherited 1.28 font/action/PNG/Compare/prayer and catalog/reader checks passed again. Physical Safari/Edge/iPhone and exhaustive linguistic/theological review remain separate. Production main remains `89afb00cfa94b7630bf8e48419d95d73bd5f5181` (1.27 r2). Next: a separate promotion/hosting decision; do not auto-merge/deploy/publish. M2 navigation and broader GOAL work remain open; global completion is not claimed. This progress commit releases only `reader-128-final-package-20261107`.


## 2.0 native line — implementation checkpoint (8 November 2026)

The user moved native Windows/Mac and optional Android/iOS work to 2.0, reserving 1.29. Added an independent `releases/v2.0/` reader, `apps/native-20/` Tauri/Rust host, platform-aware app page, native write-only clipboard, external-link dispatch and bounded non-overwriting application-data exports. No automatic browser-store migration. The 1.28 release remains unchanged by this checkpoint. Hebrew/Greek reading work carried forward includes the source-preserving WLC typography adapter and separate Salkinson/Delitzsch/Greek reading volumes; fixed Swete's nonnumeric native chapter labels (`prologue`, `iva`, `ivb`) in the 2.0 viewer. ABP remains external-only because publisher copyright does not establish project redistribution/adaptation permission.

Fresh local checks pass: 23,213 WLC rows/10 formatting cases; all 84 main editions retained; 27 Salkinson books/7,957 source rows and archive checksums; 390/1280px actual Chromium copy/Notes/typography/reading volumes/book exports/offline source caching; 167 shell assets/static checks; browser OS and mocked native clipboard/link/export bridge cases. Mocked bridge tests are not native execution. The independent native asset preparation measured 2,252 verbatim runtime/source files (620,322,950 bytes before subsequent metadata edits). Actual native builds and full 2.0 package checks are pending. Added a contents-read-only Actions workflow for Windows x64, Apple Silicon/Intel Mac, Android ARM64 and iOS simulator review artifacts; it does not deploy or publish a Release. This checkpoint retains its own running guard while builds are verified.


### Native export and requested development tools — verification checkpoint

Actual browser tests using the native CSP reproduced a blocked blob export. Added only `blob:` to connect-src; the same Unicode-byte export/clipboard/external-link test now passes under that CSP (bridge mocked). Native asset preparation now removes stale generated output and verifies the exact manifest: 2,252 files, 620,315,304 bytes at that checkpoint. All 12 full reading-volume downloads were generated by the actual reader: 29,322,134 bytes total, source row counts verified individually (WLC 23,213; Swete 28,796 including nonnumeric chapter labels; UGNT 7,958; Delitzsch 7,969; Salkinson 7,957). Salkinson written export repeats byte-identically.

Actions 42503108712 reader job passed at b0cf0a6ef3100b8d5194ed4fd901165049beea8d: two identical 174,764,322-byte ZIPs, 2,258 files, 84 representative edition loads, exact source/manifest checks, actual extracted reader/launcher and file-mode limitation checks. Inner ZIP SHA-256 `51e61f35d4cfedf62c51083a12c2e352a29761c85fcfdf1ca74b14d323d1f8e6`; artifact 13626681457 expires 22 November. The local test reached only its final file:// check before managed Chromium policy blocked file URLs; CI verified that step normally. This is a web review artifact, not a native installer. Native compile jobs remain in progress; the first Android attempt failed because sdkmanager was absent, so explicit SDK setup was added.

User explicitly requested all listed development tools and PowerShell. Added Rustfmt/Clippy, Cargo audit, npm audit, Playwright Chromium/Firefox/WebKit, SQLite/Unicode checks, Android SDK setup, Xcode version inspection, and a PowerShell 7 Tools/Check/Build script to the nondeploying workflow. Committed npm/Cargo lockfiles. Fresh local Rustfmt, mocked bridge unit/actual Chromium CSP test and in-memory SQLite/Unicode tests pass; npm audit reports zero vulnerabilities. New platform/tool jobs still require actual CI results; no installation/publication success is inferred from configuration. Own guard remains running through verification.


### Android SDK setup correction

All first desktop targets now compiled successfully, including Windows x64 and Apple Silicon/Intel Mac; iOS simulator also compiled. The tools/CSP follow-up is running at 620a78efd3507f28f757d773c1b920ce1f5b42a1. Its Android setup exposed the setup action's obsolete default `tools` SDK package, confirmed in upstream action.yml and SDK logs; select only the available `platform-tools` package before the pinned NDK/platform install. Added a tested per-job patch selector: this isolated Android workflow fix reruns Android, while shared native/source changes rerun all affected jobs. It does not repeat unchanged desktop builds or cancel the current verification run. Own guard remains running.


## 2.0 native builds and requested tools — verified (8 November 2026)

Completed the next native-build/source/browser milestone. Actual Rust/Tauri 2.0.0 builds succeeded for Windows x64 (unsigned NSIS), Apple Silicon and Intel Mac (unsigned apps), Android ARM64 (debug APK) and ARM64 iOS simulator (not a physical-device IPA). Native code is `620a78efd3507f28f757d773c1b920ce1f5b42a1`; the Android SDK/check-scope fix is `ce499a4e04cd5d7f3df87dcd5664c2acdd0bb801`, with identical application/source files. The successful desktop/iOS/reader/tool jobs are in Actions 42504060531; its initial Android setup failure is superseded by successful Android Actions 42504608301. The complete inherited suite passed at 42504608237.

[Direct review downloads, platform distinctions and verification limits](change-logs/reports/reader-20-review.md); [machine-readable measured audit](change-logs/reports/native-20-build-audit.json). Artifacts expire 22 November. The reproducible 2.0 web ZIP is 174,764,530 bytes/2,258 files, SHA-256 `a701b268f15ba22e3a3189ab3d804bd657227d6a8de4cffc1a5f5e821142f3c3`; 84 edition-book samples and every manifest/source hash passed. Twelve complete attributed reading-volume files total 29,322,134 bytes. The actual Chromium/Firefox/WebKit reader, mobile Shema typography and Unicode stores passed; Chromium exercised Notes/copy/offline volumes and a CSP-blocked native blob-export regression with an explicitly mocked bridge. Native runtime asset inventory: 2,252 files, 620,315,779 bytes.

All requested development tools are active and inspected in GitHub CI, including PowerShell 7.6.9, Rust/Cargo 1.92.0, Rustfmt/Clippy, Node/Python, Java/Android SDK/NDK, Xcode, Playwright's three engines, SQLite/Unicode, npm audit and Cargo audit. Npm reports zero vulnerabilities. Cargo audit exits successfully with five warnings from Linux-only dependencies; exact `cargo tree --locked --offline --target ... --invert ...` checks show every warning crate absent from all five requested target graphs. Warnings are recorded, not hidden with advisory ignores. Rustfmt/Clippy pass, and two Rust URL/path tests pass on Windows and Apple Silicon. Android retains upstream Kotlin/Java warning messages while compiling successfully.

No original corpus/edition rights, 84-edition catalog, retained 1.28 files, 1.29 inbox or browser-store keys were changed by the native line. Main remains `89afb00cfa94b7630bf8e48419d95d73bd5f5181`; no deployment/merge/public Release/access change/PR approval occurred. The hourly automation's prompt now reflects the user's 2.xx instruction, with its schedule/environment/enabled state and safety boundaries retained.

Next concrete milestone: native runtime smoke tests, mobile export/share usability and native distribution/source-rights audit before any signed public candidate. Physical devices, native GUI parity, signing/provisioning and pronunciation linguistic review are not claimed from compilation/browser tests. ABP remains external pending applicable rights; separate LXXL/WLC/Syriac work remains untouched. 1.29 stays reserved. Broader GOAL criteria remain open, so the automation stays enabled. This final progress commit releases only `reader-hebrew-greek-20261108`.


## Native runtime/distribution attempt — blocked (2026-11-08 22:25:18 UTC)

Owner `reader-native-runtime-20261108` acquired the expected-head guard at `ccf153d3fd53f20041cc49341fb1b4906c6395bc` after the verified 2.0 milestone. A clean worktree was created, but subsequent execution-tool/file/metadata checks repeatedly stalled and were interrupted while the selected environment returned to starting state. No new native GUI/browser test or native distribution audit completed, and no application/source change was made. The previous five-target build and 84-edition/browser/package verification remains recorded at 86584ecdd1a96da20c0752c37e2553a52598c93a; do not confuse it with native-runtime verification.

[Attempt/blocker record](change-logs/reports/native-runtime-20-blocker.json). The same next milestone remains open. Retry execution readiness and a compatible stable Tauri driver before native Windows Rust/webview/clipboard/export tests; the dependency-notice/source-offer audit also remains unfinished. Do not rebuild completed 1.28 work, reconstruct 1.29, alter user stores or take over other project automations. No merge, deployment, Release, access change or PR approval occurred. This final progress commit releases only `reader-native-runtime-20261108`; the hourly automation remains enabled for a later retry.


## Supplied 1.29 dataset integrated into maintained Reader 2.0 — verified (27 November 2026)

User explicitly authorized closing `reader-native-rights-20261110-manual` and receiving/integrating the actual 1.29 package. Recovery/acquisition commit `00e0944dd7dde16fce46bcc3546757abbd677ee3` records that authorization without claiming the interrupted dependency-rights work completed. Implementation/source identity: `4dc0883a0958b0f2cb513278552493f8b2ad97d7`, pushed by ordinary fast-forward to this nondeploying project branch. The 17 received ZIPs total 394,812,523 bytes and passed CRC checks; all 12 supplied control-file hashes match. The supplied tree tally is stale (402/398,296,927 versus 406/398,550,402 actual files/bytes); the original manifest is retained without correction. All required pack/archive checks pass. Per-file/archive receipt hashes are in `change-logs/reports/europe-129-intake-20261127.json` and `incoming/v1.29/package/UPLOAD-INVENTORY.json`.

Archive the supplied legacy reference tree under `original-documents/reference-editions/parallel-reader-1.29/`. Do not substitute its older shell. The maintained 2.0 catalog now has 200 edition identities: all 84 baseline records unchanged plus 116 incoming editions. Reuse all 85 original gzip-JSON book packs verbatim (111,501,632 bytes; 2,431,331 verse rows). The separate group has manifest-verified decoding and a bounded 32 MiB expansion limit because the largest pack expands to 20,526,460 bytes. Original source/display ZIPs remain exact; complete per-edition RIGHTS/DETAILS/PROVENANCE are also included in web/native runtime distributions. Incoming plain-verse display omits notes/headings/formatting as disclosed by the supplied importer; archival USFM is retained. NC/ND/GFDL and other per-edition terms remain explicit; receipt verification is not a new upstream legal/linguistic audit.

Fresh source/archive/metadata checks pass, including unchanged baseline records and all 232 edition source/display archives. Actual Chromium at 390/1280px loaded all 116 new editions, forced JS gzip fallback, attributed copy/Notes, empty Text 1 with Text 3 selected, complete Finnish NT save/offline reopen and corrupt-checksum rejection. WLC source typography, 12 distinct reading volumes, exports/Notes/offline and ABP external-only behavior pass. Project CI Actions 46057655989 succeeded at the pinned implementation commit; actual job 140703966424 logs were inspected, covering new intake/browser checks and inherited fonts, KR33/38, verse actions/highlights/Notes, PNG/Compare, introduction/prayers, discovery/alignment/ruby/tracker/offline. All retained 1.28 files and existing user-store namespaces remain intact.

Two local package builds are byte-identical: 286,951,542 bytes, 2,701 files, 735,652,978 uncompressed bytes; SHA-256 `d7c611c3bfaa1ff986f24778e48db07a52260a4a1d89948fbda85bb610bc99d1`. Every manifest/source hash and all 200 representative edition loads passed using the actual extracted HTTP launcher, along with fonts/Notes/highlights/PNG/prayers and Unicode shared text families. Managed Chromium blocks file://; the local run explicitly records that skip, while CI keeps the default file-mode check. Downloaded local Chromium passed; Firefox could not launch in the restricted cache/user-namespace environment. The native-review CI three-engine and mocked native tests have passed; its complete package/platform jobs are still running in Actions 46057655977 and are not claimed complete. See `change-logs/reports/europe-129-package-20261127.json`.

Next concrete milestone: inspect current 46057655977 compiler/test logs and immutable artifact identities, then continue native runtime smoke/export/distribution-rights work. Actual native GUI/device interaction, signed desktop/tablet distributions and pronunciation review remain open. No merge, deployment, public Release, permission change, formal PR approval, automatic store migration or canonical EPUB/mobile-feed change. This final progress commit releases only `reader-129-intake-20261127`.


## 2.0 release-readiness review and Scripture Quiz — verified review feature

Source implementation `bdef9401f523cb1a7f72ca9db64cbc32613e6f61` adds Scripture Quiz to the maintained 2.0 reader, without changing any edition or existing 1.28 file/store. Sixty project-authored multiple-choice questions cover levels 1–10 (six per level): familiar key verses at level 1, progressively harder textual details through level 10, five randomly selected nonrepeating questions per round and shuffled answers. Exact WEB verse bytes, references and SHA-256 checks support every answer; online Kahoot/quiz research informed formats, not a copied question bank. English UI, optional timer, accuracy-only points, answer/source reveal, offline solo, host lobby/PIN and up to 32 independent players are implemented. The Python standard-library companion is explicitly started: loopback default or trusted-LAN `--lan`; phone clients use the host's LAN address. This is not an Internet-hosted Kahoot service or an embedded Rust-native hosting command. Physical-phone testing remains distinct from independent browser-client tests.

All five local source/state/concurrency/authority/timer tests pass. Local HTTP/browser testing was denied by the current workspace network sandbox; no success inferred from those blocked attempts. Actual CI project run 46098825398/job 140836349581 passed and its logs were inspected: mobile solo/results/level 10/unchanged Notes/offline reload, independent host and two phone-size clients, PIN join, five live rounds, source reveal/scoreboard, token reconnect, path traversal and cross-origin API rejection. All inherited 1.28 and incoming 1.29/200-edition tests pass in that run. The final companion change explicitly reads UTF-8 on Windows too; the five local tests were rerun successfully after this one-line portability change. Packaging includes quiz assets and a generated START-QUIZ.py companion in the web review ZIP. New quiz native/package CI run 46098825419 remains in progress, so prior artifacts are not claimed to include the quiz.

**Public 2.0 release is not ready.** Completed pre-quiz code `4dc0883a0958b0f2cb513278552493f8b2ad97d7` passed all five platform builds in 46057655977; actual compiler/test/upload logs and six immutable artifact digests were inspected. Web/three-engine/200-edition reproducible package checks also passed. However dependency audit job 140704238745 failed on cookie 0.18.2 (RUSTSEC-2026-0594; suggested fixed >=0.18.3) and url 2.5.8 (RUSTSEC-2026-0592; suggested fixed >=2.5.9). Target reachability has not been assessed. Native GUI/device clipboard/export testing, dependency notices/source-offer completion, and signing/physical iPad distribution remain open. Unsigned desktop, debug Android and iOS simulator files are review builds. Findings are recorded without hiding advisories or claiming vulnerability remediation. See `change-logs/reports/reader-20-readiness-quiz.json` for exact artifacts, test evidence and limits, and `releases/v2.0/QUIZ-SOURCES.md` for research/hosting instructions.

Next concrete milestone: resolve the dependency-audit findings with target-aware evidence and a new locked audit/build run; inspect current quiz build/package logs and artifacts; then native runtime/export and distribution-rights validation. Do not publish/merge/sign/deploy or change access/canonical feeds without the required separate authorization. This progress commit releases only `reader-20-readiness-quiz-20261127`; broad GOAL completion is not claimed.


## Locked dependency upgrade — audit passed; corrected regression test awaits CI (28 November 2026)

Dependency commit `1a5f9e9068beec0bd8a8645dfd029cdccb44b10d` updates cookie 0.18.2→0.18.3, url 2.5.8→2.5.9 and its required form_urlencoded 1.2.2→1.2.3 from exact crates.io registry checksums. The 483-package graph keeps all names, sources and dependency edges; no manifest/source/edition/store changes. Target-aware locked trees show the patched dependencies on all five requested targets. Actual audit job 140851244747 passes without advisory ignores; six maintenance/unsoundness warnings remain explicitly recorded, including chrono, and are not blanket-dismissed as Linux-only. Cookie's advisory concerns optional private encryption with Unix fork conditions; that crypto feature is absent from this resolution and no application PrivateJar/fork call was found. The shared URL-origin dependency is upgraded regardless of direct HTTP(S)-only app dispatch.

Project run 46103539577 passes. Actual reader job 140851244729 passes Chromium/Firefox/WebKit, mocked native bridge and inherited package/source checks: 200 editions, two identical ZIPs of 286,983,079 bytes, 2,708 files, SHA-256 `5f245a388e000c8bdcb4a62c970d0049b3d38f66cd0c0c86a026a69d12b3b3e8`. Native run 46103539579 has successful Android debug, iOS simulator and Intel Mac builds; compiler/upload logs and four artifact digests were inspected. Earlier quiz run 46098825419 also completed all five platform builds, but its old dependency audit failed; do not confuse those artifacts with the new locked dependencies.

Windows and Apple Silicon Rustfmt/Clippy pass, but lib-test compilation failed because the newly added origin regression test incorrectly called nonexistent `Origin::is_opaque()` (E0599). Corrective commit `0ce32873c907e56709ae4df358ebb30e9390a656` uses the upstream-supported `!Origin::is_tuple()` discriminator, retaining nested-blob, blob:ws and valid HTTPS controls. Upstream 2.5.9 source and local Rustfmt 1.92 check were inspected. At final refresh no CI/check runs were observable for this corrective commit; **the corrected Rust tests, updated Windows/ARM-Mac builds and complete remediation are not yet claimed passing**.

[Measured dependency/build report](change-logs/reports/native-20-dependency-upgrade-20261128.json) pins source, lock blobs, advisories, checksums, failures and immutable review artifacts. Next run must first verify corrected-head checks and inspect compiler/test logs, then continue remaining audit-warning disposition, native GUI/device export/clipboard and dependency-notice/source-offer validation. Public 2.0 remains unready; unsigned desktop/debug Android/simulator outputs are review builds. No deployment/merge/public Release/access/formal approval/canonical-feed change. Final progress commit releases only `reader-dependency-upgrade-20261128`; automation stays enabled because broad acceptance criteria remain open.


## Corrected dependency milestone — verified (28 November 2026)

Source `0ce32873c907e56709ae4df358ebb30e9390a656` now passes complete native review run 46104922035 and project run 46104921991. Actual logs confirm all three Rust unit tests on Windows x64 and Apple Silicon, including the 10,000-prefix nested-blob/valid-origin regression, unchanged link restrictions and export path isolation. Rustfmt/Clippy and Windows NSIS, both Mac app builds, Android ARM64 debug APK and iOS ARM64 simulator app builds pass. Intel Mac unit-test execution remains skipped by the existing cross-architecture workflow; successful compilation is not a native GUI test.

Locked Cargo audit passes with cookie 0.18.3/url 2.5.9/form_urlencoded 1.2.3. The prior test-only E0599 and pending verification are resolved by this completed run. All six retained warnings remain recorded without suppression: chrono, proc-macro-error, zbus_names, zvariant, zvariant_derive and glib. Target/feature disposition still requires review; no blanket Linux-only dismissal. Npm audit reports zero vulnerabilities.

Three browser engines, mocked native bridge, five quiz source/state tests and actual host/two phone-size browser clients pass. All 200 edition identities, 84 baseline records, 85 original pack hashes/2,431,331 rows and 232 source/display archives pass. The actual extracted 2.0 package passes all 200 representative loads: two byte-identical ZIPs, 286,983,081 bytes/2,708 files/735,734,593 uncompressed bytes, SHA-256 `cf72c97fd27421192df58cb740b80606d8df6feb032f9a236300082c11bf29f7`. Twelve separately attributed reading volumes total 29,322,134 bytes. Retained fonts, actions/highlights, Notes, images/comparison and 14 prayer resources pass. Physical phones/devices and native clipboard/export execution are not inferred from browser tests.

[Verified logs, job results and six immutable artifact identities](change-logs/reports/native-20-dependency-verification-20261128.json) supersede the previous report's pending status while preserving its historical failure evidence. Artifacts are unsigned desktop/debug Android/simulator review packages only. **Public 2.0 remains unready:** next milestone is native runtime/export and distribution/source-offer audit, alongside disposition of remaining dependency warnings and device validation. No source/edition/store/canonical-feed change, merge, deployment, public Release, permission change or formal PR approval. This final progress commit releases only `reader-dependency-verification-20261128`; automation remains enabled for unfinished acceptance work.


## Locked native source/notice inventory — measured (28 November 2026)

Implementation `96201909a2b9fb924fb213f45f27c87b801c465c` reviews and carries forward the previously interrupted archive-audit tool without modifying its old workspace or claiming that earlier run completed. The dedicated contents-read-only, project-branch-only workflow obtains exact Cargo metadata/archives and runs the audit twice. Original source archives are never extracted into the repository. Archive checksums, full metadata/lock identity equality, safe member paths and byte-preserved notice text are checked; symlinks remain unresolved without dereferencing. Seven meaningful tar/lock fixture tests pass locally and in CI, including CRLF/Unicode/repeatability, tampering, stale metadata, traversal, nested notices and missing-notice gate behavior.

Actual inventory run 46112967321/job 140880376226 passes against lock SHA-256 `a7b91d8424dc32d6abd04e0e744dd4b583fd103d0c8883f8f513e063219ad498`: **482 external original archives**, 71,287,316 bytes, all exact locked checksums; 483 total metadata packages including the project; **798 conventional notices / 270 unique byte sequences**. Both generated inventories, notice bundles and checksum lists are byte-identical. The notice bundle SHA-256 is `735d1f69532a448bae9c5a2d81aedbcbfffb730f6267b71b2c766e5a0aca71be`; DEPENDENCY-RIGHTS.json SHA-256 is `8f5cbb1406f5e954dc67702b807eb776934beffe1f7ef6260e6be21c29d75217`. [Measured report and immutable artifact identity](change-logs/reports/native-20-source-notice-inventory-20261128.json) retain source/run/checksum evidence; the 175,562-byte review artifact expires 28 December 2026 and can be regenerated from the pinned lock/tool.

**36 package/version cases lack a conventional separate archived notice or have unresolved links.** This is not a declaration that they are unlicensed: source headers/pinned upstream notices need review. Five declared MPL-2.0 packages (cssparser, cssparser-macros, dtoa-short, option-ext, selectors) need applicable source-availability/notice assessment for the actual distributed components. No license alternative, legal clearance or source-offer completion is inferred. This audit sidecar is not yet integrated product notices. Native/system/npm/toolchain/font/Scripture terms retain separate scope. The existing six audit warnings remain unchanged and unsuppressed.

Project/browser run 46112967257/job 140880392403 passes; actual logs confirm quiz source/state and independent host/two phone-size clients, preserved Notes/offline reading, all 84 baseline +116 incoming edition checks, 85 original packs/2,431,331 rows/232 source-display archives and retained fonts/actions/highlights/PNG/Compare/prayer resources. Native scope run 46112967331 correctly skips unchanged app/lock builds; this is not a new five-platform or native GUI test. Previously verified native code/builds remain pinned in the earlier report.

Next concrete distribution milestone: review the 36 notice cases and applicable source availability before integrating notices into native candidates; native GUI/device export/clipboard and physical-phone tests also remain open. No corpus/edition/runtime/store/canonical-feed change, merge/deploy/Release/signing/access/formal approval. This final progress commit releases only `reader-native-source-inventory-20261128`; broad 2.0 release readiness is false and automation remains enabled.


## All native conventional-notice gaps triaged with pinned evidence (28 November 2026)

Implementation `3e46854f72aaa44a07fbddc058b1e95983b31393` records all 36 cases individually in [the evidence register](editor-notes/research/native-notice-review-20.json), with current archive checksum/version, original archived repository/VCS/licence fields, member hashes/quoted source lines, disposition and next action. Seventeen exact-revision upstream URLs provide twelve deduplicated byte-preserved text snapshots; Git blob SHA-1, SHA-256 and sizes match. Eleven package versions now have pinned full upstream licence/metadata text for applicability/notice integration; eighteen objc2-family cases have pinned root guidance. No licence alternative is selected and no distribution obligation is marked closed.

The objc2 guidance explicitly raises uncertainty concerning Apple SDK derived-work distribution and distinguishes MIT-only crates from optional Zlib/Apache/MIT crates. This exact guidance is retained as evidence, not interpreted as blanket permission or a project legal conclusion. The other seven cases are explicit: one missing repository field (libappindicator-sys), one unresolved exact-revision repository redirect (ndk-context), two r-efi versions with declarations/AUTHORS but no conventional root licence found, selectors with an actual MPL 2.0 source header/source-availability work, and two winapi import-library archives with licence headers but no VCS pin. Failed fetches are not proof of absent licensing; no current default-branch notice was substituted.

Actual inventory run 46117776868/job 140895333914 passes seven existing archive fixtures plus six new evidence-integrity fixtures. It re-downloads/verifies all 482 external locked archives (71,287,316 bytes; unchanged lock SHA-256 `a7b91d8424dc32d6abd04e0e744dd4b583fd103d0c8883f8f513e063219ad498`), reproduces the 798-notice/270-text inventory twice byte-identically, and checks every review identity/archived VCS record and complete gap set against that fresh inventory. The new checker rejects stale locks, changed snapshot bytes, unsafe paths, revision mismatches and accidental clearance flags. The 36 original conventional-archive gaps remain in the archive audit; upstream evidence augments that audit without overwriting history.

Actual project/browser run 46117776938/job 140895334094 passes: quiz source/state, independent host/two phone-size clients/PIN/reconnect, retained Notes/offline, 84 baseline+116 incoming edition/85 pack/232 source-display archive checks, and inherited fonts/actions/highlights/PNG/Compare/prayers. Native scope run 46117776887 correctly skips unchanged application/lock builds. No new native GUI/device or five-platform build claim. [Measured review report](change-logs/reports/native-20-notice-gap-review-20261128.json) pins the 175,561-byte inventory artifact/digest; research snapshots and their complete provenance are durable on this branch.

Next milestone: assess the components actually distributed on each requested target, prepare applicable notice/source-availability requirements and then integrate a reviewed candidate bundle. Remaining MPL/SDK/source-provenance cases, other dependency/system/font/Scripture terms, six audit warnings, native GUI/device/physical-phone tests and signing remain open. Public 2.0 readiness is false. No corpus/edition/runtime/store/canonical-feed change, merge/deploy/Release/signing/access/formal approval. This final progress commit releases only `reader-native-notice-triage-20261128`; automation remains enabled.


## Target-specific notice/source plan and dependency reachability — verified (28 November 2026)

Implementation `5c1151318004c7d83e76237296ebe5f4be4929a5` adds a locked graph inspector for Windows x64, Apple Silicon/Intel Mac, Android ARM64 and ARM64 iOS simulator. It runs Cargo 1.92 on the Ubuntu CI host with explicit default+custom-protocol features, normal edges and normal+build edges, excluding dev edges. Every graph package/version maps to a checksum-verified original archive; malformed output, unknown identities and failed Cargo commands fail instead of becoming absent results. Raw graphs, complete package/source-archive mappings, the 36 notice cases, MPL cases and warning cases are retained with hashes.

Actual inventory run 46122082489/job 140908574169 passes all 18 fixtures (7 archive, 6 pinned-review, 5 target-graph) and ten Cargo tree commands. It freshly verifies all 482 original archives and prior snapshot/case provenance, with the unchanged lock SHA-256 `a7b91d8424dc32d6abd04e0e744dd4b583fd103d0c8883f8f513e063219ad498`. **All six retained audit-warning packages are absent from all five measured normal+build graphs.** This is scoped target/feature reachability evidence, not removal of lockfile warnings or a universal Linux-only dismissal; other features/hosts/targets still require checking.

**All five declared MPL packages occur in every normal graph.** Normal graph counts excluding the project are 218 (Windows), 223 (each Mac), 230 (Android) and 229 (iOS simulator), plus 14 additional build-edge-only packages per target. Reachable original notice cases are 7/13/13/7/18 respectively, with a union of 28 of the original 36 identities. No gap is erased from archive history. Cargo graphs include procedural macros and are not actual linked-binary/shipped-file inventories; build-only reachability does not exclude generated code/data from a distribution.

[The source/notice requirements plan](editor-notes/research/native-target-source-plan-20.md) requires actual candidate file/link assessment, applicable full notices/licence choices, identified MPL covered source/modifications and durable source availability, plus separate SDK/native/system/npm/font/Scripture inventories before integration into a public candidate. Bare source URLs and this graph do not complete source-availability obligations. [Measured target report](change-logs/reports/native-20-target-rights-20261128.json) pins all target results, eleven graph/report hashes and artifact 15253673254 (281,072 bytes, SHA-256 `f55f7f6a6f844e72f23723f92903ef3dd5f495faa074a8a2ecd80d418cf30130`). TARGET-RIGHTS.json SHA-256 is `87762588662be993494f10783780c83696b184160d51df4315508a5dc9eb8a25`.

Actual project/browser run 46122082439/job 140908633220 passes quiz source/state and independent host/two phone-size clients/PIN/reconnect, 84 baseline+116 incoming source/hash checks and inherited mobile/desktop fonts/actions/highlights/Notes/PNG/Compare/prayers/offline. Native scope run 46122082429 skips unchanged application/lock builds; no new platform build or native GUI/device claim.

Next concrete milestone: prepare the native candidate notice/source bundle alongside actual shipped-file assessment, addressing the applicable MPL/SDK/provenance cases. Native GUI/export/share/clipboard and physical devices/phones still require tests. Public 2.0 readiness remains false. No corpus/edition/runtime/store/canonical-feed change, merge/deploy/Release/signing/access/formal approval. This final progress commit releases only `reader-native-target-rights-20261128`; automation remains enabled.


## Actual reproducible native dependency source-review bundle — verified (28 November 2026)

Implementation `6c4497be409ea6a15ea052915d4d104301fd180c` packages actual original dependency sources, not just upstream links: all **482 external locked .crate archives**, 71,287,316 original archive bytes, retained verbatim alongside archived notices, the 36-case review register/12 unique pinned upstream texts, five target graphs/checksums, eight selected native host/project source/licence files and an explicit scope README. BUNDLE-MANIFEST.json records every bundled path/byte count/SHA-256. This is a conservative dependency-source review sidecar, not a complete buildable app/SDK/font/Scripture/npm/system distribution.

Actual inventory/source-package run 46126650175/job 140922607440 passes all **25 fixtures** (7 archive, 6 pinned evidence, 5 target graph, 7 new source bundle). Each original source is rechecked against the complete current external lock and archive inventory; source/lock/target identities and pinned-review evidence must match. The new packager rejects changed/missing archives and stale identities, while the ZIP verifier rejects modified, extra/missing/duplicate/unsafe members and false clearance flags. Actual output is opened and every manifest entry's bytes checked. New local seven-test fixture suite also passes.

Two real builds are **byte-identical: 73,659,045 bytes / 520 files**, SHA-256 `daa01dbe6dc7f8c33cd825db767e63f8ec528cd4e3e291a3fa3262a896d3f7c6`. Stored ZIP compression, fixed timestamps/order/permissions preserve reproducibility and original source bytes. Review artifact **15255199795** is 73,659,267 bytes (outer artifact ZIP), digest `fa2d2ccbc19d783ce6d172a41ec52582ea44fee35e87a49bab8fddcd42907b64`. [Measured report and both immutable artifact identities](change-logs/reports/native-20-source-bundle-20261128.json); [scope/reproduction notes](editor-notes/research/native-dependency-source-bundle-20.md).

The source ZIP's actual file inventory is verified, but **native installer/app/APK/simulator shipped-file/link/generated-component assessment is not yet completed**, and this sidecar is not automatically integrated into product notices. All 36 original conventional-notice gaps and SDK/licence/source-availability questions remain explicit; no licence alternative or copyright holder is invented. A 30-day review artifact is not a completed durable public source-availability mechanism. The five MPL crate sources are included verbatim, but applicability, actual covered files/modifications, required notices and durable source availability still need assessment against the intended distribution.

Actual project/browser run 46126650173/job 140922674143 passes five quiz source/state tests plus actual host/two phone-size clients/PIN/reconnect/offline, 84 baseline+116 incoming/85 original packs/232 source-display archive checks and retained fonts/actions/highlights/Notes/PNG/Compare/prayer regressions. Native scope run 46126650176 skips unchanged app/lock builds; no new platform/native GUI/device success inferred.

Next concrete milestone: inspect actual native artifact contents and integrate applicable locally accessible notice/source material, retaining the remaining SDK/provenance and durability limits. Native GUI/export/share/clipboard and physical-device/phone tests, signing and public release remain separate open work. Public 2.0 readiness is false. No corpus/edition/runtime/store/canonical-feed change, merge/deploy/Release/signing/access/formal approval. This final progress commit releases only `reader-native-source-bundle-20261128`; automation remains enabled.


## Actual five-platform native package contents — verified static evidence (28 November 2026)

Owner `reader-native-artifact-inspection-20261128` acquired the ordinary expected-head guard at `5dc766390b6c590fdc40fa2ff076907403b818dd`. Local direct transfer of an old Mac artifact hit URLError; additional-network execution stalled and was interrupted. No local archive contents were claimed inspected. This same owner continued in this chat using fresh build-machine inspection, without changing workflow access permissions. Initial inspection implementation is `e74f0b378d914d90472f0532eb087818794943a8`; final source `b99dec8328314bc4845a573043fac982cb4056bc` adds inspector-aware CI scope and product/Cargo executable-name handling. No native app/Rust/lock/reader source changed.

Actual native run **46135550472** passes Windows x64 NSIS, Apple Silicon/Intel Mac apps, Android ARM64 debug APK and ARM64 iOS simulator builds plus static inspections of those actual output bytes. Complete package-inspection JSON is included in each immutable artifact. Regular APK/tar members are byte-hashed; safe path/duplicate checks and original package hashes apply. Apple Info.plist identifier `org.kimble365.parallelbiblereader` and version `2.0.0` match. Actual main executable headers show Mach-O64 CPU 16777228 (Apple Silicon and iOS simulator), 16777223 (Intel Mac); APK has 933 entries and ELF64 machine 183 in its ARM64 Rust .so. Mac tar archives have three non-directory members each; simulator tar has ten. Links are recorded without dereferencing or extracting files. No application is launched.

Windows inspection runs 7-Zip's technical payload listing without launching the installer and requires the expected native executable name. Its report retains that listing and installer identity; summary members=0 is listing-only mode, not zero payload files. Installer MZ/stub identity does not establish payload architecture and no per-payload-file hashes are claimed. Seven meaningful package-inspector fixtures pass locally and on desktop CI; three Rust unit tests pass on Windows/Apple Silicon, while Intel Mac cross-architecture test execution remains skipped by prior policy. [Measured package/binary/outer-artifact identities and limits](change-logs/reports/native-20-package-inspection-20261128.json); [inspection method](editor-notes/research/native-package-inspection-20.md).

Android exposes five loose FastDoubleParser/AndroidX/bigint licence/notice paths, confirming that Cargo notices do not cover every native/Gradle/system component. No loose notice path appears in the Mac/iOS tar member list, but embedded/compressed Tauri frontend resources are not decoded, so this is not proof that embedded notices are absent. Product notice/source access integration, actual linked/generated-component and SDK/licence applicability review, durable source availability, native GUI/export/clipboard/share and physical-device/phone checks remain open. All outputs are unsigned desktop/debug APK/simulator review builds, not signed public or physical iPad releases.

Project run **46135550531** first failed in unchanged `tests/verse_media_128.py:30` waiting 30 seconds for a service-worker controller during offline PNG testing (job 140950002344). The exact same source was rerun once; job **140957842641** passes the complete suite, including PNG/offline, 84 baseline+116 incoming edition/source/85-pack/232-archive checks, five quiz tests and independent host/two phone-size clients/PIN/reconnect, fonts/actions/highlights/Notes/Compare/prayers. Actual failed and successful logs were inspected. The initial timeout's root cause is not established or claimed fixed; retain the observation for stability investigation. No runtime/test source was changed to hide it.

Next concrete milestone: integrate locally accessible native notice/source material with applicable component/SDK/provenance and durability review. Public 2.0 remains unready. No corpus/edition/rights/runtime/store/canonical-feed change, merge/deploy/Release/signing/access/formal approval. This final progress commit releases only `reader-native-artifact-inspection-20261128`; automation remains enabled.


## 2026-11-29 — four visible parallel texts; user RK replacement pending

Code **a783788220b4188b29102f048fc5e27e81f0c589** retains the four-column correction
and removes the explicitly rejected CrossWire RK candidate from the active snapshot.
Independent source mode formerly auto-fitted 290px tracks in a 1200px body: even at
1440px the first three panels started at y=298.03 while the fourth began at y=6858.63.
It now uses the selected-slot count; source numbering remains independent. Shared verse
alignment remains unchanged. Phone stacking at <=650 CSS px is retained.

Fresh Chromium geometry tests pass all 16 viewport/layout cases at 1440/1280/1024/820/
768/744/667/390 CSS px. The complete 2.0 reader_119 browser regression passes (alignment,
source modes, Finnish quotes, gzip fallback, Japanese ruby/copy, Notes/tracker and offline).
Source verification passes: 84 unchanged baseline records + 116 incoming identities,
85 exact original packs, 2,431,331 rows and 232 intact original source/display archives.
Catalog/directory/loader/verse text/actions/index/licence/package inputs are byte-restored
to the pre-RK baseline. Current installed count remains **200**. No source bytes or user
stores in that baseline were replaced or migrated.

User explicitly released interrupted guard reader-native-local-notices-20261128; the
release and new guard writes succeeded, as did ordinary Git fast-forward pushes. The
user confirms project-specific non-commercial Raamattu Kansalle permission and identifies
their association/editor/translation roles. The association page names Kimmo Leino as
editor; no registry/other-role verification is claimed. Permission is recorded in
editor-notes/research/raamattu-kansalle-permission.md.

The user then explicitly rejected CrossWire RK because of errors and will supply a
better text. **Do not use/re-add CrossWire FinRK. Await the replacement file.** The
candidate introduced in 25cbf88 and test-only correction 5a015d3 are superseded by
this removal: runtime packs, original candidate archive/export, importer and catalog
entry are absent in the current snapshot. Earlier commits/review artifacts remain
historical, not accepted deliverables; no forced rewrite was performed. The earlier
candidate package exercise is not validation of the final source choice.

Measured report: change-logs/reports/four-columns-and-rk-source-pending-20261129.json.
New revision CI is pending; this record does not claim new native/compiler/device or
release verification. Public 2.0 remains unready; native local-notice/source integration
and device gates remain open. Preserve the earlier prepared notice patch for later review.
This final progress commit releases only reader-four-columns-rk-20261129. No merge,
deployment, signed/public Release, access change, canonical feed edit or formal approval.


## 2026-12-01 — save recovery and native local-notice progress

The user explicitly requests fixing the failed GitHub save. This same chat saves
its pending native-notice evidence and releases only reader-native-local-notices-20261129.
No elapsed-time inference or other owner's guard takeover. Code stays pinned at
1a55f0b8838fb3e378552eeef3d089b6922c9fd3.

Native-only local licence texts and checksum-verified original source exports cover
482 Cargo archives / 71,287,316 bytes, staged as 503 assets. Windows autocrlf and
cached-shell link exposure were corrected and tested. Prior inspected project run
46287779640 and native reader/audit jobs in 46287779525 pass, as do Windows,
Apple Silicon/Intel Mac and iOS simulator review builds. Android job 141424383534
failed; its log returned 404 BlobNotFound, so cause and current APK remain unverified.
These are prior measured results, not newly executed device tests. Embedded native
frontend resources were not decoded. GUI/device/export, component/SDK applicability,
36 rights cases and durable distribution source availability remain open. No 2.0
public release readiness, signing or distribution clearance is asserted.

The existing hourly automation starts 'Jatka työ valmiiksi.' Routine inspected and
tested development work proceeds without Go; platform approval policy is unchanged.
Merge/deploy/signing/publication/access/formal PR approvals retain separate consent.
RK is already handled by another session: OneWay main 75d713a777a59d3c646314007f9f98c4e4ad7ed5
FINRK.rich and parallel main 6a90e1775edc62d14854416701ac6c8912c6714a texts/rk2012-v001.
This supersedes earlier await-file notes; no duplicate intake or CrossWire text here.
The 200-edition development catalog, source bytes, Rust app/lock and user stores are
unchanged. Next: recover Android compiler evidence/current APK, then existing native
GUI/device and component/SDK notice gates. Measured report:
change-logs/reports/native-local-notices-integration-20261201.json.


## 2026-12-01 — Android failure recovered as runner communication loss

Official GitHub check annotation for job 141424383534 states: “The hosted runner
lost communication with the server.” It lists process termination, CPU/memory
starvation and blocked networking as possible causes, not a determined diagnosis.
The old job log still returns 404 BlobNotFound. No Rust/compiler defect, OOM or
network root cause is inferred. Evidence is retained in
change-logs/reports/android-runner-recovery-20261201.json.

Requested one Android-only rerun via the job API on the identical source
1a55f0b8838fb3e378552eeef3d089b6922c9fd3. Run 46287779525 attempt 2, Android
job 142973907490, is building at the final check; no current APK success asserted.
Next run must inspect this existing job's completed logs and original package
identity before considering another attempt. No duplicate rerun was started.

Fresh local CI scope assertions pass with its required GITHUB_OUTPUT environment;
all seven package inspector fixtures pass. Documentation-only changes select no
native jobs. App/workflow/Cargo/source/user-store bytes are unchanged. No new
browser/native-device success is claimed for this diagnostic-only work. Existing
rights/device/release gates remain open. This progress commit releases only
reader-android-recovery-20261201; public 2.0 readiness remains false.


## 2026-12-01 — bounded Android diagnostics after repeated unavailable logs

Attempt 2 Android job 142973907490 failed on source 1a55f0b8838fb3e378552eeef3d089b6922c9fd3;
its log also returns 404 BlobNotFound. The first attempt's official annotation records
runner communication loss. No compiler defect, CPU/memory starvation or precise
underlying cause is inferred from timing or missing output. No further identical
unmodified retry was started.

Diagnostic code 1f7f1ee6fcaaa948ed33dd1802f43e4462c4e8f9 preserves the original Android command and its
nonzero status through tee, captures source identity, build log, result exit codes
and 30-second memory/load/disk/process-name snapshots. A 35-minute TERM/30-second
KILL budget inside a 40-minute step leaves time for an always-run diagnostic upload.
This budget gathers evidence; it is not a claimed application/performance fix. A lost
runner can still prevent upload. No environment/credential values are collected.

Four real-shell fixtures verify success/output/source identity, compiler failure
status, bounded timeout with partial log and invalid limits. Seven existing package
inspector fixtures, Bash syntax, diff checks and actual workflow Android-only scope
pass locally. Fixtures exposed a missing host /usr/bin/time and inherited monitor
output pipe; Bash time and redirected monitor streams pass the same checks.

Native run 46767415965 and project run 46767415950 are pending on that source.
Next inspect this existing native run's Android diagnostics/compiler logs and any
actual APK/hash/ARM64 inspection. Do not duplicate the run or mark the APK passing.
App/Rust/lock/Scripture/user stores and other platform job definitions are unchanged.
No new native GUI/device/browser success or public release readiness is claimed.
Evidence: change-logs/reports/android-build-diagnostics-20261201.json. This final
progress commit releases only reader-android-diagnostics-20261201.


## 2026-12-01 — Android diagnostic build and actual APK verified

Source 1f7f1ee6fcaaa948ed33dd1802f43e4462c4e8f9, native run 46767415965 /
Android job 143071975080 succeeds. Actual logs show both Rust dev compilations
finishing (5m14s and 2m55s), one APK and 623.189 seconds build wall time. The four
real-shell diagnostic fixtures pass on the builder. Other native jobs are skipped
by Android-only scope; earlier four-platform evidence stays attributed to its source.
The earlier lost-runner failures' underlying cause remains unknown; a successful
run is not proof of a compiler fix, memory diagnosis or network diagnosis.

Actual APK app-universal-debug.apk is 490,311,531 bytes / 933 members, SHA-256
e0418e908c379103daff9d766d7b477115da697df3cfd68fbc0698933253ae58.
The actual ARM64 Rust library is ELF64 machine 183, 482,972,160 bytes, SHA-256
39c3046397a05e5a2154904e29e0432819f266408af592800f0654b9b9e39be2.
Outer APK review artifact 15552405305 and diagnostics artifact 15551805819 have
separate sizes/digests in change-logs/reports/android-apk-verified-20261201.json.
Static inspection finds five loose Android/native notice paths. Embedded Tauri
frontend resources are not decoded and the native app is not launched. The diagnostic
artifact is retained with its immutable digest; resource snapshots were not downloaded
or interpreted here. Original 482 archives/71,287,316 bytes and 503 notice assets verify.

Full project run 46767580706/job 143072425173 on documentation descendant 6a064489
passes; actual logs confirm four-text desktop/tablet/mobile, quiz host/two phone-size
clients, 84+116 editions/85 exact packs/2,431,331 rows/232 original source-display
archives, Notes/offline/fonts/actions/PNG/Compare/prayer library. Initial project run
46767415950 was cancelled by subsequent documentation concurrency, not claimed passing.
Fresh local four diagnostic and seven package inspector fixtures plus Bash syntax pass.

This closes the current Android compiler/APK verification blocker. Next existing gate:
actual shipped/generated-component and native/system SDK notice applicability, plus
native GUI/physical-device export/clipboard/share and durable source availability.
All outputs remain review builds; signing/public/physical iPad release and overall
2.0 readiness are not established. No corpus/lock/app/store/canonical-feed change,
merge/deploy/access/formal approval. Release only reader-android-apk-verification-20261201.


## 2026-12-07 — Guard storage recovered; artifact access blocker

Expected-head fast-forward guard acquisition succeeds again at b7f15e25d219348ffb452adad0bb684455050f1c. Seven existing local package-inspector fixtures pass (0.006 seconds). Actual Android artifact 15552405305 remains unexpired, 490626027 bytes, digest sha256:7ea0c539f613130d3ec4a0a37d240ede2d08257d56606fa2e334a3572eda157f, source 1f7f1ee6fcaaa948ed33dd1802f43e4462c4e8f9. The provider returned a download reference, but its actual workspace HTTP download returned 403 with additional network access; normal sandbox cannot reach proxy port 8080. No cause for the 403 is established. No APK bytes were inspected this run; shipped/generated component and SDK notice applicability remains the next unfinished milestone. No rebuild/dispatch, corpus/app/store change, merge or deployment. Release only reader-shipped-components-20261207-k. Report: change-logs/reports/native-artifact-access-20261207.json.


## 2026-12-07 — APK access restored and actual component assessment

Fresh provider reference download succeeds locally: 490626027 bytes, exact outer SHA-256. Expired signed-link retry reproduces HTTP403. Direct API302 works but the workspace proxy refuses CONNECT to redirected Azure storage. No access/policy change. Added narrow read-only immutable-artifact workflow with fresh download, exact outer/inner hashes and actual readelf/nm/DEX class-definition/aapt2 inspection; no rebuild/deploy. Code 0fd160184654d3f4195e70fb5dbf832a2a443dd3, run47887220192/job146867449252 succeeds; six fixtures pass, actual logs read. Earlier run47886571464 rejected legal R8 hyphens; corrected with regression fixture and verified. Local actual report matches CI except runner aapt2. Full project run47887220043/job146867534475 succeeds; browser/source logs inspected.

Actual APK: 933 entries; 10DEX/9445 defined classes; 50 markers; five original notice files; one ARM64 .so with five Android system dynamic dependencies. Actual compile/target37/min24, AGP9.3.1; setup SDK35 did not pin effective settings. Original tauri2.12.5 library declares compile36/min21. FastDoubleParser NOTICE says MIT but its LICENSE bytes are Apache2.0; original Jackson2.15.3 source NOTICE independently states shaded MIT attribution. Both originals/provenance preserved, no invented licence choice. Five MPL prefix searches find no named definitions, not proof of no inlined/generated/embedded content or an exemption. Existing 36-case register/corresponding-source duties stay open.

Android assessment completed with explicit distribution findings, not public/legal clearance. Next: shaded Java licence/source reconciliation, effective Gradle/SDK identities, product-readable notices and durable corresponding source. Native GUI/device/signing/public release remain separate. Reports: change-logs/reports/android-components-{measured,assessment}-20261207.json; research: editor-notes/research/android-apk-component-review-20261207.md. App/lock/Scripture/user stores/canonical feed unchanged; no merge/deploy. Release only reader-apk-access-review-20261207. Examiner successor work is separate and does not erase original licensing.


## 2026-12-07 — Examiner-based ReaderNumberParserRE 0.1.0

User requests an Examiner examination and separately named successor with original licences and compatibility testing. Examiner0.1.0 at E-REVELATION commit798fe90cdc0a8c680ba7051458c21bad8be31ada performs fingerprint/evidence DB/spec synthesis; oracle probes and an explicit finding ledger define the observed contract. New standalone module experiments/reader-number-parser-re uses Java standard numeric conversion plus newly written compatibility code, not copied FastDoubleParser algorithms/tables. Four renamed facades expose30 mapped overloads; six Java8-bytecode classes have no original runtime dependency. Reference is exact Jackson2.15.3 shaded JAR SHA51fab7aad51ed588482edc507fd542747936c5094d1ab76ed21ddb63b96b610d.

Code ac0720bb5581dd4ec636370451b07d082b4ad798, compatibility run47892633791: all Java8/17/21 jobs pass, actual compiler/test/artifact logs read. Each runs474093 differential comparisons and1017 independent checks. Java8/17:2566 strict malformed-hex rejections and16 exact valid-hex reference fixes; Java21:2742 strict rejections and0 valid-hex fixes. Zero unexplained mismatches, not a claim that documented differences are equal. First run47892204056 failed8 valid mixed-case reference rejections on Java8/17; two exact numeric regressions were added and classified, arbitrary differences still fail. General exception classes are compared; not all JDK message text. The legacy non10/non16 CharSequence end-index quirk is explicit and tested. No speed/allocation/all-input equivalence or Android integration is claimed.

Seven original notice/licence texts remain byte/hash verified in the successor JAR, including the exact MIT LICENSE at FastDoubleParser522be16e145f43308c43b23094e31d5efcaa580e alongside unchanged Apache/BSD/APK originals. New code uses project MIT; original rights are not renamed away. Local23,369-byte JAR SHA46ce70c093d918e33ece1f0fe7ddf81846f013f736e608a24c221ff762c6862a matches measured Java17/21 output; Java8 compiler output has its own pinned identity. Downloadable source/evidence ZIP reconstructs offline with1017 independent checks and byte-identical local JAR. Actual app browser/source project run47892633801/job146886848386 passes: baseline84+116 editions/85packs2,431,331rows/232archives, four columns,quiz,Notes/fonts/actions/media/prayer retained. Artifact/source identities and download hashes are in change-logs/reports/reader-number-parser-re-20261207.json.

This completes the requested standalone RE implementation and bounded testing, not overall2.0 public-release readiness or a binary drop-in replacement. Reader runtime/lock/APK/edition/source bytes/user stores/canonical feed unchanged; no merge/deploy/signing/publication/access change. Existing native notice/provenance/distribution remediation remains next. Release only reader-fastdoubleparser-re-20261207.


## 2026-12-07 — ReaderNumberParserRE 0.1.1 measured optimization

User Go authorizes measurement and accuracy-preserving allocation improvements. Whole String inputs/direct substrings avoid StringBuilder copies; BigDecimal ASCII grammar/exponent limits use one allocation-free pass instead of regex/Matcher and exponent BigInteger. Conversion/rounding still uses the same Java standard numeric primitives. Seven original notice bytes/rights remain unchanged. Core code 684cd7abea03d2394458a0aebbfb04a5f4f1a4d3; no reader runtime/Rust lock/APK/corpus/user-store/canonical-feed changes.

JMH1.37, Java21,3x1s warmup/5x1s measurement/2fresh forks,GC profiler,fixed256MiBheap/eight rotating fixtures: versus RE0.1.0 exact ac0720bb baseline, decimalChars212.02->114.69ns/op (1.85x;565->277B/op), decimalSlice213.03->90.06 (2.37x;565->217B/op), decimalString208.29->83.81 (2.49x;565->159B/op), doubleString144.73->104.28 (1.39x;350->232B/op). Raw fork/error/allocation/dependency/VM/source evidence is in module benchmark/. These bounded shared-host microbenchmarks are not global application/Android claims. Original FastDoubleParser remains faster for doubleString (42.39ns) and decimalChars (84.85ns); no global superiority claim.

Direct local baseline differential:474093 comparisons/30overloads, zero differences (including raw IEEE bits and BigDecimal value/scale). CI run47895521941 Java8/17/21 all pass with actual logs inspected:474093 oracle comparisons and1021 independent checks each; only the same explicitly documented0.1.0 original-library semantic differences, zero unexplained mismatches. Added syntax-before-overflow, leading-zero exponent and slice regressions. Project browser/source run47895522124/job146896904255 passes; actual logs inspected, baseline84+116 editions/85packs/2,431,331rows/232archives and existing study/UI/store regressions retained. Offline source ZIP rebuild passes1021 checks and produces the identical local JAR.

Delivered ReaderNumberParserRE0.1.1 JAR23308bytes SHAa46ff9862d498af3acb0f8f9cf0ff3185c76c601b4ed24841413cd8ceedfb757; Java17/21 CI match, Java8 compiler output separately pinned. Report: change-logs/reports/reader-number-parser-re-optimization-20261207.json. This completes the authorized standalone optimization, not app substitution, public signing/release, merge/deploy or overall2.0 readiness. Existing native distribution-remediation milestone remains next. Release only reader-parser-optimize-20261207.

## 2026-12-07 — ReaderNumberParserRE0.1.2 exact decimal double path

User requests original-algorithm study and further accuracy-preserving improvement. Inspected FastDoubleParser0.9.0 sources (Maven sources SHA2566ef08b4bf069d4f3ed7e05c9d34b2201741217d420b498a96e2f94b41e314583; dependency declared by Jackson commit80e6c424ef876f31f07d3ce12c68ecd5294fe004). Original speed comes from direct input scanners, Clinger exact operands, cached-power/full-product conversion and guarded fallback. Source-informed analysis is explicit; no upstream implementation listings or approximate mantissa tables copied, no formal independent-team clean-room claim.

Code bd2c327a82dcd45501557d2a56457f88f75f8a02 adds a newly written bounded decimal scanner: length<=18, at most16 digits, n<=2^53 and effective exponent[-22,22], one strict binary64 multiply/divide. All other cases retain JDK conversion. The inclusive2^53 endpoint is exact and justified; upstream shortcut uses n<2^53. Independent review/recompile confirms current source and Java8 ACC_STRICT bytecode match. Seven original notice hashes remain unchanged; the APK MIT-NOTICE/Apache-LICENSE discrepancy remains unresolved.

Final JMH1.37/Java21 measurements: matched Java8 source/target,3x1s warmup,5x1s measurements,2fresh forks,GC profiler,256MiBheap,18 combinations, eight reused fixtures per workload. RE0.1.1->0.1.2: short String21.50->18.47ns/op (1.16x,57->approximately0B/op); short char[]25.10->19.09ns (1.31x,106->approximately0B/op); mixed String102.85->96.82ns and char[]111.89->100.01ns. Difficult String232.52->252.08ns (about8% slower mean; error intervals overlap), difficult char[]250.90->253.50ns. Original remains faster in all six measured workloads. Raw errors/fork/GC/VM/source/dependency identities retained; no universal speedup, device/byte[]/slice-speed claim or timing CI gate. Earlier preliminary/pilot runs are retained in the downloadable source package.

Actual CI run47898733442 Java8/17/21 all pass; actual compiler/test logs inspected. Each:1021 independent checks,474093 oracle comparisons/30overloads, plus185427 additional double assertions/20572 cases, zero unexplained failures. Existing intentional hex differences remain separately counted. Project browser/source run47898733373/job146908228864 passes with logs inspected: baseline84+116 editions/85packs/2,431,331rows/232archives and Notes/fonts/actions/typography/prayer/offline/browser-store regressions retained.

Local JAR24830bytes SHA256591fe926fe564dddcb43fa6aa6eda1abe457e2e0e41279fe1b086d1b8b9b5079, identical to inspected Java17/21 CI JAR identity; Java8 compiler artifact pinned separately. Downloadable source/benchmark ZIP211033bytes SHA256555b0d5a89daa331aa23bcc27c09f6578cf795061a31c13f5c8155293585547f. Extracted ZIP rebuilds offline, passes1021 independent checks and produces the byte-identical local JAR. Report: change-logs/reports/reader-number-parser-re-algorithm-20261207.json.

Standalone library improvement completed; no reader dependency/APK/Rust lock/corpus/source-byte/user-store/canonical-feed changes, merge, deploy, signing/publication or access changes. Overall2.0 release readiness is not claimed. Existing native notice/provenance/distribution-remediation milestone remains next. Release only reader-parser-algorithm-20261207.

## 2026-12-07 — ReaderNumberParserRE0.1.3 generated powers and long decimals

User requests cached powers, faster long inputs, evaluation of prime tables/number bases, and review of OmniShell f6e9566c7049eeecc953f6781d89126a082fc170. Runtime code909580ec063a02b37fa7b617f0eeaddbbe20fb1a adds651 normalized64-bit power-of-ten intervals generated with exact integer arithmetic (Java source SHA573b4aff0773fb5f3f14659a21b82417e98f10681254dffd710ede78431e3d84). Full128-bit unsigned products and final-precision ties-to-even rounding certify both interval endpoints; uncertain results retain JDK fallback. The scanner keeps19 significant digits, tracks exponent/tail bounds, and validates discarded digits eight at a time. Powers2/5 are relevant to decimal/binary conversion; generic prime lookup/factorization is unnecessary. No upstream tables or implementation source copied. Existing short exact path remains.

Matched-target JMH1.37/Java21,3x1s warmup/5x1s measurements/2forks,GC,256MiBheap: all40 combinations validated (RE0.1.1,0.1.2,0.1.3,original;5workloads;String/char[]). Versus0.1.2,20–80-digit String314.84->161.00ns (1.96x), char[]323.12->122.95ns (2.63x), allocations638/738->approximately0B/op. Thousand-digit String14458.74->4340.75ns (3.33x), char[]14446.42->3307.73ns (4.37x), allocation6372->1169 and7420->1431B/op; original8902.09/8341.89ns makes these bounded workloads2.05x/2.52x faster than original. Original remains faster for short/mixed/20–80-digit workloads. Short String mean19.07vs18.58ns (error intervals overlap); no global improvement claim. Thousand fixtures retain two deliberately ambiguous midpoint fallbacks. All confidence errors/raw samples/source/VM/tool identities preserved. Shared-host/hot8-fixture/fixed-order/oneJDK/String-char[] limits explicit; no device/whole-reader speed claim.

Actual CI run47903900750 Java8/17/21 compilers/tests all pass with logs/artifact identities inspected. Each runs1021 independent+91299 exact arithmetic+474093 compatibility+185427 prior boundary+312848 new long/public assertions =1064688 checks, zero unexplained failures. Existing intentional hex differences remain separately counted. Actual downloaded hash-pinned JRE8/17 and installed21 also each run all1064688 assertions against the same distribution JAR successfully; local compiler isJDK21 targetingJava8. Independent scanner coverage28148 handled/322fallback across28470 cases; all651 constants,50361 unsigned products,27219 direct conversions and10472 full-product rounding cases tested. Nine main classes match independent rebuilds and the measured classes.

Project browser/source run47903900556/job146923580349 passes, actual22 PASS records inspected:84 baseline+116 incoming editions,85exactpacks/2,431,331rows/232archives; four panes,fonts,Notes/actions,Hebrew/Greek typography,quiz,PNG/Compare/prayer/offline/stores retained. No corpus/app/native/Rust-lock/user-store/canonical-feed bytes changed.

OmniShell exact snapshot inspection finds C binary64 parsing via host strtod, separate Decimal96/Big192 arithmetic, raw-bit tests and bounded subprocess orchestration; no measured parser speed advantage. Its15/7-digit .NET Decimal mediation is not the Java double contract. No Supershell source imported or licence inferred. Applied its fail-closed validation principle independently: Java8 class-target and generated-power invariant checks now use explicit exceptions under python -O. Six isolated fixtures reproduce the old class-major bypass under-O, reject corruption after the fix in both modes, and reject corrupt cached tables in both modes. Fresh normal and-O complete local verification pass; Java class/JAR bytes remain unchanged. Review: editor-notes/research/omnishell-parser-review-20261207.md. These Python guard changes follow runtime-source CI and have their own fresh local evidence; no unobserved CI success claimed.

Delivered JAR39516bytes SHA256a3c613c7294a390a5b46261f4c645884d490b67eb7eb5351ca519e9e310a0a28 (matches Java17/21 CI; Java8 compiler artifact separately pinned). Source/benchmark ZIP330610bytes SHA256d549f551e95662c7519b35c5e6aa617d146d586b4597dc7cc97ca27c963d8e2c. Final ZIP rebuilds offline with92320 checks and byte-identical JAR. Report: change-logs/reports/reader-number-parser-re-cached-powers-20261207.json.

All seven original notice files remain hash-verified; original APK MIT-NOTICE/Apache-LICENSE discrepancy still unresolved. Standalone parser milestone complete; no app dependency/APK replacement, Android/D8/device certification, merge/deploy/signing/publication/access changes, or overall2.0 completion claim. Existing native notice/provenance/distribution-remediation milestone remains next. Release only reader-parser-cached-powers-20261207.

## 2026-12-08 — Supplied release verifier adapted on isolated local development branch

User-selected adaptation/testing of supplied ZIP9edd157ba4abeac5271ccc74eff9e97d23833ea3abe269041ab4008dfa5eb130 is complete locally on codex/release-verification-fix-20261208, based on projectbfd3bbed91de50b9c8512d3de48fdea82da22295. Mainc58d79b607e826eee4e9c3bd897ad6eee16f179d still has root1.33/workflow1.30; project root remains1.27. No main merge or source/root change. Shared previous lexicon guard is untouched; no remote ref or Actions change was made.

Canonical URL is the release authority; actual static JS launcher/latest link and VERSION marker must agree. Scoped configuration rejects global/job/step/runtime overrides before browser installation. Unsupported/ambiguous launchers fail closed. Whole active release, SW declarations, transitive static shared loader roots and existing historical obligations produce2221 paths/629951723bytes. All685 old paths remain;1536 added.43 offline tests pass normally and under Python-O, including old1.33/1.30 conflict, missing/ambiguous routes, new/shared payload coverage, corruption/HTTP403 and no weakened hashes. Complete actual-file verifier execution with a labelled offline HTTP double passes; no network/browser success inferred. Preflight+inventory2.410s, offline hash simulation3.296s observed locally.

Historical preview steps/triggers/read-only permissions unchanged. Browser root-route attempt stops at localhost socket creation: PermissionError[Errno1]Operation not permitted. Actual browser/Pages verification remains unconfirmed. Report:change-logs/reports/release-verification-fix-20261208.json. Source records, rights,200editions/84baseline, stores and canonical feeds unchanged; no merge/deploy/access change. Prior native/lexicon work remains pending independently.

## 2026-12-08 — User-authorized browser retry and isolated development push prepared

User explicitly requests browser retry and GitHub push for the release-verification fix. Fresh local root-route retry again stops before app execution at socket.socket, PermissionError[Errno1]Operation not permitted. Added a narrow contents:read Chromium review workflow triggered only by code/test changes on codex/release-verification-fix-20261208. It runs43 offline tests normally/under-O, local preflight and the unchanged root_route.py, recording exact source/browser identities and logs. It does not compare the old1.27 checkout to the live1.33 Pages site. Browser CI and push are pending at this source commit; no success or dispatch is asserted. Main/project refs and the running lexicon guard remain untouched. Existing history/preview jobs and source/runtime/user stores remain unchanged.

## 2026-12-08 — Release fix pushed; actual Chromium verification passed

Isolated GitHub branch codex/release-verification-fix-20261208 now contains codeab574b7b576c7eca73ba3b18a8b60ae2571d6d5a (tree132de47bd5ebe78bb93f4e78f256a6c06e0afc90, exact local measured tree). Push used new-branch creation atbfdbase and expected-head fast-forward update; no force. Narrow read-only CI run48047715475 / job147413087903 succeeds. Actual downloaded job-log text was inspected:43 normal tests,43 under-O, preflight1.27/2221files, then actual Chromium root/archived-reader pass. Playwright1.62.0,Chromium151.0.7922.34; logged test/helper/verifier/workflow SHA256 identities equal local sources. Root query/hash/theme and original27-edition shared-data archive are verified. This is branch-local browser evidence, not live1.33Pages publication evidence.

Browser artifact16161758082 is746bytes, digestsha256:cd7f814238158c49269399bc146e5e5577e1c57b3d6d50bf9e22c9fe5bc65034; actual artifact metadata recorded, ZIP not downloaded locally. Exact source/run/job/browser/hash identities and a curated actual-output excerpt are in change-logs/reports/release-verification-browser-ci-20261208.{json,txt}. The local socket restriction remains recorded separately and was not relabelled a local pass. Final documentation changes do not match review workflow code paths, so no duplicate browser run is requested.

Main remainsc58d79b607e826eee4e9c3bd897ad6eee16f179d; project remainsbfd3bbed91de50b9c8512d3de48fdea82da22295. Shared running lexicon guard unchanged. No merge/deploy/access change, source/corpus/user-store changes or overall2.0 completion claim. The user-requested release-fix GitHub push and bounded browser re-verification are complete.
