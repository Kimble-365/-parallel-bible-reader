'use strict';
// Small release overlay: reuse the frozen 1.30 catalog without duplicating it.
(()=>{
 const catalog=window.BibleCatalog;
 if(catalog.editions.some(e=>e.id==='fin-rk2012-xrefs'))return;
 const rk=catalog.editions.find(e=>e.id==='fin-rk2012');
 if(!rk)throw Error('RK2012 source edition is missing');
 const identity={ISA:'LAM',JER:'ISA',LAM:'JER'},book=b=>identity[b]||b;
 rk.positions=rk.positions.map(([b,c])=>[book(b),c]);
 rk.book_codes=rk.book_codes.map(book);
 rk.data_group='rk2012-text-source-map';
 rk.method+=' Source-book identities read from source_book metadata, 2026-12-01.';
 const refs=JSON.parse(JSON.stringify(rk));
 Object.assign(refs,{id:'fin-rk2012-xrefs',label:'RK2012 — alkuperäiset ristiviitteet',title:'RK2012 ristiviitteet',resource_kind:'commentary',data_group:'rk2012-xrefs',scope:'66 books · original references; content review pending',attribution:'User-provided RK2012 cross-reference lists; proposals kept separate',license:'User-provided reference facts; original Bible text not included',license_url:'rk2012-xrefs/README.md',reference_label:'RK2012 · alkuperäisviitteet · sisältötarkastus kesken'});
 catalog.editions.push(refs);catalog.release_version='1.31';
})();
