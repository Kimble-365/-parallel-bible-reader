"""Derive the published route and verify its local asset inventory, without network."""
from __future__ import annotations

import ast
from collections import deque
from html.parser import HTMLParser
import os
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

_VERSION = re.compile(r'[0-9]+\.[0-9]+\Z')
_ROUTE = re.compile(r'(?:^|/)releases/v([0-9]+\.[0-9]+)/\Z')
# Historical regression obligations are independent of future version allowlists.
# Only releases represented in this snapshot and preceding its active route apply.
_HISTORICAL = (
    ('1.13', ('extra-data/JHN.js',)),
    ('1.14', ('extra-data', 'sources')),
    ('1.15', ('extra-data', 'sources')),
    ('1.18', ('packed-data', 'japanese-data', 'sources')),
    ('1.19', ('ruby-data',)),
    ('1.25', ('syriac-data', 'syriac-index', 'syriac-lexicon', 'sources')),
    ('1.28', ('study-data', 'sources/tsk')),
)


class _RootPage(HTMLParser):
    def __init__(self):
        super().__init__()
        self.canonical, self.latest, self.scripts = [], [], []
        self.inline = False

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if tag in {'link', 'a', 'script'} and len(values) != len(attrs):
            raise ValueError('Duplicate attributes in root route markup')
        if tag == 'link' and 'canonical' in (values.get('rel') or '').split():
            self.canonical.append(values.get('href'))
        if tag == 'a' and values.get('id') == 'latest-reader':
            self.latest.append(values.get('href'))
        if tag == 'script':
            self.inline = not values.get('src')
            self.scripts.append('' if self.inline else None)

    def handle_endtag(self, tag):
        if tag == 'script':
            self.inline = False

    def handle_data(self, data):
        if self.inline:
            self.scripts[-1] += data


def _route(value, label):
    if not isinstance(value, str):
        raise ValueError(f'Missing {label} release route')
    url = urlsplit(value)
    match = _ROUTE.search(url.path)
    if not match or url.query or url.fragment or url.scheme not in ('', 'http', 'https'):
        raise ValueError(f'Unsupported {label} release route: {value!r}')
    return match.group(1)


def published_version(index_html: str) -> str:
    """Use canonical as authority; require actual redirect and latest link agreement.

    The supported redirect is the repository's static ``target = new URL(...)``
    followed by ``location.replace(target.href)``. Unknown/dynamic redirect forms
    fail closed rather than guessing a version from unrelated links or prose.
    """
    page = _RootPage()
    page.feed(index_html)
    if len(page.canonical) != 1 or len(page.latest) != 1:
        raise ValueError('index.html requires exactly one canonical and latest-reader link')
    if len(page.scripts) != 1 or not isinstance(page.scripts[0], str):
        raise ValueError('index.html requires exactly one supported JavaScript redirect')
    # Match the complete static launcher, not suggestive text in a comment or
    # quoted example. Extra/dynamic JS fails closed rather than being evaluated.
    redirect = re.fullmatch(
        r"\s*(?:const|let|var)\s+(?P<target>[A-Za-z_$][\w$]*)\s*=\s*new\s+URL\(\s*"
        r"(?P<quote>['\"])(?P<url>[^'\"]+)(?P=quote)\s*,\s*(?:window\.)?location\.href\s*\)\s*;\s*"
        r"(?:(?P=target)\.search\s*=\s*location\.search\s*;\s*)?"
        r"(?:(?P=target)\.hash\s*=\s*location\.hash\s*;\s*)?"
        r"(?:window\.)?location\.replace\(\s*(?P=target)\.href\s*\)\s*;?\s*",
        page.scripts[0],
    )
    if redirect is None:
        raise ValueError('index.html requires exactly one supported JavaScript redirect')
    versions = [_route(page.canonical[0], 'canonical'), _route(redirect['url'], 'redirect'),
                _route(page.latest[0], 'latest-reader')]
    if len(set(versions)) != 1:
        raise ValueError('index.html must reference exactly one release version in canonical, redirect and latest-reader; found ' + str(versions))
    return versions[0]


def _assets(text, label):
    match = re.search(r'\bconst\s+ASSETS\s*=\s*\[(.*?)\]\s*;', text, re.S)
    if not match:
        raise ValueError(f'Could not find the ASSETS array in {label}')
    # The actual repository uses a literal string array. literal_eval does not
    # execute JS/Python. Unsupported dynamic expressions fail before browser setup.
    try:
        assets = ast.literal_eval('[' + match.group(1) + ']')
    except (ValueError, SyntaxError) as error:
        raise ValueError(f'ASSETS must be a static string array in {label}') from error
    if not assets or not all(isinstance(value, str) and value for value in assets):
        raise ValueError(f'ASSETS must be a nonempty string array in {label}')
    return assets


class _HTMLAssets(HTMLParser):
    def __init__(self):
        super().__init__()
        self.values = []
        self.path_overrides = {}

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag in {'script', 'img', 'source', 'iframe', 'audio', 'video'} and attrs.get('src'):
            self.values.append(attrs['src'])
        if tag == 'link' and attrs.get('href') and set((attrs.get('rel') or '').split()) & {'stylesheet', 'icon', 'manifest', 'preload'}:
            self.values.append(attrs['href'])
        for key, value in attrs.items():
            if key.startswith('data-') and key.endswith('-path') and value:
                self.values.append(value)
                name = re.sub(r'-([a-z])', lambda m: m[1].upper(), key[5:])
                self.path_overrides[name] = value


def _js_strings(text):
    """Yield complete JS string tokens, skipping comments and regex literals.

    Embedded Office XML is one string token, not a series of browser URLs.
    Only directory-prefixed template URLs are supported for dynamic data names.
    """
    identifier = re.compile(r'[A-Za-z_$][\w$]*')
    i, previous = 0, ''
    while i < len(text):
        c = text[i]
        if c.isspace():
            i += 1
            continue
        if text.startswith('//', i):
            end = text.find('\n', i + 2)
            i = len(text) if end < 0 else end + 1
            continue
        if text.startswith('/*', i):
            end = text.find('*/', i + 2)
            if end < 0:
                raise ValueError('Unterminated JS comment in asset source')
            i = end + 2
            continue
        if c == '/' and (not previous or previous in '=(:,[!&|?{};' or previous in {'return', 'case', 'throw'}):
            i += 1
            in_class = False
            while i < len(text):
                if text[i] == '\\':
                    i += 2
                    continue
                if text[i] == '[':
                    in_class = True
                elif text[i] == ']':
                    in_class = False
                elif text[i] == '/' and not in_class:
                    i += 1
                    while i < len(text) and text[i].isalpha():
                        i += 1
                    break
                i += 1
            previous = 'literal'
            continue
        if c in '\'"`':
            quote, start = c, i
            i += 1
            while i < len(text) and text[i] != quote:
                i += 2 if text[i] == '\\' else 1
            if i >= len(text):
                raise ValueError('Unterminated JS string in asset source')
            raw = text[start + 1:i]
            i += 1
            previous = 'literal'
            if quote == '`':
                value = raw.split('${', 1)[0]
            else:
                try:
                    value = ast.literal_eval(quote + raw.replace('\\/', '/') + quote)
                except (ValueError, SyntaxError):
                    continue  # Non-URL engine-specific escape in a code string.
            if re.match(r'(?:\.\.?/|[A-Za-z0-9_-]+/)', value):
                if quote == '`' and '${' in raw and not value.endswith('/'):
                    raise ValueError('Computed asset URL needs an explicit directory prefix')
                yield value, start
            continue
        if c.isalpha() or c in '_$':
            match = identifier.match(text, i)
            previous = match[0]
            i += len(previous)
        else:
            previous = c
            i += 1


def release_paths(root: Path, version: str) -> set[str]:
    """Every current file, SW asset, and local runtime directory dependency.

    Quoted local directory prefixes in loaders (including concatenated book URLs)
    bring their complete trees into coverage. Shared loader code is scanned in
    turn. This does not claim to evaluate arbitrary computed URLs or external APIs;
    it covers the repository's static loader convention without version allowlists.
    """
    root = root.resolve()
    if not _VERSION.fullmatch(version):
        raise ValueError('Invalid release version')
    app = root / 'releases' / ('v' + version)
    if not app.is_dir():
        raise FileNotFoundError(f'Release directory does not exist: {app}')
    marker = app / 'VERSION'
    if not marker.is_file() or marker.read_text(encoding='utf-8').strip() != version:
        raise ValueError(f'{marker} must contain the selected release version {version}')
    paths, pending, scanned = set(), deque(), set()
    config = _HTMLAssets()
    config.feed((app / 'index.html').read_text(encoding='utf-8'))

    def checked(path):
        if path.is_symlink():
            raise ValueError(f'Release asset symlink is unsupported: {path}')
        resolved = path.resolve()
        try:
            resolved.relative_to(root)
        except ValueError as error:
            raise ValueError(f'Release asset escapes repository root: {path}') from error
        return resolved

    def add_file(path, scan=True):
        path = checked(path)
        if not path.is_file():
            raise FileNotFoundError(f'Release asset is missing: {path.relative_to(root)}')
        name = path.relative_to(root).as_posix()
        if name not in paths:
            paths.add(name)
            if scan and path.suffix in {'.js', '.css', '.html'}:
                # Book bundles are JSON in a legacy assignment wrapper. They
                # remain in byte verification, but are not executable loaders.
                with path.open('rb') as stream:
                    prefix = stream.read(256)
                data_bundle = path.suffix == '.js' and re.search(
                    rb'window\.(?:ExtraBibleBooks|BibleBooks)(?:\s*=|\[)', prefix)
                if not data_bundle:
                    pending.append(path)

    def add_tree(path):
        path = checked(path)
        if not path.is_dir():
            raise FileNotFoundError(f'Release asset directory is missing: {path.relative_to(root)}')
        for item in path.rglob('*'):
            if item.is_symlink():
                raise ValueError(f'Release asset symlink is unsupported: {item}')
            if item.is_file():
                add_file(item)

    def dependency(value, parent, required=True, local_only=False):
        url = urlsplit(value)
        if url.scheme or url.netloc or not url.path or url.path.startswith('/'):
            if local_only:
                raise ValueError('Service-worker asset must be a repository-relative local URL: ' + value)
            return  # External/provider URLs are a separate contract.
        path = checked(parent / unquote(url.path))
        if path.is_dir():
            if path in {root, root / 'releases'} or (path.parent == root / 'releases' and re.fullmatch(r'v[0-9]+\.[0-9]+', path.name)):
                add_file(path / 'index.html')
            else:
                add_tree(path)
        elif path.is_file() or required:
            add_file(path)

    for name in ('index.html', 'legacy/index.html', 'releases/index.html'):
        add_file(root / name, scan=False)
    add_tree(app)
    for asset in _assets((app / 'sw.js').read_text(encoding='utf-8'), app / 'sw.js'):
        dependency(asset, app, local_only=True)

    selected = tuple(map(int, version.split('.')))
    for old, children in _HISTORICAL:
        base = root / 'releases' / ('v' + old)
        if base.is_dir() and tuple(map(int, old.split('.'))) <= selected:
            for child in children:
                candidate = base / child
                add_tree(candidate) if not candidate.suffix else add_file(candidate)

    # Explicit local path prefixes, not every arbitrary JS string or quoted URL.
    while pending:
        path = pending.popleft()
        if path in scanned:
            continue
        scanned.add(path)
        text = path.read_text(encoding='utf-8')
        if path.suffix == '.html':
            parser = _HTMLAssets()
            parser.feed(text)
            for value in parser.values:
                dependency(value, path.parent)
        elif path.suffix == '.css':
            for match in re.finditer(r'url\(\s*[\'\"]?([^\s\)\'\"]+)', text):
                dependency(match.group(1), path.parent)
        else:
            for value, position in _js_strings(text):
                # Respect the HTML-configured data root instead of requiring an
                # unused JS fallback. Bare strings in external-source manifests
                # are provider-relative; include them only if they exist locally.
                before = text[max(0, position - 100):position]
                fallback = re.search(r'dataset\.(\w+)\s*\|\|\s*$', before)
                if fallback and fallback[1] in config.path_overrides:
                    dependency(config.path_overrides[fallback[1]], app)
                    continue
                direct = re.search(r'\b(?:fetch|new\s+URL)\(\s*$', before)
                dependency(value, path.parent, required=value.startswith('.') or bool(fallback) or bool(direct))
    return paths


def _job(workflow, identity):
    match = re.search(rf'(?ms)^  {re.escape(identity)}:\s*\n(?P<body>.*?)(?=^  [A-Za-z0-9_-]+:|\Z)', workflow)
    return match.group(0) if match else ''


def preflight(root: Path) -> str:
    root = root.resolve()
    version = published_version((root / 'index.html').read_text(encoding='utf-8'))
    workflow = (root / '.github/workflows/reader-preview.yml').read_text(encoding='utf-8')
    published = _job(workflow, 'published-reader')
    if not published:
        raise ValueError('reader-preview.yml has no published-reader job')
    # Preserve version-specific preview regressions, while rejecting global,
    # published-job and step/run overrides, including inline YAML maps.
    outside_preview = workflow.replace(_job(workflow, 'reader'), '')
    uncommented = '\n'.join(line for line in outside_preview.splitlines() if not line.lstrip().startswith('#'))
    if re.search(r'\bREADER_VERSION\b', uncommented) or 'READER_VERSION' in os.environ:
        raise ValueError('published-reader must not override READER_VERSION; derive it from index.html')
    if re.search(r'(?m)^\s*(?:env|<<):[^\n]*[&*]', uncommented):
        raise ValueError('Published environment indirection is unsupported; use the root-derived release')
    release_paths(root, version)
    return version
