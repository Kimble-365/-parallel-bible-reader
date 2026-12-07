const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const assert = require('node:assert/strict');
const { webcrypto } = require('node:crypto');
const root = path.resolve(__dirname, '..');
const release = path.join(root, 'releases/v1.30');
global.window = global;
Object.defineProperty(global, 'crypto', {value: webcrypto, configurable: true});
Object.defineProperty(global, 'navigator', {value: {onLine: true}, configurable: true});
global.location = {href: 'http://reader.test/releases/v1.30/'};
global.document = {documentElement: {dataset: {dataPath: '../../data/'}}};
// Deterministic IndexedDB-shaped store for the existing offline library.
const stores = new Map(['texts', 'metadata', 'editions'].map(name => [name, new Map()]));
const db = {
  createObjectStore(name) { if (!stores.has(name)) stores.set(name, new Map()); },
  close() {},
  transaction() {
    const tx = {objectStore(name) {
      const store = stores.get(name);
      const request = value => {
        const result = {result: structuredClone(value)};
        setImmediate(() => result.onsuccess?.());
        return result;
      };
      return {
        get(key) { return request(store.get(key)); },
        getAll() { return request([...store.values()]); },
        put(value, key) { store.set(key, structuredClone(value)); },
        delete(key) { store.delete(key); },
      };
    }};
    setImmediate(() => tx.oncomplete?.());
    return tx;
  },
};
global.indexedDB = {open() {
  const request = {result: db};
  setImmediate(() => request.onsuccess?.());
  return request;
}};
let networkCalls = 0;
global.fetch = async url => {
  networkCalls++;
  const pathname = new URL(url).pathname;
  assert.ok(pathname.startsWith('/releases/v1.30/study-data/'));
  return new Response(fs.readFileSync(path.join(root, pathname)), {status: 200});
};
for (const file of ['catalog.js', 'reference-manifest.js', 'offline-library.js']) {
  vm.runInThisContext(fs.readFileSync(path.join(release, file), 'utf8'));
}
(async () => {
  const id = 'fin-rk2012';
  const entry = BibleCatalog.editions.find(e => e.id === id);
  assert.ok(entry && entry.available && !entry.private_local);
  assert.equal(entry.books, 66);
  const correctChapters = {ISA: [66, 1291], JER: [52, 1364], LAM: [5, 154]};
  for (const [book, [last]] of Object.entries(correctChapters)) {
    assert.deepEqual(entry.positions.filter(([code]) => code === book).map(([, n]) => n),
      Array.from({length:last}, (_, i) => i + 1));
    const stale = `${BibleCatalog.version}|${id}|${book}`;
    stores.get('texts').set(stale, [[1, 1, 'obsolete mislabeled pack']]);
    stores.get('metadata').set(stale, {id, book, revision:BibleCatalog.version});
    await assert.rejects(ReaderOffline.loadBook(book, [id], {savedOnly:true}), /not saved/);
  }
  assert.ok(!(await ReaderOffline.list()).some(x => x.id === id));
  const expected = JSON.parse(fs.readFileSync(path.join(root, 'texts/rk2012-v001/bible.json'), 'utf8')).verses;
  let count = 0;
  for (const code of entry.book_codes) {
    const file = path.join(release, 'study-data', code + '.json');
    const old = JSON.parse(fs.readFileSync(path.join(root, 'releases/v1.29/study-data', code + '.json'), 'utf8'));
    const current = JSON.parse(fs.readFileSync(file, 'utf8'));
    for (const [key, rows] of Object.entries(old.editions)) assert.deepEqual(current.editions[key], rows);
    const loaded = await ReaderOffline.loadBook(code, [id]);
    const wanted = expected.filter(r => r.book === code).map(r => [r.chapter, r.verse, r.text, null, null]);
    assert.deepEqual(loaded.editions[id], wanted);
    if (correctChapters[code]) {
      const [last, verses] = correctChapters[code];
      assert.equal(loaded.editions[id].length, verses);
      assert.deepEqual(loaded.editions[id][0].slice(0, 2), [1, 1]);
      assert.equal(loaded.editions[id].at(-1)[0], last);
    }
    count += wanted.length;
  }
  assert.equal(count, 31102);
  await ReaderOffline.download([id]);
  const beforeOffline = networkCalls;
  navigator.onLine = false;
  for (const code of entry.book_codes) {
    const saved = await ReaderOffline.loadBook(code, [id], {savedOnly: true});
    assert.ok(saved.editions[id].length > 0);
    if (correctChapters[code]) {
      assert.equal(saved.editions[id].length, correctChapters[code][1]);
      assert.deepEqual(stores.get('texts').get(`${BibleCatalog.version}|${id}|${code}`),
        [[1, 1, 'obsolete mislabeled pack']]);
    }
  }
  assert.equal(networkCalls, beforeOffline);
  assert.equal((await ReaderOffline.list()).filter(x => x.id === id).length, 66);
  console.log('PASS public RK2012: 66 hash-checked books, 31102 exact verses, all prior text data unchanged, offline save and saved-only reload without network');
})().catch(error => { console.error(error); process.exitCode = 1; });
