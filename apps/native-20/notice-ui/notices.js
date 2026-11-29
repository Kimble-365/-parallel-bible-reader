'use strict';
(()=>{
 const status=document.querySelector('#status'),list=document.querySelector('#packages');let index;
 const hash=async bytes=>Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',bytes)),b=>b.toString(16).padStart(2,'0')).join('');
 async function checked(path,expected,size){const response=await fetch(path,{cache:'no-store'});if(!response.ok)throw Error('Local source is unavailable.');const bytes=await response.arrayBuffer();if((size!==undefined&&bytes.byteLength!==size)||await hash(bytes)!==expected)throw Error('Source checksum did not match; nothing was exported.');return bytes;}
 function render(){const query=document.querySelector('#search').value.trim().toLowerCase();list.replaceChildren();let count=0;
  for(const p of index.packages){if(![p.name,p.version,p.license||''].join(' ').toLowerCase().includes(query))continue;count++;
   const row=document.createElement('article'),title=document.createElement('strong'),info=document.createElement('p'),button=document.createElement('button');
   title.textContent=p.name+' '+p.version;info.textContent='Declared licence: '+(p.license||'Not recorded')+(p.reviewStatus!=='archive-notice-present'?' · Attribution review pending.':'');
   button.type='button';button.textContent='Download original source';button.addEventListener('click',async()=>{button.disabled=true;status.textContent='Checking local source…';try{const bytes=await checked(p.path,p.sha256,p.bytes);if(bytes.byteLength>25*1024*1024)throw Error('This source exceeds the export limit.');const url=URL.createObjectURL(new Blob([bytes],{type:'application/octet-stream'})),a=document.createElement('a');a.href=url;a.download=p.exportName;a.click();setTimeout(()=>URL.revokeObjectURL(url),60000);status.textContent='Source checksum verified. The export uses the original archive bytes.';}catch(e){status.textContent=String(e.message||e);}finally{button.disabled=false;}});
   row.append(title,info,button);list.append(row);
  }document.querySelector('#count').textContent=count+' of '+index.packages.length+' dependencies';
 }
 document.querySelector('#search').addEventListener('input',()=>{if(index)render();});
 document.querySelector('#show-notices').addEventListener('click',async()=>{if(!index)return;try{const bytes=await checked('ARCHIVED-NOTICES.txt',index.noticeSha256);const pre=document.querySelector('#notice-text');pre.textContent=new TextDecoder('utf-8',{fatal:true}).decode(bytes);pre.hidden=false;status.textContent='Included licence texts verified and opened locally.';}catch(e){status.textContent=String(e.message||e);}});
 fetch('source-index.json').then(r=>{if(!r.ok)throw Error('Local source list is unavailable.');return r.json();}).then(data=>{index=data;render();status.textContent='Local licences and source archives are ready.';}).catch(e=>{status.textContent=String(e.message||e);});
})();
