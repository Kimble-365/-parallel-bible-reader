# Supplied release-verification fix — adaptation and verification

User supplied Parallel-Bible-Reader-release-fix.zip (10,868 bytes, SHA-256
9edd157ba4abeac5271ccc74eff9e97d23833ea3abe269041ab4008dfa5eb130) and requested
adaptation/testing on a development branch. The input archive is preserved in the
separate review package; its root README/report are not copied over project docs.

Read-only GitHub check: main remained c58d79b607e826eee4e9c3bd897ad6eee16f179d
(root1.33, published workflow override1.30); project/parallel-reader remained
bfd3bbed91de50b9c8512d3de48fdea82da22295 (root1.27). The original defect and
version allowlists remain there. The shared project guard is running under the
previous lexicon work, so this user-requested adaptation uses the separate local
branch codex/release-verification-fix-20261208. No guard or remote ref was changed.

The supplied six tests pass, but independent cases exposed a redirect-only
mismatch that escaped the generic route regex, missing required route elements,
uncovered shared corpus roots, and unconditional later1.28 asset requirements
that do not fit this older project snapshot. Archive-page absence was also
reported too late. These are corrected in the adapted helper.

Root contract: exactly one canonical link, one latest-reader link, and one inline
static launcher. The launcher binds a literal release URL to a variable, optionally
copies query/hash, then calls location.replace(variable.href). This is the actual
root shape on both pinned branches. The whole script must match: examples in
strings/comments, extra JavaScript, and target mutations fail closed. No arbitrary
JavaScript execution or inference from unrelated historical links is used.

Every file in the selected release and every declared local SW asset is checked.
HTML/CSS dependencies and quoted loader-directory prefixes are followed, including
shared code and complete shared data trees. HTML data-path configuration supersedes
unused JS fallbacks. Legacy JSON book-assignment wrappers are included in byte
checking but not interpreted as executable loaders; embedded Office XML is not a
browser asset URL. This is coverage of the repository's static loader conventions,
not proof about arbitrary computed URLs or external provider APIs. Unsupported SW
expressions, escaping symlinks and missing declared roots fail before browser setup.

Existing historical family obligations apply when that historical release exists
in the snapshot and precedes the selected route. Current-release/new family
coverage does not rely on an expanding current-version allowlist. Old inventory
685 paths is a subset of new2221 paths:1536 additions, zero omissions. The reviewed
old enumeration block was evaluated without its original fetch/startup code and
with restricted local-only calls. Current inventory covers629,951,723 source bytes.

43 offline tests pass normally and with Python-O. The pinned production1.33 root
is a fixture; its old1.30 workflow fails before the asset scan. Tests also reject
corrupt new payload hashes, HTTP403, wrong deployed roots and ambiguous configuration.
An offline file-backed HTTP double executes the real verifier over all2221 actual
project files; this is explicitly not a Pages request or browser success.
Measured preflight+inventory2.410s; complete offline hash simulation3.296s on this
shared environment; these are observations, not timing acceptance thresholds.

The preview/history job, triggers and contents:read permission remain unchanged.
Unit tests and preflight precede browser installation in the published job.
No Scripture, source bytes, edition identity, runtime, root redirect or user stores
are modified. The existing root-route browser test was attempted and fails before
app execution at socket.socket with PermissionError:[Errno1]Operation not permitted.
No expanded execution approval is fabricated. Live Pages verification, Actions,
merge and deployment were not performed. The other native/lexicon project work
remains separate and is not declared complete by this correction.

## Follow-up: explicit push and browser retry authorization

User subsequently requested browser retry and GitHub push. Local retry again
failed at socket creation, before app execution. A branch-scoped read-only review
workflow was added; codeab574b7b576c7eca73ba3b18a8b60ae2571d6d5a was pushed with
an expected-head fast-forward on codex/release-verification-fix-20261208.
Run48047715475/job147413087903 passes with actual logs inspected:43+43tests,
2221-file preflight, actual Chromium root/legacy pass. Chromium151.0.7922.34 and
Playwright1.62.0 identities plus exact source SHA256 values are in the CI report.
No actual live Pages comparison or deployment occurred; main/project refs and
the independent lexicon guard remain unchanged. The earlier no-push/no-CI notes
describe the original local preparation phase, not this authorized follow-up.
