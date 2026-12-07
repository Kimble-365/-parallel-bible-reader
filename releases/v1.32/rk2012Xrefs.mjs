// Same bounded gzip/base64 reader in OneWay and Parallel Bible Reader.
export const RK_BOOKS='GEN EXO LEV NUM DEU JOS JDG RUT 1SA 2SA 1KI 2KI 1CH 2CH EZR NEH EST JOB PSA PRO ECC SNG ISA JER LAM EZK DAN HOS JOL AMO OBA JON MIC NAM HAB ZEP HAG ZEC MAL MAT MRK LUK JHN ACT ROM 1CO 2CO GAL EPH PHP COL 1TH 2TH 1TI 2TI TIT PHM HEB JAS 1PE 2PE 1JN 2JN 3JN JUD REV'.split(' ');
export function createRk2012Xrefs({base,fetchImpl=globalThis.fetch,decodeGzip,cacheSize=8}){
 if(!Number.isInteger(cacheSize)||cacheSize<1||cacheSize>66)throw Error('Invalid RK cache size');
 const cache=new Map();let manifestPromise;
 async function manifest(){if(!manifestPromise)manifestPromise=(async()=>{const r=await fetchImpl(base+'/manifest.json');if(!r.ok)throw Error('RK2012 manifest unavailable');const m=await r.json();if(m.format!=='rk2012-xrefs-v1'||m.proposals_applied!==false)throw Error('Unexpected RK2012 package');return m;})().catch(e=>{manifestPromise=null;throw e});return manifestPromise;}
 async function loadBook(book,{signal}={}){
  if(signal?.aborted)throw signal.reason;
  if(!RK_BOOKS.includes(book))throw Error('Unknown RK book');
  if(cache.has(book)){const x=cache.get(book);cache.delete(book);cache.set(book,x);return x;}
  const m=await manifest(),part=m.books[book];
  if(!part||!Number.isInteger(part.bytes)||part.bytes>1048576||!Number.isInteger(part.gzip_bytes)||part.gzip_bytes>1048576||part.path!==book+'.json.gz.b64')throw Error('Invalid RK part declaration');
  const r=await fetchImpl(base+'/'+part.path,{signal});if(!r.ok||!r.body)throw Error('RK2012 book unavailable: '+book);
  const reader=r.body.getReader(),chunks=[];let size=0;
  try{for(;;){if(signal?.aborted)throw signal.reason;const {done,value}=await reader.read();if(done)break;size+=value.length;if(size>Math.ceil(part.gzip_bytes/3)*4+8)throw Error('RK transport exceeds declaration');chunks.push(value);}}catch(e){await reader.cancel().catch(()=>{});throw e;}
  const bytes=new Uint8Array(size);let offset=0;for(const c of chunks){bytes.set(c,offset);offset+=c.length;}
  const text=new TextDecoder('ascii',{fatal:true}).decode(bytes);if(!/^[A-Za-z0-9+/]*={0,2}$/.test(text))throw Error('Invalid RK base64');
  const zipped=Uint8Array.from(atob(text),c=>c.charCodeAt(0));if(zipped.length!==part.gzip_bytes)throw Error('Incomplete RK package');
  const hash=[...new Uint8Array(await crypto.subtle.digest('SHA-256',zipped))].map(n=>n.toString(16).padStart(2,'0')).join('');if(hash!==part.sha256)throw Error('RK checksum mismatch');
  const raw=await decodeGzip(zipped,part.bytes);if(raw.length!==part.bytes)throw Error('Incomplete RK JSON');
  const data=JSON.parse(new TextDecoder('utf-8',{fatal:true}).decode(raw));if(data.book!==book||data.format!==m.format||!Array.isArray(data.rows))throw Error('Unexpected RK book');
  if(signal?.aborted)throw signal.reason;
  cache.set(book,data);while(cache.size>cacheSize)cache.delete(cache.keys().next().value);return data;
 }
 return {manifest,loadBook};
}
