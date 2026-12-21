# Parallel Bible Reader

## Raamattu Kansalle 2012 import package

[RK2012 v001](texts/rk2012-v001/) provides the complete Finnish verse text as importable JSON and UTF-8 TXT, with source-pinned small-cap annotations and separate heading data. Publication permission was explicitly confirmed by the rights-holder representative. Typography review remains partial; see package metadata and README. [Open RK2012 in the public reader](https://kimble-365.github.io/-parallel-bible-reader/releases/v1.30/?edition=fin-rk2012&compare1=&compare2=&compare3=#GEN.2.4). JSON/TXT downloads remain available for import.


## Finnish project edition data

[Suomenkielinen tutkimusraamattu v005](texts/finnish-study-v005/) contains the complete Finnish verse text as importable Bible JSON, with footnotes and cross-references in separate, verse-keyed files. This data package does not change the installed edition catalog or annotation UI.

[Open the current reader](https://kimble-365.github.io/-parallel-bible-reader/) · [Archived original reader](https://kimble-365.github.io/-parallel-bible-reader/legacy/) · [Original offline ZIP](https://kimble-365.github.io/-parallel-bible-reader/parallel-bible-reader.zip)

A standalone English-interface Bible reader with original scripts, Latin transliterations, Finnish KR33/38 and World English Bible comparisons. No ChatGPT account is required. This distribution contains only the Bible reader.

## DavarQadosh lexical research reader

A parallel Hebrew/Aramaic lexical reader is developed under [`davarqadosh/`](davarqadosh/). Its reproducible artifact contains 39 independently readable compressed SQLite book packs, source-defined word lookup and source-labelled WEB/Swete/MAM comparisons. Download the `davarqadosh-reader-and-corpus` artifact from the [DavarQadosh workflow](https://github.com/Kimble-365/-parallel-bible-reader/actions/workflows/davarqadosh.yml), extract it, and serve it locally as described in the [build/read guide](davarqadosh/README.md). The source tree does not include generated databases or packs. Imported morphology and historical dictionary glosses do not mean completed lexical research.

## Latest development reader

Version **1.33** adds up to eight parallel texts on desktop, with eight African and Southeast Asian editions and optional Latin forms for Thai and Bohairic Coptic. [Release details](releases/v1.33/) · [Regional plan](docs/research/regional-bible-plan.md).

Version **1.30** adds **Raamattu Kansalle 2012** to the public text selectors: 66 books and 31,102 source verses. Publication is authorized by the rights-holder representative. [Open RK2012](https://kimble-365.github.io/-parallel-bible-reader/releases/v1.30/?edition=fin-rk2012&compare1=&compare2=&compare3=#GEN.2.4). Typography review remains partial; see [release details](releases/v1.30/).

Version **1.29** applies the owner-approved Adam name in Genesis 2:20 (both occurrences), 3:17, 3:20–21 and 4:1, with an explanatory note at 2:20. The v006 text, notes and PDF were checked; all other verse words and TSK links are unchanged. [Open updated Finnish reading](https://kimble-365.github.io/-parallel-bible-reader/releases/v1.29/?edition=fin-study-v005&compare1=fin-study-notes-v005&compare2=&compare3=&layout=auto#GEN.2.20) · [Separate v006 data](texts/finnish-study-v006/).

Version **1.28** installs the complete Finnish v005 Bible and separate Finnish notes and TSK companions, selectable in the normal text slots. TSK retains its KJV references; 387,161 target links pass boundary checks, with 36 problematic source notations retained unlinked. Clickable references, source notation, search and selected-text offline saving are included. [Open Finnish Bible, notes and TSK](https://kimble-365.github.io/-parallel-bible-reader/releases/v1.28/?edition=fin-study-v005&compare1=fin-study-notes-v005&compare2=tsk-crosswire&compare3=&layout=source#GEN.1.1) · [Sources and checks](releases/v1.28/reference-guide.html) · [Passed source and browser CI](https://github.com/Kimble-365/-parallel-bible-reader/actions/runs/44352044649).

Version **1.27** compacts the reader into a sticky header: narrower favorites, one scrolling tool row including Languages/Study/Contents, and book/chapter/arrows grouped above the scripture. The large LXXL announcement moves to Settings. **Study → Textual apparatus** adds the pinned LXXL Genesis source-report register (8 units / 20 reported readings), evidence-class filtering and recorded provenance; unknown manuscript/diplomatic fields and review limits remain explicit. All **84 editions**, BHH/Syriac tools and existing stores are retained. [Open 1.27](https://kimble-365.github.io/-parallel-bible-reader/releases/v1.27/) · [Details](releases/v1.27/README.md) · [Combined verification](https://github.com/Kimble-365/-parallel-bible-reader/actions/runs/41422488879).

Version **1.26** adds a **Saved apparatus** browser for direct source-book/private-import access and **filtered UTF-8 TXT export** with credits, sigla, status and original evidence. Saved-only reopening handles stale entries without silently fetching, and removals stay scoped to one item. Integrates with the concurrently published Syriac release: all **84 editions**, lexical study and existing stores are preserved. [Open 1.26](https://kimble-365.github.io/-parallel-bible-reader/releases/v1.26/) · [Details](releases/v1.26/README.md) · [Passed combined browser checks](https://github.com/Kimble-365/-parallel-bible-reader/actions/runs/41361926401).

Version **1.25** adds four source-qualified Syriac choices: Peshitta OT, the DSC 27-book uncorrected NT transcription, annotated biblical selections and Syrohexapla Psalms 1–32. **84 selectable editions** retain the complete 1.24 BHH/NTGL/LXXL and textual-apparatus baseline. Shared word analysis uses 5,022 lexical entries, with compact incremental packs and per-source rights. [Open 1.25](https://kimble-365.github.io/-parallel-bible-reader/releases/v1.25/) · [Sources and limits](releases/v1.25/syriac-sources.html) · [Details](releases/v1.25/README.md).

Version **1.24** adds **Study → Textual apparatus** for Greek NT/LXX, Hebrew and Syriac: pinned SBLGNT printed-edition notes, OSHB WLC qere/ketiv, and private research JSON/JSONL/TEI imports with source-local references, sigla, hands and editorial status. Source books and imports can be saved on the device and exported. The 80-edition BHH/NTGL/LXXL baseline is preserved; large BHH payloads are reused. [Open 1.24](https://kimble-365.github.io/-parallel-bible-reader/releases/v1.24/) · [Formats and limits](releases/v1.24/apparatus-guide.html) · [Passed combined browser checks](https://github.com/Kimble-365/-parallel-bible-reader/actions/runs/41304855541).

Version **1.23** integrates BHH: **80 selectable editions**, including the Samaritan Pentateuch, MAM-simple Hebrew and a Clementine Vulgate OT extract. The [BHH source library](https://kimble-365.github.io/-parallel-bible-reader/releases/v1.23/bhh.html) preserves 500,995 DSS source units with physical references and damage flags, plus tagged STEP texts, structured MAM sources and lexical/versification research data. All nine related projects have explicit use/availability records. [Details](releases/v1.23/README.md) · [Passed source and browser CI](https://github.com/Kimble-365/-parallel-bible-reader/actions/runs/41262912592).

Version **1.22** adds **Study → Saved vocabulary & backups**: search saved words, practice, export attributed JSON or UTF-8 CSV, and preview/merge a JSON backup without replacing existing words. **Word study** gains Previous/Next verse controls across chapters within the source book. Existing texts, notes, pages and study packs remain available. [Open 1.22](https://kimble-365.github.io/-parallel-bible-reader/releases/v1.22/) · [Details](releases/v1.22/README.md) · [Passed full browser checks](https://github.com/Kimble-365/-parallel-bible-reader/actions/runs/40855411166).

Version **1.21** adds optional paper-turn/fade page navigation, Hebrew/Greek word-by-word transliteration and glosses, local vocabulary flashcards, and a **60-entry Study library** with **eight in-app source readers** plus publisher links for protected resources. Study packs can be saved separately for offline use; existing notes, texts and reading plans remain available. [Open 1.21](https://kimble-365.github.io/-parallel-bible-reader/releases/v1.21/) · [Details](releases/v1.21/README.md) · [Passed full browser checks](https://github.com/Kimble-365/-parallel-bible-reader/actions/runs/40740750872).

Version **1.20** includes 1.19’s aligned shared verse rows, local gzip fallback, optional Japanese kana above kanji and per-edition reading tracker. **Study → Reading plans** adds three original multi-passage paths (7, 14 and 21 days), manual per-reading/day progress, next-unfinished continuation and optional calendar dates. Earlier plan progress, notes and private texts remain available. **Study → Listening & resources** links to a sourced comparison of ten apps and seven text-source categories; candidate texts are not silently installed. Catalog: **62 editions**. [Open 1.20](https://kimble-365.github.io/-parallel-bible-reader/releases/v1.20/) · [Details](releases/v1.20/README.md) · [App & text-source comparison](https://kimble-365.github.io/-parallel-bible-reader/releases/v1.20/resources.html) · [Passed full browser checks](https://github.com/Kimble-365/-parallel-bible-reader/actions/runs/40682472384).

Version **1.19** fixes unintended independent columns in automatic comparison mode and adds bounded Pako gzip fallback when native decompression is absent/broken. Optional experimental Japanese ruby tokens preserve source characters exactly; copy/notes omit annotations. Native Finnish inline verse labels align within chapter boundaries; cross-chapter source books retain source keys pending a verified map. Shared rows align labels/layout, not proven equivalent passages across versifications. [1.19 staged increment](releases/v1.19/) · [Checks](https://github.com/Kimble-365/-parallel-bible-reader/actions/runs/40642872277).

Version **1.18** adds Swedish 1917, Norwegian Bokmål 1930 and Nynorsk 1921, Icelandic NT + Psalms and a separate Estonian NT: **62 public editions**. Includes 1.17’s Study menu (history, daily plan, presentation), combined Contents, Indo-Iranian subgroup browsing and one release label above the text. Settings → Import a text supports permitted USFM/USX/OSIS/Zefania/JSON/CSV/TSV/VPL/CrossWire IMP and unencrypted e-Sword SQLite exports, with provider-specific instructions. Japanese has an optional experimental dictionary reading; six languages have draft editorial guides. Full Estonian OT, linguistic review and other guide translations remain pending. [Open 1.18](https://kimble-365.github.io/-parallel-bible-reader/releases/v1.18/) · [Release details](releases/v1.18/README.md) · [Passed browser verification](https://github.com/Kimble-365/-parallel-bible-reader/actions/runs/40627493177).

Version **1.16** removes excessive space above verses, repeated per-verse translation headings and horizontal verse borders. Chapter:verse labels appear in each passage; KR33/38 source labels such as `{5:3}` display and copy as `5:3`. Selected/copied scripture excludes action buttons and translation headings, including offline. [Open 1.16](https://kimble-365.github.io/-parallel-bible-reader/releases/v1.16/) · [Release details](releases/v1.16/README.md) · [Passed browser verification](https://github.com/Kimble-365/-parallel-bible-reader/actions/runs/40532218649).

Version **1.15** opens with one Bible and a favorites selector. A top menu opens settings for independently optional Text 1–4, original/transliterated display, search, listening, films, notes and offline reading. Adds Danish NT 1819 and Esperanto, together with 1.14’s Japanese, Burmese, Vietnamese and Cebuano texts: **57 public editions**. Notes export as UTF-8 TXT, DOCX and PPTX, with manual Google Docs/Slides import. [Open 1.15](https://kimble-365.github.io/-parallel-bible-reader/releases/v1.15/) · [Release details](releases/v1.15/README.md). Browser/source/storage/export/regression verification passed in [GitHub Actions](https://github.com/Kimble-365/-parallel-bible-reader/actions/runs/40519153850).

Version **1.13** adds Portuguese Open Nova Bíblia Viva 2007, Czech Bible Kralická 1613, historical Korean Revised, Tagalog Ang Biblia 1905 and Nepali Open Contemporary Version 2024. Each new edition has 66 source books; the public catalog now has **51 editions**. Korean and Nepali include written Latin transliterations. **Notes** copies the current verse or a requested passage from **Text 1**, records its translation, and keeps your own writing separate. Notes save on the device and support text download and JSON backup/restore. See [1.13 details](releases/v1.13/README.md).

Version **1.12** improves search with persistent public word indexes, whole-word/phrase/substring modes, short queries, paging beyond 100 results, a Stop button and honest incomplete-coverage reporting. These improvements are included in 1.13. See [1.12 search details](releases/v1.12/README.md).

Version 1.11 adds Hungarian Károli 1908 and a five-book Estonian Piibel Kõigile snapshot, bringing the public catalog to 46 editions. Both work with offline saving/search and the Uralic directory. Existing permitted private imports/saved texts from 1.10 remain available in the same browser storage. See [1.11 scope and source details](releases/v1.11/README.md).

Version 1.10 adds **Biblia 1776** directly and a **Finnish Bibles** panel for private LLL/KR92/Raamattu Kansalle imports and publisher reading links. The protected full texts are not publicly bundled; import your permitted theWord .ont or single-file ZIP on your own device. LLL.zip supplied by the user is supported and tested. See [1.10 details and access limits](releases/v1.10/README.md).

Version 1.9 adds an installable web app and **Save selected texts** for offline reading. Only selected editions are retained on the device; downloads can be stopped and resumed, and the app lists incomplete/ready texts. Install using the browser menu (Safari: Share → Add to Home Screen), then save texts and test reopening in airplane mode. Audio requires internet. The ZIP link below remains the standalone 1.8 reader. See [1.9 details](releases/v1.9/README.md).

[Open version 1.20](https://kimble-365.github.io/-parallel-bible-reader/releases/v1.20/) · [Offline ZIP 1.8](https://kimble-365.github.io/-parallel-bible-reader/releases/v1.8/parallel-bible-reader-1.8.zip) · [Version history](releases/)

The separate development reader has four independently optional text slots, favorites and a language directory, experimental Urdu script mapping, written Latin for Hebrew/Greek and other scripts, opt-in English phoneme estimates, and 62 publicly installed editions. Septuagint sources retain their own reference keys and independent chapter selectors. Historical Hebrew NT is installed; the latest modern Hebrew NT remains an external reading link pending rights and revision verification. Brenton is linked externally; French Giguet and historical Church Slavonic are installed. See [1.8 details and limits](releases/v1.8/README.md). The original 27-edition reader is archived under legacy/.

The main address forwards to the latest validated numbered release. Existing passage links keep their query parameters and reference. The original 27-edition reader is retained under `legacy/`; the original root ZIP remains that older reader.

## Development brief

See [GOAL.md](GOAL.md) for the continuing project instructions and numbered roadmap, and [the architecture and language assessment](docs/research/architecture-and-language-plan.md) for the initial research. Planned features are not installed features.

## Use online or offline

Open the GitHub Pages site, or download `parallel-bible-reader.zip`, extract the entire archive and open `index.html` in Safari, Chrome or Edge. Keep `data/`, `catalog.js` and `reader.js` beside it. Texts load as local scripts, without a server or fetch/CORS dependency. The download link is for obtaining the package online; it need not be used again from an extracted package.

Installed text editions and verified Bible.is listening choices are available in their respective selectors. Use audio for reading language selects a verified recording in the reading language when one is available; the recording may use a different translation. Some text editions cover only the New Testament. The eight Telugu, Tamil, Kannada, Marathi, Malayalam, Bengali, Odia and Gujarati texts are full Bibles; their verified audio recordings cover the New Testament. Audio needs internet and is not included offline. Audio selection is independent of the displayed text. For editions whose Old Testament chapter coverage has not been verified, the link explicitly opens Matthew 1.

Choose Papyrus Yellow, Blue or Brown under Color theme, and Light or Dark under Display mode. Preferences are saved locally when browser storage is available. Direct links also accept `?theme=blue&mode=dark` (or `papyrus-yellow` / `brown`, `light` / `dark`).

Search selected languages in the current book or all available books. Search loads additional book files as needed. Text alignment follows source verse numbering; source verse ranges appear once. Mechanical transliteration is not pronunciation guidance. See the reader's sources section and LICENSES.md for attribution, adaptation notices and edition-specific licenses.

## Reading tools

The reader remembers the primary and comparison editions, last chapter and verse, text display, text size and audio choice in this browser. A shared passage link overrides the saved reading location and identifies its primary edition. Use Original, Latin or Both under Reading appearance; Latin-script texts are shown once. A− / A+ adjust reading size, and Reading mode hides surrounding controls until you exit it (Escape also exits).

Use ☆ beside a verse to bookmark it. Bookmarks and the seven-reading Start here path are saved on this device only. Each Bible book has a short About guide, clearly separate from scripture. The ↗ button opens verse sharing: copy text, copy an edition-aware link, or use device sharing where supported. If clipboard access is blocked, the text stays available for manual copying. Offline ZIP links can point to the public reader. No account is needed; clearing browser data removes saved progress and bookmarks.

## GitHub Pages

Publish the `main` branch from `/ (root)`. `.nojekyll` ensures static assets are served unchanged. No build, backend or credentials are required. All assets use relative paths and work under a repository subpath.

Coverage: 27 installed text editions and 30 verified audio choices. Recent additions: Chambeali, Gaddi, Kulvi, Kulvi Outer Seraji, Pahari Mahasui, Nepali ULB, Arabic-script Urdu OUCV, and full Telugu, Tamil, Kannada, Marathi, Malayalam, Bengali, Odia and Gujarati IRV Bibles. Urdu OUCV includes ICU orthographic Latin conversion; unwritten vowels are not reconstructed.

## Installed editions

| Edition | Coverage | Original script | Latin conversion |
| --- | --- | --- | --- |
| Hindi — IRV 2019 | Full Bible | Devanagari | Mechanical transliteration |
| Punjabi | Full Bible | Gurmukhi | Mechanical transliteration |
| Haryanvi | New Testament | Devanagari | Mechanical transliteration |
| Urdu (Devanagari) | Full Bible | Devanagari | Mechanical transliteration |
| Dogri | New Testament | Devanagari | Mechanical transliteration |
| Kangri | New Testament | Devanagari | Mechanical transliteration |
| Bilaspuri | New Testament | Devanagari | Mechanical transliteration |
| Mandeali | New Testament | Devanagari | Mechanical transliteration |
| Mahasu pahari — Baghlayani | New Testament | Devanagari | Mechanical transliteration |
| Bhadrawahi | New Testament | Devanagari | Mechanical transliteration |
| KR33/38 — Finnish | Full Bible | Latin | Original Latin text |
| WEB — English | Full Bible | Latin | Original Latin text |
| Bengali — IRV 2019 | Full Bible | Bengali | Mechanical transliteration |
| Pahari Mahasui | New Testament | Devanagari | Mechanical transliteration |
| Chambeali | New Testament | Devanagari | Mechanical transliteration |
| Gaddi | New Testament | Devanagari | Mechanical transliteration |
| Gujarati — IRV 2019 | Full Bible | Gujarati | Mechanical transliteration |
| Kannada — IRV 2019 | Full Bible | Kannada | Mechanical transliteration |
| Kulvi | New Testament | Devanagari | Mechanical transliteration |
| Kulvi — Outer Seraji | New Testament | Devanagari | Mechanical transliteration |
| Malayalam — IRV 2019 | Full Bible | Malayalam | Mechanical transliteration |
| Marathi — IRV 2019 | Full Bible | Devanagari | Mechanical transliteration |
| Nepali — Unlocked Literal Bible | Full Bible | Devanagari | Mechanical transliteration |
| Odia — IRV | Full Bible | Oriya | Mechanical transliteration |
| Tamil — IRV 2019 | Full Bible | Tamil | Mechanical transliteration |
| Telugu — IRV 2019 | Full Bible | Telugu | Mechanical transliteration |
| Urdu — Open Contemporary Version (Arabic script) | Full Bible | Arabic | ICU orthographic; unwritten vowels not reconstructed |

## Listening links

Recordings are streamed from Bible.is and are not bundled in the ZIP. Text and audio may use different translations.

- [Hindi — Indian Revised Version](https://live.bible.is/bible/HINDPI/GEN/1)
- [Awadhi - Easy-to-Read Version](https://live.bible.is/bible/AWAWTC/MAT/1)
- [Awadhi - New India Bible Version (Pavithar Bible)](https://live.bible.is/bible/AWAIBS/MAT/1)
- [बाइबल भोजपुरी पुराना संस्करण](https://live.bible.is/bible/BHOROV/MAT/1)
- [Braj Bhasha - New Life Computer Institute](https://live.bible.is/bible/BRADPI/MAT/1)
- [Marwari - New Life Computer Institute](https://live.bible.is/bible/RWRDPI/MAT/1)
- [New Life Computer Institute](https://live.bible.is/bible/MTRNLC/MAT/1)
- [Wycliffe Bible Tranlsators, Inc.](https://live.bible.is/bible/MAIWBT/MAT/1)
- [2014 Asian Sahyogi Sanstha India Gorakhpur, (U.P.)](https://live.bible.is/bible/MAGSSI/MAT/1)
- [Garhwali Bible (गढ़वाली बाइबिल)](https://live.bible.is/bible/GBMDPI/MAT/1)
- [Soriyali Bible](https://live.bible.is/bible/KFYDPI/MAT/1)
- [Wycliffe Bible Translators, Inc.](https://live.bible.is/bible/LBJWBT/MAT/1)
- [Chambeali — Chambeali Bible (चम्बयाळी बाइबिल)](https://live.bible.is/bible/CDHDPI/MAT/1)
- [Gaddi — DPI Version](https://live.bible.is/bible/GBKDPI/MAT/1)
- [Kulvi — Kulvi Bible (कुल्वी बाइबिल)](https://live.bible.is/bible/KFXDPI/MAT/1)
- [Kulvi — Outer Seraji — Kulvi Outer Seraji Bible](https://live.bible.is/bible/KFXKOS/MAT/1)
- [Pahari Mahasui — Pahari, Mahasu - The Love Fellowship](https://live.bible.is/bible/BFZDPI/MAT/1)
- [Nepali — New Revised Version — New Revised Version](https://live.bible.is/bible/NPINRV/MAT/1)
- [Nepali — DPI — Nepali Unlocked Literal Bible (ULB)](https://live.bible.is/bible/NPIDPI/MAT/1)
- [Kashmiri — BSI — Kashmiri - Bible Society of India](https://live.bible.is/bible/KASBSI/MAT/1)
- [Urdu — Indian Revised Version — Indian Revised Version](https://live.bible.is/bible/URDIRV/MAT/1)
- [Urdu — Easy-to-Read Version — پڑھنے کے لئے آسان](https://live.bible.is/bible/URDWTC/MAT/1)
- [Telugu — Indian Revised Version — Indian Revised Version](https://live.bible.is/bible/TELDPI/MAT/1)
- [Tamil — Indian Revised Version — Indian Revised Version (Davar Audio)](https://live.bible.is/bible/TAMDPI/MAT/1)
- [Kannada — Indian Revised Version — Indian Revised Version](https://live.bible.is/bible/KANDPI/MAT/1)
- [Marathi — Indian Revised Version — Indian Revised Version](https://live.bible.is/bible/MARDPI/MAT/1)
- [Malayalam — Indian Revised Version — Indian Revised Version](https://live.bible.is/bible/MALDPI/MAT/1)
- [Bengali — Indian Revised Version — Indian Revised Version](https://live.bible.is/bible/BENDPI/MAT/1)
- [Odia — Indian Revised Version — Indian Revised Version (Davar Audio)](https://live.bible.is/bible/ORYDPI/MAT/1)
- [Gujarati — Indian Revised Version — Indian Revised Version](https://live.bible.is/bible/GUJDPI/MAT/1)

## Source rights

Edition-specific copyright and attribution notices are in LICENSES.md and in the reader. The reader code MIT license does not replace the scripture licenses.

Latest text addition: [four English comparison editions in 1.22](releases/v1.22/related-projects.md), with source rights and measured coverage.

## RK2012-ristiviitteet — 1.31

[Avaa RK2012 rinnakkain viitteiden kanssa](https://kimble-365.github.io/-parallel-bible-reader/releases/v1.31/?edition=fin-rk2012&compare1=fin-rk2012-xrefs&compare2=&compare3=&layout=source#MAT.1.23). Viitteet ovat erillinen, gzip-pakattu, offline-tallennettava aineisto. Korjausehdotukset säilyvät erillisinä. [Tiedot ja tarkistuksen rajat](releases/v1.31/rk2012-xrefs/README.md).
