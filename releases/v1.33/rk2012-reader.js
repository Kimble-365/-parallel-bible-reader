'use strict';
window.ReaderRk2012=(()=>{
 const ready=import('./rk2012Xrefs.mjs').then(m=>m.createRk2012Xrefs({base:'rk2012-xrefs',decodeGzip:(b,n)=>ReaderCompression.unpack(b,n,1048576)}));
 async function loadBook(book,{signal}={}){
  const data=await (await ready).loadBook(book,{signal});
  return {book,editions:{'fin-rk2012-xrefs':data.rows.map(r=>[r[0],r[1],'RK2012 '+r[0]+':'+r[4],null,null,null,null,{native_reference:r[0]+':'+r[4],blocks:[
   ...r[3].map(text=>({text})),{targets:r[2].map(t=>({book:t[0],chapter:t[5],verse:t[6],end_chapter:t[7],end_verse:t[8],label:t[0]+' '+t[1]+':'+t[2]+(t[1]===t[3]&&t[2]===t[4]?'':'–'+t[3]+':'+t[4]),source_rows:t[9],status:'pending'}))}
  ]}])}};
 }
 async function loadText(book,{signal}={}){
  const m=await (await ready).manifest();const source=Object.keys(m.source_book_aliases).find(k=>m.source_book_aliases[k]===book);if(!source)throw Error('Missing RK source book');
  const expected=ReaderReferencePacks[source];const response=await fetch('study-data/'+source+'.json?v=rk-source-20261201',{signal});if(!response.ok)throw Error('RK source text unavailable');
  const bytes=new Uint8Array(await response.arrayBuffer());if(bytes.length!==expected.bytes)throw Error('Incomplete RK source');
  const sha=[...new Uint8Array(await crypto.subtle.digest('SHA-256',bytes))].map(n=>n.toString(16).padStart(2,'0')).join('');if(sha!==expected.sha256)throw Error('RK source checksum mismatch');
  const rows=JSON.parse(new TextDecoder().decode(bytes)).editions['fin-rk2012'];if(!Array.isArray(rows))throw Error('Missing RK text');
  return {book,editions:{'fin-rk2012':rows}};
 }
 return {loadBook,loadText};
})();
