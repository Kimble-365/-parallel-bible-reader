# DavarQadosh parallel lexical reader

Independent development entry point: `davarqadosh/index.html`. The existing reader and numbered releases remain intact. TheWay research home: `Kimble-365/TheWay/DavarQadosh`.

The maintained reader 1.27 now loads the optional `reader-integration.js` adapter. With a built `davarqadosh/packs/` library available, its existing Study dialog offers DavarQadosh for WLC columns only. A Hebrew word becomes a direct occurrence action only after the complete displayed source verse exactly matches the verified SQLite projection. Source text, punctuation, RTL, copy text and other editions are preserved. Mismatched or alternative displays keep a separate source-token picker; no occurrence is guessed from whitespace. Missing/corrupt optional packs leave the existing reader usable. This branch change is not a deployment or a promotion of a new release.

The generated reader opens one verified, compressed SQLite book at a time and renders source-defined Hebrew/Aramaic token buttons. The study pane shows occurrence identity, source morphology, segments, historical dictionary explanations, inherited research reports and honest pending contextual research. Parallel WEB, Swete and MAM text follows each edition's own source labels. No word alignment or manuscript agreement is inferred from matching verse labels.

## Maintained-reader integration

The optional `reader-integration.js` adapter is loaded by the current reader 1.27 entry point. With the generated `davarqadosh/packs/` library available, WLC columns expose verified occurrence buttons and an entry in the existing Study dialog. Complete displayed-verse equality is required before source text is wrapped in text-identical word buttons; a mismatch retains a separate explicit source-token picker. Missing or corrupt optional packs leave existing reading available. Historical dictionary explanations remain separate from pending contextual meanings. Other editions are not tokenized. This is a development-branch change, not a deployment.

Run `python tests/davarqadosh/integration.py --site /tmp/dq-site` to verify the bridge against the maintained reader and a previously built pack library. The test serves existing pack artifacts without rebuilding the corpus.

## Build the complete reader

Use Python 3.11+ (stdlib only), this repository at revision `9554e05a170e2a44e3cfa7156b6d3ccbd421c197` plus this change, and pinned source checkouts:

```sh
git clone https://github.com/openscriptures/morphhb.git /tmp/dq-oshb
git -C /tmp/dq-oshb checkout 3d15126fb1ef74867fc1434be1942e837932691f
git clone https://github.com/openscriptures/HebrewLexicon.git /tmp/dq-lexicon
git -C /tmp/dq-lexicon checkout 21c9add13bc727d3a951361778e97e3ff7afd1ce
python tools/davarqadosh/build_site.py --source /tmp/dq-oshb/wlc --lexicon /tmp/dq-lexicon/HebrewStrong.xml --book all --work /tmp/dq-work --out /tmp/dq-site
python -m http.server --directory /tmp/dq-site 8000
```

Open `http://localhost:8000/`. A secure origin (localhost or HTTPS) is required for SHA-256 and offline storage. Opening `index.html` via `file://` is not supported. The page explains how to import a locally built pack and external manifest if discovery files are unavailable.

`--book Gen` builds only the Genesis prototype. Repeating a build verifies and resumes unchanged book checkpoints. `--research PATH` adds pinned private BHH/LXXL records to a separate private build; public CI does not use this option. Keep generated SQLite databases and packs outside Git history. The workflow uploads the self-contained reader with its packs as a downloadable artifact.

```sh
python tools/davarqadosh/corpus.py audit-corpus /tmp/dq-work
python tools/davarqadosh/corpus.py verify-pack /tmp/dq-site/packs/GEN.wlexpack --manifest /tmp/dq-site/packs/GEN.manifest.json
python tools/davarqadosh/corpus.py unpack-book /tmp/dq-site/packs/GEN.wlexpack --manifest /tmp/dq-site/packs/GEN.manifest.json --out /tmp/GEN.sqlite
OSHB_SOURCE=/tmp/dq-oshb/wlc OSHB_LEXICON=/tmp/dq-lexicon/HebrewStrong.xml python tests/davarqadosh/test_corpus.py
python tests/davarqadosh/browser.py --site /tmp/dq-site
python tests/davarqadosh/integration.py --site /tmp/dq-site
```

The UI saves only the selected book and its comparison sidecar when requested. Its caches are separate from existing reader stores. The book-pack cache has a 64 MiB budget; a book payload has a 128 MiB limit and a packed input a 32 MiB limit. One open book is retained in memory; browser objects require additional memory beyond the SQLite payload. Physical mobile device memory testing remains outstanding.

See [format specification](../docs/research/davarqadosh-format.md), [compatibility and discovery audit](../docs/research/davarqadosh-audit.md), [notices](NOTICE.md), and generated `coverage.json`. Source annotation coverage does not mean completed lexical research.

## Optional verse concordance exports

The standalone reader and maintained reader Study menu can open a local `davarqadosh-verse-concordance/1` JSON file (maximum 8 MiB). The file stays in the browser. The viewer preserves source word IDs, exact forms, language and morphology, segment identities, dStrong dictionary entries, inventory records, contextual proposals and attribution. It recalculates displayed coverage from the records instead of trusting supplied totals. Whole-word proposals do not fill segment senses. Stored reviewed labels include supplied reviewer/reference fields and are not represented as newly verified scholarly approval. Rejected proposals remain visible. Missing contextual links remain unresolved.

This optional view is separate from the legacy Hebrew pack display: no Greek occurrence is guessed from an older display, and no existing pack or corpus is rebuilt. Dictionary HTML is shown as inert source text. Invalid identities, languages, references or segment scope reject the import and retain the prior valid view. A supplied hash does not establish authorship.

Use the export produced by TheWay `DavarQadosh/tools/export_concordance.py`; the Mat 1:1 pilot and its source payloads are retained in the private recovery artifacts. Source data is not embedded into this reader change. Run `node tests/davarqadosh/concordance_viewer.cjs` for integrity and scope tests. Optional browser verification requires Playwright and an existing Chromium installation.

### Preserved Genesis regression

`concordance_genesis_regression.py` reuses a test pack created from the preserved Genesis SQLite payload (SHA-256 `6781919e8fbb57733caaf06f17774a9c2cb3bd8cb6d0bf0ffba0e28c26275340`). It does not import the source corpus. The 1,533-verse, 20,629-word pack is in the private recovery artifacts, outside Git history.

```sh
python tests/davarqadosh/concordance_genesis_regression.py --site /path/to/reader-site --export /path/to/concordance.json --report /tmp/genesis-regression.json
```

The site uses the existing reader files, restored `packs/GEN.wlexpack` and its manifest, and the one-book library manifest. Chromium checks cover exact chapter 1 display text, stable lookup, RTL, keyboard/touch at 390/1280 px, one qere selection, corrupt-pack rejection, coexistence with the Greek export, and desktop offline reload/reopening of a local JSON export. This does not claim whole-corpus, parallel-sidecar, physical-device, or full maintained-release regression coverage. Long source IDs wrap and the optional viewer script is cached with the versioned offline shell.

## Original-source single-verse concordance

The optional viewer now also accepts `davarqadosh-upstream-verse-concordance/1` JSON produced by TheWay's `export_tagnt_verses.py --verse`. It keeps original publisher word IDs, exact Greek fields, raw morphology/lexical codes, edition/variant labels and dictionary inventory distinct from contextual review. Original-source meanings remain unreviewed. Cross-referenced derived-view drafts are displayed in a separate **not adopted** section, with their own occurrence IDs and statuses.

Both old derived-view exports and new original-source single-verse files work through the existing Study menu and standalone viewer. A file can be at most 8 MiB. The full NDJSON stream is not a single-verse file and is not loaded by this view; generate/select one exact source verse JSON. Literal labels such as `Mat.15.6{15.5}` are preserved. Missing dictionary keys and composite tags stay unresolved; no surface segments, primary meanings or approvals are inferred.

Validation checks the exact 17 publisher fields, stable source/word references, dictionary identities, raw morphology, unreviewed original scope and cross-view form/code/position alignment. It recomputes coverage from the records. Supplied metadata is not proof of authorship. Invalid inputs retain the previously opened view; publisher markup is displayed as inert text. Long identities wrap, and the viewer is part of the versioned offline shell. Existing Genesis pack reading and derived exports remain supported.

Run `node tests/davarqadosh/upstream_concordance_viewer.cjs /path/to/Mat.1.1.original-concordance.json` and the existing derived-view checks. `upstream_concordance_browser.py` accepts original, derived and alternate-label files, plus optional real missing/composite examples. `concordance_genesis_regression.py` adds an optional `--upstream` file to check coexistence and desktop offline reopening with the preserved Genesis pack. Browser checks cover 390/1280 px in Chromium; full maintained-release, whole-stream browsing, book-shard integration and physical-device verification remain separate gates. This change is not a merge or deployment.


## Publisher annotation components

The viewer additionally accepts `davarqadosh-upstream-component-verse/1` from TheWay's `export_component_verse.py`. It displays each publisher annotation unit with its stable parent-derived ID, exact raw fragment, morphology, annotation-field codepoint offsets and separate dictionary inventory. These are publisher annotation units; field order is not asserted as Greek morpheme order and no Greek surface spans are supplied. Whole-word dictionary gaps remain visible. Original contextual senses stay unreviewed; inventory and related-view drafts confer no approval.

The viewer checks exact parent/unit identities, strict fragment parsing/order, annotation offsets, dictionary namespace/provenance consistency, explicit NULL surface spans and unreviewed labels. It recomputes counts and rejects malformed data while retaining the previous valid view. Structural validation does not authenticate a user-supplied export against remote originals; use the exporter hash locks and source provenance. The existing derived and original formats remain supported. The offline shell cache advances to v4.

Run `node tests/davarqadosh/component_concordance_viewer.cjs /path/to/Mat.2.8.component-concordance.json` with optional additional example paths. The maintained Study harness test accepts `--components` alongside its existing files. Standalone Genesis regression accepts a component-format Mat.1.1 export through `--upstream`. Coverage is Chromium at 390/1280px with desktop offline reopening, not full maintained-release or physical-device certification. No merge or deployment is performed.


## Original contextual candidates

The viewer additionally accepts `davarqadosh-original-candidate-concordance/1` from TheWay's `export_candidate_verse.py`. It validates the nested source/component model and a separate pending editorial layer. Each original proposal appears under its exact source word with the entry/sense identity, rationale, alternatives, exact dictionary excerpt and context references. Derived-view drafts stay in their separate not-adopted section. Candidate counts and shared senses are recomputed by identity; eight candidates do not mean eight independent approvals. The source verse keeps its previous unreviewed status, dictionary primary rank remains unknown and whole-word proposals confer no segment meanings or surface alignment.

Checks cover candidate word/entry/sense links, source/dictionary evidence, exact target context, original context identities/variant fields, pending status, related-view crosswalk and null review/surface fields. Structural validation does not authenticate a user-supplied export or establish semantic truth. Invalid files retain the previously opened valid view, and all supplied text remains inert. Prior three formats remain supported. The offline shell cache advances to v5.

Run `node tests/davarqadosh/candidate_concordance_viewer.cjs /path/to/Mat.1.1.original-candidate-concordance.json`. The Study harness browser test accepts `--candidates`; the Genesis coexistence test accepts the wrapper through `--upstream`. Scope is Chromium at 390/1280px and desktop offline reopening with the preserved Genesis pack. Full maintained-release, physical-device, whole-stream and book-shard gates remain separate. No merge or deployment is performed.
