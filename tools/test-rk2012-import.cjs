// Exercise the actual v1.29 importer, not a parallel parser implementation.
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const assert = require('node:assert/strict');
const { webcrypto } = require('node:crypto');
const root = path.resolve(__dirname, '..');
global.window = {};
global.crypto = webcrypto;
vm.runInThisContext(fs.readFileSync(path.join(root, 'releases/v1.29/catalog.js'), 'utf8'));
vm.runInThisContext(fs.readFileSync(path.join(root, 'releases/v1.29/bible-import.js'), 'utf8'));
(async () => {
  const base = path.join(root, 'texts/rk2012-v001');
  const expected = JSON.parse(fs.readFileSync(path.join(base, 'bible.json'), 'utf8')).verses;
  for (const name of ['bible.json', 'RK2012.import.txt']) {
    const bytes = fs.readFileSync(path.join(base, name));
    const file = { name, size: bytes.length, arrayBuffer: async () =>
      bytes.buffer.slice(bytes.byteOffset, bytes.byteOffset + bytes.byteLength) };
    const parsed = await window.ReaderBibleImport.parse([file], {
      title: 'Raamattu Kansalle 2012', language: 'fi', script: 'Latin',
      rights: '© Raamattu Kansalle ry; repository publication authorized by rights-holder representative',
    }, window.BibleCatalog.books);
    assert.equal(parsed.summary.books, 66);
    assert.equal(parsed.summary.verses, 31102);
    const actual = new Map(Object.entries(parsed.books).flatMap(([book, rows]) =>
      rows.map(r => [`${book}|${r[0]}|${r[1]}`, r[2]])));
    for (const row of expected) {
      assert.equal(actual.get(`${row.book}|${row.chapter}|${row.verse}`), row.text);
    }
    console.log(`PASS ${name}: actual reader parser, 66 books, 31102 exact verse texts`);
  }
})().catch(error => { console.error(error); process.exitCode = 1; });
