# GOAL — Multilingual Parallel Bible Reader

Project instruction and acceptance contract. Updated 2026-10-23.

## Mission

Develop an approachable, English-interface Bible reader that helps people in India and worldwide read and hear Scripture in their own language and discover other translations. It must work without a ChatGPT account, on Safari, Chrome and Edge, on phones and computers. Keep ordinary reading simple; put cataloguing and technical details behind optional controls.

Treat this document as the continuing development brief. Complete work in reviewable, tested, numbered increments. Preserve source text and report what is installed, experimental, unavailable, or still under investigation accurately. Do not describe this roadmap as functionality already delivered.

## Baseline and release policy

The production application is the repository root: https://kimble-365.github.io/-parallel-bible-reader/ . The current catalog contains 27 text editions, including separate Arabic-script and Devanagari Urdu editions. The current reader supports three displayed editions, mechanical Latin forms and independent external audio links. A SQLite source database already exists in the authoring workspace; the published reader uses static per-book JavaScript data.

The first separate development release is **1.1**, the John 3 Hindi/SAB pilot under `sab-hindi-pilot/v1.1/`. It was built and locally tested; do not claim a public deployment until GitHub Pages delivery has been checked. The next development release starts at **1.2**, then 1.3, 1.4, etc. Record a version in the UI, metadata, source notes, changelog and ZIP filename. Tool versions, such as SAB 14.7, are different from application versions.

Keep each release in its own directory and retain its URL. Isolate experiments from production until validated. Preserve the current production reader and offline ZIP. Publish only reader material; exclude Biblical Encyclopedia material. Use the existing GitHub repository. Maintain a version history, deployment status and rollback path. Do not silently replace an earlier numbered release with a substantially different implementation.

## Retain earlier requirements

- Original text, Latin transliteration and combined reading; Finnish KR33/38 and English WEB comparisons, subject to documented distribution rights.
- All existing Indian editions, book/chapter navigation, edition-aware sharing, remembered location, bookmarks, text size, quiet reading mode, short book guides and the seven-reading beginner path.
- Papyrus Yellow, Blue and Brown, each with Light and Dark options.
- Account-free public access and an extract-and-open offline ZIP where technically feasible. Preserve file-based operation with a static fallback if a richer browser backend requires HTTPS.
- Bible.is listening choices and source/edition information. Hindi Revised Version availability remains an edition-specific research task; do not silently substitute Hindi IRV or infer an exact recording match from language alone.
- USFM source export and a documented e-Sword import/export path where the target module format and text rights allow it. Do not label generic text as an installable e-Sword module.
- Scripture App Builder remains a companion experiment. Compare actual native/web capabilities with the existing reader; SAB's current browser template does not implement parallel text layouts. The custom pilot preview must be identified separately.

## Four independent reading slots

Implement numbered slots 1–4 with an edition selector and an explicit `None` choice in **every** slot. Slot order is stable: disabling slot 2 must not rename or replace slot 3. No automatic filling after a user clears a slot.

Allow any subset, including all slots empty. If all are empty, render no Scripture panes or stale results, stop text-driven navigation/search work and show a brief `Choose a translation to start` message. The catalog remains reachable. If slot 1 is empty, an enabled slot can provide passage availability without being moved into slot 1. Keep the passage reference separately from the chosen editions.

Acceptance examples: `[A,B,C,D]` shows four; `[A,None,C,None]` shows slots 1 and 3; `[None,None,C,None]` shows only slot 3; `[None,None,None,None]` shows no passage. Never assume an always-present primary edition in rendering, bookmarking, search, sharing or restoring preferences.

A cleared slot contributes no hidden column, search result, download or audio match. Distinguish a disabled slot from an enabled edition that lacks a verse or book. Keep verse ranges, omissions, differing numbering and canon differences explicit; never invent alignment by row position. Shared URLs and saved state must round-trip all four slots, their display forms and intentional empty choices. Migrate existing three-selector preferences without losing data.

## Text forms and universal transliteration architecture

Keep three concepts separate:

1. **Original**: the edition's actual source script and exact wording.
2. **Text transliteration**: a named, versioned mapping of written forms to another script. Explain ambiguity and information loss. Transliteration is not translation.
3. **Pronunciation / spoken form**: a language-, dialect- and pronunciation-tradition-specific phonemic or phonetic rendering. Offer IPA and, where validated, a practical readable Latin representation. Identify whether it is phonemic `/.../` or phonetic `[...]` and document the convention.

Formal versus colloquial vocabulary and grammar are not merely pronunciation differences. A colloquial rewording is a separately identified translation/adaptation with its own editorial review and rights, never a silently generated Scripture form.

Each edition exposes only forms supported for that specific language/script/variant. Allow written transliteration and/or pronunciation independently, beside the original. Preserve an optional unreviewed experimental mode with a clear label; do not default readers into speculative pronunciations.

Build a common conversion interface with language-specific adapters, rather than promising one accurate character map for all languages. Adapters declare source language/script, target script, scheme, dialect, vowel policy, normalization, reversibility limits, engine/rule version and quality status. Cache conversions by source checksum and adapter configuration. Transform text nodes only: never USFM markers, verse identifiers, references, metadata or unrelated-language quotations. Maintain mapping back to source spans for search highlighting.

Evaluate ICU, Aksharamukha and indic-transliteration for written-script conversion, with pinned versions and compatible distribution licenses. Evaluate pronunciation dictionaries, language-specific grapheme-to-phoneme tools, validated lexicons and recorded native speech for pronunciation. A TTS phoneme stream or automatic speech recognition transcript is an estimate, not proof of a correct spoken form. Assess language support and licenses separately for each engine/model/dataset. Do not make online AI APIs a requirement for ordinary reading.

### Urdu priority

Support the **Perso-Arabic Urdu script** (`Arab`, RTL) and **Devanagari Urdu** (`Deva`, LTR), with explicit choices to:

- Keep each edition's original script.
- Convert the *same edition* to the other script, where an adapter exists.
- Produce orthographic Latin transliteration from either script, identifying the source.
- Offer a pronunciation form only when language-specific reconstruction/review supports it.

Do not describe an already Arabic-script Urdu text as a translation into the Arabic language. Do not claim that the existing two Urdu editions are identical editions in different scripts. Record edition provenance and compare only genuinely paired source material when assessing conversion quality.

Perso-Arabic Urdu often omits short vowels. Arabic-to-Devanagari, Latin and IPA output cannot reliably recover them from letters alone. Preserve uncertainty and use a reviewed dictionary/context layer when available. Devanagari spelling is also not a complete phonetic transcript. Test Urdu-specific consonants, aspirates, retroflexes, hamza, nasalization, izafat, vowel signs, punctuation, Arabic/Persian letter variants and mixed RTL/LTR text. Use Unicode bidi isolation, not manual string reversal.

### Hebrew and Greek

Investigate and import a licensed Biblical Hebrew Old Testament and Koine Greek New Testament. Preserve source orthography, vowels/diacritics, Hebrew cantillation where provided and Greek accents/breathings. Record editorial text tradition and versification. Do not label a modern-language translation as an original-language edition.

Provide named orthographic Latin schemes. A spoken option requires an explicit tradition, such as Modern Israeli versus a specified reconstructed Hebrew tradition, or a specified historical Koine reconstruction versus Modern Greek reading. Do not present competing reconstructions as a single certain pronunciation. Preserve original pointing/accents independently from simplified search forms.

## Catalog and language discovery

Keep the reading dropdowns compact: a curated **Popular translations** list plus user favorites/recent choices, clearly distinguished from usage statistics. Include a prominent `Browse all translations` action for each slot.

Create a dedicated translation directory (`translations/` as a user-facing route or static directory; catalog metadata may live separately from book payloads). Support combined filters for language family/group, language, dialect/variety, script, country, continent/region and Indian state/territory. A language or dialect may belong to multiple geographic areas. Russia, China and India are country/region filters, not language families; Russia spans Europe and Asia. Preserve self-identification and alternative names without treating disputed language/dialect labels as settled facts.

Search English names, native names, aliases, transliterated names, ISO codes and dialect names. Rank exact language/code matches first, then aliases/prefixes, then optional typo-tolerant results. Provide keyboard access, meaningful screen-reader labels, visible counts, reset filters and a clear empty state. A chosen entry returns to the requested slot, without changing other slots.

Use Bible.is as a reference for discovering languages and recordings, with an independently designed interface that improves aliases, script/dialect distinctions and geography filters. Do not copy its branding or infer catalog coverage from a screenshot.

### Identity, classification and metadata

For every language/edition record store stable internal IDs, native/English names, ISO 639-3 where applicable, BCP 47 language tags, ISO 15924 script code, dialect/variety, text tradition, direction, source, rights, version, canon, coverage and verse system. Represent original-language/ancient codes and macrolanguages carefully; do not force every provider code into a modern ISO code.

Honor the user's request for **United Bible Societies (UBS) classification** by recording actual UBS/DBL identifiers and provider language labels when available, with source and retrieval date. USFM book identifiers are UBS-origin scripture structure identifiers, not a genealogy of languages. Do not invent a universal UBS language-family taxonomy. Keep ISO identifiers, provider IDs and genealogy separate. For language families use an explicitly cited classification source, such as a suitable Glottolog dataset, checking its license and version; flag uncertain mappings. Map providers rather than replacing their native identifiers.

## Global acquisition research

Build an evidence-backed inventory by region before importing. Include Europe, Africa, Asia, Russia, Australasia, China, South America and North America. Regions overlap deliberately; do not double-count an edition. Distinguish translation count from language count and from script/dialect variants.

Prioritize current Indian users and requested languages, then Biblical Hebrew/Greek and European/Uralic coverage, then expand globally. Audit North Indian gaps such as Awadhi, Bhojpuri, Braj, Maithili, Magahi, Kashmiri, Garhwali, Kumaoni, Ladakhi and Rajasthani varieties. Existing availability is not proof that every requested language is installed.

Explicitly cover European Germanic, Romance, Slavic, Celtic, Baltic, Greek, Albanian and Armenian branches of Indo-European; Uralic; Basque; Maltese/Semitic; European Turkic; and Caucasian language families where geographically relevant. Separate classification from residence or official status.

Give Uralic languages a dedicated browsing group and separate subgroups. Investigate Finnish, Estonian, Karelian, Veps, Livonian, Votic, Ingrian, Võro/Seto status and identifiers; individual Sámi languages; Erzya, Moksha, Meadow/Hill Mari, Komi varieties and Udmurt; Hungarian, Khanty and Mansi; and Samoyedic languages such as Nenets. Do not collapse these into Finnish dialects or equate all Uralic languages with the narrower Finnic branch. Include languages only at a source-supported granularity.

For each candidate record: region; language/variety/script; provider edition ID; source URL; checked date; OT/NT/books/chapters; USFM or convertible source; text rights; adaptation rights; audio rights; source-to-audio edition match; timings; download/API requirements; quality; and import status. Status values should distinguish `candidate`, `metadata verified`, `text verified`, `audio link verified`, `download permitted`, `imported` and `unavailable/unknown`. Never convert a candidate list into installed UI choices.

Investigate eBible, Scripture Earth, Bible.is/Bible Brain, Bible societies and other legitimate providers. Human recordings, text, video, timings and phonetic text are separate assets. Availability for listening does not imply download, redistribution or transliteration permission. Include a smaller correctly licensed inventory before pursuing an unsupported claim of global completeness.

## Audio and spoken text

For every edition track language/variety, script-independent audio identity, narrator/source, edition, canon/chapter coverage, streaming/download rights, format and timings. Link to verified listening options when embedding or redistribution is not allowed or credentials are absent. Never expose private Bible Brain credentials in static GitHub Pages assets.

Require an exact text/recording match plus verified timings before synchronized verse highlighting. If audio is another translation, state that clearly. Show NT-only and incomplete coverage before opening a link; never silently redirect an absent chapter as if it were available.

Record whether a spoken transcript or phonetic transcription actually exists. Audio alone is not a ready-made phonetic text. Separate native human recordings, synthesized demonstration speech, automatic transcripts and reviewed pronunciation resources. Allow phonetic reading and listening independently. Provide playback speed and passage links when the source supports them, without fabricated controls for an external player.

## Storage, USFM and search

Use **UTF-8 USFM** as an interoperable source/import/export format. Unicode supports Indian scripts, Urdu, Hebrew and Greek; correct display additionally requires suitable fonts, shaping and bidi handling. Preserve raw source bytes/checksums and full structured content, including notes, headings, poetry, verse bridges and milestones. A lossy plain-verse extraction is not a replacement for archival USFM.

Use **SQLite as the authoring/normalized catalog and text database**, with a repeatable import/export pipeline and FTS5 indexes where available. Reuse/migrate the existing source database rather than rebuilding blindly. Keep original text distinct from derived forms, pronunciation hypotheses and editorial prose. Store versioned transformations with provenance and alignments. SQLite UTF-8 can store these scripts, but database support alone does not ensure good tokenization or rendering.

For published GitHub Pages, benchmark a worker-based SQLite/WASM reader with per-language/edition downloads and caching against the existing per-book static delivery plus precomputed indexes. GitHub Pages cannot run a server-side SQLite service. Do not ship the whole world corpus on startup. Retain a static offline fallback for extracted ZIP use, since WASM, workers, service workers and persistent browser storage have different local-file restrictions. Choose based on measured size, startup time, search latency and supported browsers; record the decision.

Search **every currently visible slot and visible form**, across the union of their available books, with chapter/book/all-books scopes. Index original, orthographic transliteration and validated pronunciation separately; query only enabled views. Do not let the first edition's canon or book list exclude a book present in another visible slot.

Provide Unicode-aware exact search and optional forgiving matching. Preserve originals while maintaining normalized search keys. Handle combining marks, Indic matras/nukta/virama, Urdu/Persian letter variants, optional Hebrew pointing and Greek diacritics under language-specific policies. Do not strip all marks globally. Evaluate segmentation for Chinese, Japanese, Thai and other texts without whitespace; FTS5 unicode61 is not a universal word segmenter. Validate the tokenizer with real queries per language/script.

Each result identifies slot, edition, form and verse, and highlights the source span correctly. Group repeated hits without losing edition identity; cancel stale searches on view changes; paginate large results. Build and version indexes reproducibly; invalidate them when source or adapter changes. With all slots disabled, no hidden-edition search occurs.

## Delivery sequence

1. Finish and verify delivery of pilot **1.1**; retain its independent URL and accurate limitations.
2. **1.2:** four independent optional slots, empty-state behavior, shared/persisted state migration and search over the visible-book union. Measure and fix regressions before catalog expansion.
3. **1.3:** popular/favorites selectors, browse directory, language/variety/script/geography metadata and validated classification mappings.
4. **1.4:** Urdu script adapters and written Latin forms with ambiguity notices, small reviewed fixtures and source provenance. No unsupported pronunciation claims.
5. **1.5:** licensed Hebrew/Greek imports and named transliteration traditions; initial European/Uralic inventory and verified audio links.
6. **1.6:** pronunciation adapter pilot for a language with suitable reviewed resources, dialect selection and a clear unsupported state for other languages.
7. Later numbered releases: validated global imports, search/storage benchmarks, offline caching, optional e-Sword export and further audio synchronization only where permitted.

This sequence is a default implementation plan, not a statement that the features already exist. Adjust boundaries when evidence warrants it, recording the new release scope. Complete each release's actual committed scope before claiming it delivered.

## Acceptance and verification

- Test all 16 slot enable/disable combinations, including slot 1 absent and all absent; assert no stale panes, implicit replacement or hidden-edition searches. Test migration and URL restoration with empty values.
- Test same-script and mixed-script reading at phone/desktop widths, keyboard-only use, Arabic/Hebrew RTL with Latin/numbers, accessible controls and every retained theme.
- Use independently reviewed language fixtures, including Urdu vowel ambiguity and Indian combining sequences. Avoid validating transliteration only by round-tripping through the same engine.
- Test indexed queries against expected verses in every displayed form, including a book absent from slot 1, and removed slots producing no matches. Test verse bridges and differing canon/numbering.
- Validate USFM parsing/export, original text checksums, attribution and rights per asset. Verify book/chapter counts and avoid claiming a full Bible for an NT edition.
- Run appropriate build and browser checks. Test Chromium and, where available, Safari/WebKit and Edge; report actual coverage instead of claiming all three were tested.
- Check account-free HTTPS deployment and extracted offline ZIP independently, including absent internet, blocked storage and failed audio sources. Preserve progress/bookmarks where supported; explain local-only storage.
- Before publishing, verify the exact numbered artifact, source/license manifest, absence of secrets/encyclopedia payload and production rollback path. Verify the live URL after deployment. Report shipped features, remaining limits and links concisely.

## Immediate working instruction

Read this GOAL, repository instructions, current source and the release log. Start with the next incomplete numbered increment. Use available tools to create real, reviewable artifacts; do not stop at suggestions when implementation is requested. Ask only for decisions or credentials truly required, while continuing independent work. Keep the user informed in Finnish and keep the application interface in English. Never invent text, recordings, phonetic certainty, classification mappings, permissions or deployment success.


## Implemented increments through 1.8 (2026-10-23)

- 1.1: separate SAB Hindi pilot and companion preview.
- 1.2: four independently optional slots, empty-state migration, visible-form search.
- 1.3: favorites and a searchable language directory with geography and family groups.
- 1.4: experimental Urdu Arabic/Devanagari written mapping; no invented spoken vowels.
- 1.5: licensed Biblical Hebrew/Aramaic and Koine Greek, ICU written Latin and lazy browser indexes.
- 1.6: opt-in CMUdict-based US English phoneme estimate with explicit unknowns; not contextual speech.
- 1.7: six licensed global editions, 35 total, and complete authoring FTS for those records.
- 1.8: eight Hebrew/Greek/LXX-related source editions, 43 total; opaque source references and separate FTS; independent source chapters, raw archives and derived USFM. See releases/v1.8/README.md for coverage and source defects.

The latest modern Hebrew NT is not installed: revision identity and redistribution/adaptation rights remain unverified. Historical Delitzsch is explicitly separate. Brenton is available through an external reading link; the acquired flattened JSON was rejected for mixed footnotes. Further non-English LXX acquisition includes installed French Giguet and Church Slavonic; modern copyrighted projects need permission. No cross-versification verse map or reviewed spoken reconstruction is claimed. Broader Uralic and Indigenous language acquisition remains a queue, not completed coverage. New edition-matched recordings remain pending verification.

The latest development ZIP is a reader-only Pages download; original archives are separate online downloads. Release-asset upload was rejected with HTTP 401. Earlier numbered versions remain available online. The production root ZIP is preserved. Numbered versions are isolated under releases/. All shipped assertions require the corresponding browser, source-data and actual offline-package checks and public deployment verification.


## Increment 1.9 — installable selected-text offline experiment

Implemented app manifest/icons and a version-scoped service worker shell, user-controlled updates, per-edition/book IndexedDB text storage, progress and cancellation/resume, incomplete/ready status and bookmark-preserving removal. Reuses existing licensed source bundles and persists only selected text rows. No new text editions or audio matches. PWA requires HTTPS/localhost; the existing 1.8 ZIP remains the file-open option. Actual Chromium offline reload and full English save tested; physical Safari/Edge installation and user trials remain pending. See releases/v1.9/README.md.


## Increment 1.10 — Finnish additions

Added public-domain Biblia 1776 (78 nonempty source books, 35,445 source units), Finnish directory metadata and native-reference display. Added publisher links and local permitted-file imports for KR92, Raamattu Kansalle and LLL. The user supplied LLL.zip; its full text is not publicly bundled. Private theWord/ZIP import uses the 31,102-slot standard map and atomic per-device replacement, with offline reading/search and all four slots. Modern protected editions require redistribution permission for a public full-text bundle. Record actual tested editions separately from format support; do not mislabel a local copy as a freely redistributable text. See releases/v1.10/README.md.


## Increment 1.11 — first broader Uralic expansion

Added Hungarian Károli 1908 (Public Domain; 66 books / 31,126 nonempty source units) and the explicitly partial Estonian Piibel Kõigile snapshot (CC BY-SA 4.0; Matthew/Mark/Luke/John/Romans, 4,212 units). The unrelated Est module remains excluded for unknown rights. The 46-edition reader has native reference panels, Uralic/Finnic/Hungarian browsing metadata, search and offline saving; no new verified audio or spoken reconstruction is claimed. Reuses unchanged 1.10 storage so private Finnish imports persist across these versions in the same browser. Source ZIP navigation is preserved by limiting app-shell fallback to actual app routes. Broader Uralic coverage and verified recordings remain pending, not assumed complete. See releases/v1.11/README.md.


## Main URL correction (2026-10-25)

The user reported that the main GitHub Pages URL displayed the old reader. The project root now forwards to the latest validated numbered release, preserving query parameters and passage fragments. The original production reader is archived under legacy/ and retains the shared original scripts/catalog/data and root offline ZIP. tools/promote_reader.py updates the root target only after release verification; numbered release URLs remain stable. This supersedes the earlier assumption that the old reader should remain the root page.


## Increment 1.12 — reliable word search

Search now defaults to all available selected books, accepts short queries and supports all words, exact phrase and substring modes. Per-book public indexes persist in a separate IndexedDB store with source-content fingerprints; private import indexes stay in RAM. Paging removes the first-100-results dead end. Search reports incomplete or stopped coverage, keeps available hits when other texts are unavailable, and merges duplicate slots for the same edition/reference. Actual Chromium checks cover the prior offline fail-fast bug and warm searches without raw payload rereads. See releases/v1.12/README.md.

## Increment 1.13 — European/Asian additions and personal study notes

Add five 66-book editions: Portuguese Open Nova Bíblia Viva 2007 (CC BY-SA 4.0), Czech Bible Kralická 1613 (Public Domain), historical Korean Revised (Public Domain), Tagalog Ang Biblia 1905 (Public Domain), and Nepali Open Contemporary Version 2024 (CC BY-SA 4.0). Public catalog: 51 editions. Preserve exact source archives, source spelling, source verse positions and derived UTF-8 USFM; written Latin conversions for Korean/Nepali are not phonetic speech. No matching new recording is claimed. Country/language-family filters are project browsing groups, not asserted UBS identifiers.

The user's confirmed notebook source is **Text 1's selected passage**, not necessarily Genesis 1. New notes automatically quote that verse. Reference/range/chapter insertion uses only Text 1's original source and numbering. Never substitute Text 2–4 when Text 1 is empty or lacks a passage. Preserve each quotation and its translation when reading selections change. Keep personal writing separate, save only on the device, support text export and additive JSON backup restoration, and report storage failure without silently closing an unsaved draft. No account, cloud upload or automatic generated Bible text is required. See releases/v1.13/README.md for actual verification and limits.

## Increments 1.14–1.15 — exports, Asian languages and a simpler reader

1.14 adds four Public Domain Asian texts (Japanese, Burmese, Vietnamese, Cebuano), honest partial Japanese romanization, UTF-8/DOCX/PPTX notebook exports and official external film/provider links. User accepts manual DOCX/PPTX upload/conversion in Google Docs/Slides; do not build an unnecessary login integration. Never copy protected Bible.is/YouVersion texts without redistribution rights. Record actual audio coverage and edition differences.

The user requests a simpler 1.15: one text initially, favorite selection, a separate top menu opening settings and tools, and independently optional Text 1–4 with written/transliterated display choices. Preserve all existing tools behind the menu and private notes/text storage. Explicit shared passage choices override the default. Add verified new languages each update where available; 1.15 includes historical Danish NT and Esperanto. Future menu proposals: history, daily reading plan and presentation mode; these remain proposals. Source archives and app size are approaching the GitHub Pages budget; reuse older payloads and plan external hosting before further large imports. Promote only after relevant tests pass; do not mistake a local implementation for a published release.

## 1.15 publication verification (2026-10-27)

Local runtime socket permissions blocked the final browser run. The same immutable source tree was uploaded through the GitHub connector and verified in a preview branch. GitHub Actions run 40519153850 passed source/model/export tests, the actual four-language offline export flow, the simplified 1.15 menu and inherited regression/search/directory/pronunciation/PWA suites. A hardcoded screenshot output path in the old regression test was changed to the system temporary directory; no app fix was required by that failure. The main URL is promoted to 1.15 after this verification. On main, independently verify the root/legacy routes and public deployed file hashes; retain earlier numbered releases.

## Increment 1.16 — compact scripture layout and copying

User's mobile screenshot showed empty live regions reserving lines above Psalms 5, redundant per-verse Text 1/edition headings, verse separator borders and raw KR33/38 native verse labels in braces. Hide empty reading status paragraphs, remove repeated verse headings and borders, and render chapter:verse labels as part of scripture passages. Split KR33/38 inline native verse labels into separately numbered displayed lines without mutating original rows, archives, existing location keys, saved notes or search fingerprints. Selection copying excludes controls/headings/notices and preserves partial selection; share text has no edition-name footer. Register the copy handler before asynchronous rendering so fast offline hydration cannot beat initialization. Browser run 40532218649 passed mobile spacing, full/partial copy, native Psalm references, independent source layouts, all 16 slots, full Finnish offline saving/copy, and inherited export/search/directory/pronunciation/PWA suites. This is a maintenance release with the existing 57 texts; no new corpus is added. Promote only after passing checks and verify live deployed bytes.

## Requested next stages — 1.17 onward (2026-10-27)

Implement the previously proposed reading history, daily plan and presentation mode. Add Swedish, Norwegian, Icelandic and a complete licensed Estonian text. Build real private import adapters for Crossway, e-Sword, Bible Hub, Bible.is, YouVersion, STEP Bible, Davar, **CrossWire** and other documented formats; distinguish supported exports from proprietary/encrypted binaries or credentialed APIs. Separate Indo-Iranian in browsing as a subgroup of Indo-European. Show the reader release once near the text start, never in each verse. Combine contents, headings and introductions in one top menu with language-specific material, translations and honest coverage/fallback labels. Improve Japanese kanji reading alongside the existing partial written conversion, without claiming verified pronunciation. Work in numbered, tested stages described in docs/research/next-stages-117.md. Existing 1.16 copy/spacing behavior and private data must persist. Pages storage is near its limit: new text packs need separate pinned storage rather than duplicated public-release payloads.

## Prepared 1.18 — import adapters and Nordic reading packs

Local implementation adds 66-book Swedish 1917, Norwegian Bokmål 1930 and Nynorsk 1921, Icelandic Open Living NT+Psalms (28 books) and a separate Estonian Open Contemporary NT (27 books). Existing five-book Piibel Kõigile remains separate; do not claim a completed Estonian Old Testament. Exact source objects and rights are retained. Gzip packs avoid redundant Latin payloads; measured tree remains under 1 GB. Further large corpora need separate pinned storage.

Actual local import parsers cover USFM/USX/OSIS/Zefania, explicit verse JSON, quoted CSV/TSV, referenced text/VPL, CrossWire IMP, Crossway single-chapter numbered passage JSON and unencrypted e-Sword SQLite (including ordinary RTF). Other listed providers have export-specific instructions; no authenticated provider connection, password bypass, encrypted module decryption or website scraping is claimed. Private files stay in device storage, with preview and atomic installation. Source headings, introductions and front-matter prefaces are available in Contents where supplied.

Japanese has an optional PyKakasi-based dictionary reading generated for all 31,099 original rows, bound to immutable source hashes. Kanji context/historical readings may be wrong. Keep source/kana-only conversion available, mark unresolved characters, distinguish from recorded/spoken/verified pronunciation, and save separate reading packs alongside selected source texts. The engine is a build dependency, not browser runtime code. Editorial draft guides now cover Finnish, Swedish, Bokmål, Nynorsk, Icelandic and Estonian (66 short introductions each), with English originals and translated outlines for nine books. Other languages still have explicit English fallback; all-language translation and linguistic review are not complete.

Node/Python source/parser/integrity tests pass. The exact prepared tree ac437833805b6175f70cfed0849ef54661632373 is now in preview/reader-1.18 (commit ee7549a9c7ac805b8e5e2436f6b330eced0e5397); browser checks run in GitHub Actions 40627190441. Preserve the public 1.16 reader until end-to-end browser and deployment checks pass. Never describe local prepared features as publicly installed.

## 1.18 browser verification and promotion (2026-10-28)

GitHub Actions 40627493177 passed the complete source/model/export/browser/regression suite on preview commit eabaff33aac466165cb1c46d27d4a41ccdd8ac1a. Actual Chromium checks cover all new Nordic texts, optional Japanese dictionary reading and saved packs, native XML parsing, private preview/install/reload/offline without upload, history/plan/presentation/Contents/subgroups, mobile clean copying and all 16 text-slot combinations, plus inherited notes/search/directory/PWA behavior. The initial run exposed an outdated popular-list assumption in the test, corrected without runtime changes. Promote the root to 1.18 and independently verify the exact Pages deployment and all new public pack/source hashes. Physical Safari/Edge checks, complete Estonian OT acquisition, other guide translations and linguistic review remain open.

## Prepared 1.19 — comparison repair and PRS-inspired reading aids

User reports drifting parallel verses and gzip-only browser dependencies. Align selected translations by explicit verse labels in shared rows by default; retain independent chapters as an explicit option and distinguish layout from verified versification equivalence. Split Finnish native inline labels for display/quotations without changing raw source rows; preserve source-reference search/bookmark navigation. Add bounded bundled gzip fallback with existing integrity checks. Research PRS’s editions/features, link externally where reuse rights are not established, and independently implement optional experimental Japanese kana ruby and manual per-edition chapter tracking. Preserve 1.18 imports, notes, reading/search/offline behavior. Mark PRS modern editions as external, not installed. Verify native gzip disabled, unequal-height 4-text layouts, mobile grouping, ruby copy/search/offline and tracker persistence before promotion.

## Prepared 1.20 — multi-passage reading plans and broader app research

User explicitly requests a PRS-inspired reading-program structure using different passages, and a survey of other Bible apps/features/texts. Add three original selectable 7/14/21-day paths with multiple daily chapters, per-reading/manual-day checkmarks, next-unfinished continuation, optional calendar dates and translation-independent plan progress. Preserve the earlier seven-day program/store and all 1.19 fixes. Disable absent Text 1 passages; never substitute another column or auto-mark by opening/listening. Store locally, report storage failure, verify NT-only editions and calendar/DST behavior. Research ten apps and seven text-source categories with primary links; separate potential reusable texts from installed texts. Japanese Kougo-yaku and Berean are acquisition candidates, not silently installed editions.

1.19 preview verification passed in Actions 40642872277 on immutable preview commit 25671c3969db2384b0af109b87dd5b037540c78b. 1.20 adds user-requested multi-passage plans and the broader app/text-source survey; keep the root on 1.18 until the combined 1.20 suite and live deployment checks pass.

## 1.20 browser verification and promotion (2026-10-28)

Actions 40682472384 passed the complete combined suite at preview commit 528f10933dd7a711ddfc454e5fc70cfbf23c0c19. Actual browsers verified four-column alignment, mobile grouping, absent-native-gzip decoding, Japanese kana/Latin/copy/offline, native Finnish quotes, reading tracker, all three original multi-passage plans with progress/dates/legacy access and NT-only availability, sourced resources and inherited imports/notes/search/PWA/export features. Promote the root to 1.20, preserve 1.19 and earlier numbered versions, and independently verify the exact Pages deployment and all new/reused public pack hashes. Further text acquisition candidates and original-language/guide/linguistic-review gaps remain open, not installed by the research report.

## Prepared 1.21 — literary word study, page turning and study resources

Latest request: adapt Literary Rendition’s original-word/meaning/practice idea, NET-style optional backward/forward page navigation and notes, BLB-style authors/offline-Bible links, Hebrew/Greek interlinear-transliteration and the resources named in supplied BibleStudyTools screenshots. Implement as optional Study tools behind menus; preserve the simple default and prior source stores. Provide 60 resource entries with clear in-app versus publisher-hosted status, eight actual reusable source readers, pinned 66-book interlinear source indexes, per-verse vocabulary practice and offline study-pack saving. Keep full protected NET/modern study-Bible notes external until permission exists. Respect reduced motion and existing scrolling/selection, preserve source references/attribution, validate remote data before display, and test page/chapter boundaries, vocabulary, dictionary/commentary use and offline integrity before promotion.

## 1.21 browser verification and promotion (2026-10-28)

Actions 40740750872 passed the full combined suite at immutable preview commit ea23691a1e07c6327edf31bc83c9d71416a2f053. Browsers verified page/chapter boundaries and reduced motion, real pinned Hebrew/Greek source reads with integrity checks, vocabulary storage/practice, commentary/dictionary sources, saved-pack listing and offline reopening, plus inherited alignment/gzip/ruby/plans/import/notes/search/export behavior. Promote the root to 1.21 and verify the exact Pages deployment and public file hashes. Physical iOS animation quality and linguistic accuracy of all source words have not been exhaustively reviewed. Protected NET/modern commentary contents remain external; the unidentified generic Bible app is not claimed as matched.

## Prepared 1.22 — portable vocabulary and continuous word study

Continue the project with searchable saved vocabulary, practice access even when empty, attributed JSON backup restore with previewed additive merging, UTF-8 spreadsheet CSV export and previous/next source-verse controls across chapters. Preserve all existing storage keys and the simple main reader. Reject corrupt/oversized imports, refuse stale previews, keep existing data on quota failure and render imported text as plain text. Stop source navigation at book edges and retain numbering caveats. Verify round trips, duplication, concurrency, mobile layout, real source verse changes and inherited offline study/reader behavior before promotion; keep production 1.21 until these checks pass.

## 1.22 browser verification and promotion (2026-10-29)

Actions 40855411166 passed the full combined suite at immutable preview commit a595018e7a45195748ced4dc16434a2d0b349273. Actual Chromium tests verified JSON download/preview/restore, duplicate merging, stale-preview refusal and malformed-file preservation, UTF-8 CSV downloads, vocabulary search/reload/practice, real source verse forward/back movement across chapter boundaries and source book edges, mobile width and no page errors. Repeated 1.21 source-hosted Hebrew/Greek, commentary/dictionary/offline tests passed on 1.22, as did inherited alignment/gzip/ruby/plans/import/notes/search/export behavior. Promote the root to 1.22 and independently verify exact Pages bytes. No new Bible corpus is installed in this increment; source/linguistic and physical Safari review limitations remain.


## 1.23 BHH integration and verification (1 November 2026)

Actions 41262912592 passed source identity/pack integrity, exact retained source bytes, closed MAM-role projection, four decisive DSS damage fixtures, new Hebrew/SP/Latin and concurrent English edition loading, independent manuscript offline caching, all 16 slot combinations and inherited Chromium alignment/ruby/tracker/copy/offline checks at 3baa5891eb0279154bf1c0d31a3e6f119db73c71. The current baseline of 77 editions is preserved and three BHH editions bring the total to 80. The new BHH library preserves 500,995 ETCBC source units across 997 corpus labels; labels are not independent ancient manuscripts. Existing WLC/Greek and STEP source word study are reused. Three new editions retain source-local numbering, not an unreviewed critical alignment. All nine related projects have truthful import/reuse/rights dispositions. Promote 1.23 after these checks and independently verify deployed bytes. A complete reconstructed Hebrew Bible, complete diplomatic Masorah commentary and exhaustive linguistic review remain open. SP/DSS noncommercial and MAM share-alike terms remain per source; no unauthorized Ginsburg digital text is published. Earlier versions and local user stores remain intact.

## Prepared 1.24 — source-aware apparatus reader

The current main already publishes 1.23 BHH and 80 editions. Preserve that work and its NTGL/LXXL/related additions; use 1.24 for the apparatus increment. Add optional SBLGNT printed-edition and OSHB qere/ketiv readers, private four-tradition research JSONL/TEI imports, original records/rights/sigla/hands/status, source-local filtering and offline saving. Reuse 1.23 BHH payloads rather than duplicating the large library. Earlier apparatus browser checks passed at 8691e924fefff45255de91594a1c682dd78f13f5 on the older baseline; require a new full integration run, including the BHH browser, before promotion. Keep normalized imports and compact JSON exports within the same 4 MiB round-trip limit. Private sibling-repository records are not republished.

## 1.24 verified integration and promotion (2026-11-01)

Actions 41304855541 passed the full combined suite at ff46800bab4deaa3c670d74ae3463bc51d5f8cf4. Actual Chromium verified pinned Greek/Hebrew apparatus bytes, source reference/search/navigation, synthetic four-script/research format models, gzip TEI preview/private persistence/export, unsupported XML rejection, offline source/import reopening and mobile layout. The normalized package limit and compact export share the 4 MiB round-trip bound; chapter/verse boundaries do not collapse during reference comparison. Current BHH source checks (80 editions, 500,995 DSS source units with flags) and BHH browser/offline behavior passed with large payloads reused from 1.23. Inherited vocabulary/pages/word study/plans/imports/notes/search/gzip/ruby checks passed. Promote the root to 1.24 and independently verify live Pages bytes and all retained BHH source files. Full modern LXX/Syriac apparatus corpora are not bundled; physical Safari/Edge font/interaction review and scholarly validation remain separate.

## Prepared 1.26 — saved apparatus and filtered export over Syriac 1.25

The saved-apparatus feature passed full checks at b7c459aeeb58139d2198ea1ded694d77ea5c45f2. Concurrent main published Syriac 1.25 before promotion; preserve it and number this increment 1.26. Keep all 84 editions, current source/library tools and storage keys. Reuse 1.25 Syriac payloads and 1.23 BHH payloads. Add saved-only direct source/import access, isolated removals, filtered attributed UTF-8 export and first-reference navigation. Recheck the combined version, including Syriac loaders/lexical study/offline and inherited apparatus/BHH/reader behavior, before publishing. Correct the new release's reader stamp and local-file share route to 1.26; preserve source dataset group identities.

## 1.26 verified integration and promotion (2026-11-01)

Actions 41361926401 passed the complete combined suite at 8c940d191ba7871b573bff3816a917c8bf22df8e. Saved apparatus access, current-pin validation, private/source offline reopening, stale-list no-fetch behavior, explicit reload recovery, partial storage failure, isolated removal and filtered UTF-8 evidence export passed. Syriac loaders, all 16 slot combinations, RTL/mobile, shared lexical lookup, duplicate-label warning, gzip fallback and saved NT Revelation passed with 1.25 payloads reused. Current BHH/apparatus and inherited reader/notes/vocabulary/search/pages checks passed; all 84 editions are retained. Promote the root to 1.26 and verify exact deployed bytes and retained BHH/Syriac payloads. Physical Safari/Edge and scholarly review remain distinct from software verification.


## 1.27 compact reader and LXXL report register (2026-11-02)

Preserve the current main's LXXL scholarly-readiness and Cambridge symbol-identification updates, all 84 editions and all device storage namespaces. Use compact sticky controls: narrow favorite selection, one horizontal tool row including Languages/Study/Contents and book/chapter/arrows together above the text. Keep useful alignment warnings near scripture and move the research announcement to Settings. Add the exact 8-unit/20-reading public LXXL JSONL source-report register as a pinned native Genesis source. Keep edition reports distinct from versional comparisons; retain originals, source-local sigla/hand notation, recorded asset hashes and unestablished diplomatic/manuscript/folio/hand/agreement/specialist fields. No primary manuscript collation, positive-apparatus completion or asset revalidation is inferred. Require model, 320/390/768/1280px browser, grouped-navigation, sticky-header, offline save/reopen and inherited apparatus/Syriac/BHH/study tests before promotion; independently verify exact Pages bytes afterward. Physical Safari/Edge and scholarly review remain separate.

The compact header also requires the reading-position observer to use actual scroll-margin/header geometry, keeping linked verse quotations stable (including short landscape viewports).

Browser measurements exposed additive root scroll padding and verse scroll margin (145px + 145px). Use one verse/main offset, zero root padding and finish startup layout before anchor scrolling and observation. The linked Finnish quotation is checked before/after boot and its actual viewport position is asserted.


## Approved 1.28 reader interaction milestone (6 November 2026)

The user explicitly authorizes a separate 1.28 reader increment while the unpushed 1.29 source package remains unavailable. This supersedes waiting for 1.29 for this interface/content work only; do not reconstruct 1.29 or alter its source acquisition work. Preserve M1 discovery improvements, all 84 editions, existing source bytes/identities and user stores; retain production 1.27 r2 and use the nondeploying project branch.

Implement Unicode-aware reading font choices in Settings with per-script fallback; no single font is claimed to cover every script. Replace left-side verse action icons with a verse-activated, keyboard-accessible menu: copy attributed verse text to clipboard, copy to existing Notes, bookmark, persistent color highlights/remove highlight, share, downloadable verse image, compare and pray. Preserve intentional empty slots, exact source-local references, RTL, selection/copy behavior and storage failure handling. Follow the supplied screenshots as interaction references with an independent design.

Add an optional English introduction to the Bible, Christian theology and salvation, original prayers for confession of faith/sins, spiritual growth, healing/freedom, thanksgiving and praise of God and Jesus, plus short attributed historic prayers whose wording and reuse rights are verified. Distinguish original editorial material from Scripture and tradition-specific doctrine. Express healing/deliverance as prayer rather than guaranteed outcomes or medical advice. Do not diagnose demonic oppression.

Verify real mobile/desktop browsers, keyboard/focus, touch versus text selection, Unicode/RTL fallback, attributed clipboard output, Notes/bookmark compatibility, highlight persistence/removal, failed storage, image export, all four slots and offline reopening. Version UI/metadata/cache and document exact results. No production merge or deployment without separate confirmation.


On 6 November the user explicitly lifted the 1.29 waiting restriction for other approved improvements. Its unavailable package remains a separate import task; continue the numbered 1.28 work without reconstructing that package.


Manual 1.29 uploads belong under `incoming/v1.29/` on `project/parallel-reader`. Treat the incoming runtime as an older parallel development line: retain the current 1.28 font milestone and all subsequent approved improvements, compare against current HEAD and port compatible reviewed additions. Never overwrite 1.28 with the incoming package merely because it is numbered 1.29. No package completeness, edition counts, source rights or integration is inferred from upload alone.


## Approved Hebrew source repair and separate reading volumes (8 November 2026)

The user reports Hebrew control/formatting artifacts at Deuteronomy 6:4 and requests a wider audit. Preserve original letters, vowels, cantillation, exceptional lettering and source bytes; correct display/copy/search/new-quotation handling of serialized formatting only. The user confirmed current Israeli Hebrew as the intended reading tradition and requested a Modern Greek pronunciation version. Provide separately named source, written-transliteration and pronunciation reading volumes with explicit method/quality/rights labels and attributed exports; do not collapse them into independent ancient witnesses or replace the main 84-edition baseline.

The user additionally requests Salkinson–Ginsburg and Delitzsch in their own Hebrew and Latin versions. Reuse the already identified historical Delitzsch source and verify any newly acquired Salkinson source's actual edition, archive/member checksums, numbering and rights before integration. They are Hebrew NT translations, not the Greek source text. Retain raw sources, all 1.28 work and every user store.

Apostolic Bible Polyglot and its Modern Greek reading file were requested. Check publisher copyright and seek a genuinely free/expired edition; free viewing or CrossWire-specific permission does not authorize this project to republish/adapt it. Use a clearly external link/private general converter while applicable permission is absent. Do not rename Swete or another historical source ABP. The user's question about early printed editions helping LXXL permits a research note; do not modify the separately owned LXXL project or imply primary manuscript evidence. No merge, Release publication or deployment is authorized.


## Approved 2.0 native line — 8 November 2026

The user requests a separate Rust-based application for Windows PC and Mac, environment detection, and an optional Rust application for Android/iOS tablets. Start the new line at **2.0** and reserve **1.29** for the separate unavailable improvement package. Reuse the tested reader in a Tauri 2 webview with a Rust host; preserve all original edition bytes, the 84-edition main catalog and existing user stores. Browser identification is a hint; native OS/architecture comes from the compiled Rust target. Keep browser and native profiles separate; no automatic migration or deletion.

Next acceptance: actual Windows and both Mac architecture builds; Android ARM64 debug build; iOS simulator build clearly distinguished from a signed physical iPad distribution. Verify the reader/browser regression, source inventory and native bridge; publish review artifacts only on the nondeploying project branch. Signing, store publication, production deployment and merging still require separate confirmation. Physical-device interaction, iOS export/share usability and linguistic review remain explicit validation tasks. Do not claim all-platform delivery from a scaffold or mocked bridge.


## Received 1.29 dataset and maintained 2.0 integration — 27 November 2026

The user supplied the missing European/English reference package as 17 ZIP attachments and explicitly authorized recovering the interrupted manual guard, saving the sources and making them usable Reader editions with the required compression. Pin the supplied reference bytes and provenance at code commit `4dc0883a0958b0f2cb513278552493f8b2ad97d7`. Carry its 116 additional editions into the maintained 2.0 shell, retaining the 84 baseline edition records, 1.28 improvements and user stores. The 85 gzip-JSON files are book packs, not editions. Keep original USFM/source/display archives and per-edition licences; do not replace the maintained shell with the incoming older application. Do not generate adaptations or pronunciation for restricted incoming editions. Keep 2.xx as the application line; 1.29 identifies the supplied dataset. Integration is nondeploying and does not authorize a production merge, signed/public release or canonical-feed change.


## Approved Scripture Quiz and 2.0 release-readiness review

The user requests a Kahoot-style Bible quiz, explicitly including players on their own phones with a game code, with difficulty levels 1–10, familiar key verses at level 1 and randomized harder questions at level 10. Implement an English-interface, independently designed learning feature with source-backed answers, shuffled rounds/options, optional timer and host-controlled group play. Research online formats without copying protected third-party banks. The first implementation uses 60 project-authored questions from the existing public-domain WEB, offline solo and an explicitly started same-trusted-LAN companion host; Internet hosting is a separate operational/deployment decision. Preserve all Scripture datasets, reader features and user stores. Release readiness must be assessed separately from adding the quiz; successful compilation or a simulator package does not establish a signed, device-tested public release.


## Approved four-text display and RK source replacement (2026-11-29)

The user requests all four selected texts side by side on computers and tablets,
including independent source-reference mode. Retain phone stacking and source numbering.
The user explicitly authorized releasing the interrupted native-notices guard.

The user states they hold Raamattu Kansalle ry permission for non-commercial inclusion
in this program and identifies their association/translation/revision/editor roles.
The association's own page names Kimmo Leino as magazine editor. The permission record
relies on the user's statement; no separate registry verification is claimed.

The user subsequently explicitly rejected the CrossWire RK text because it contains
errors and will supply a better source. Do not acquire or integrate CrossWire FinRK
again. Remove that candidate from the active catalog, runtime packs, original-source
snapshot, importer and current package inputs. Keep the display correction and await
the user's replacement text, then pin and validate its actual bytes and edition identity
before conversion. Retain the project-specific non-commercial permission; do not infer
permission for adaptations, commercial use or general sublicensing. Until replacement
integration, the installed catalog remains the unchanged 200 editions (84+116).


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
