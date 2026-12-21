'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs');
const viewer=require('../../davarqadosh/concordance-viewer.js');
function fixture(status='source_link'){
 const sourceHash='a'.repeat(64),dictHash='b'.repeat(64),sourceId='stepbible-tagnt-original:'+sourceHash,dictId='stepbible-tbesg:'+dictHash;
 const sourceWord='Mat.15.6{15.5}#01=k',ref='Mat.15.6{15.5}',field=status==='composite_unparsed'?'G1473=P-1NS + G2532=CONJ':'G0001=N-NSF';
 const fields=[sourceWord,'test (fixture)','translation',field,'headword', 'NA28+TR','','publisher variant','','submeaning','#01','G0001','','','','',''];
 const word={id:sourceId+':'+sourceWord,source_id:sourceId,source_word_id:sourceWord,word_reference:ref+'#01',word_type:'k',verse_reference:ref,language:'grc',publisher_fields:fields,form_field:fields[1],lexical_grammar_field:field,editions:fields[5],spelling_variants:fields[7],publisher_submeaning:fields[9],surface_text:'test',surface_parse_status:'exact_parenthetical_transliteration_format',raw_line_sha256:'c'.repeat(64),contextual_assignments:[],contextual_status:'unreviewed',cross_view_research:[],dictionary_link:{entry_key:status==='source_link'?'G0001':null,dictionary_entry_id:status==='source_link'?dictId+':dStrong:G0001':null,dstrong:status==='composite_unparsed'?null:'G0001',morphology:status==='composite_unparsed'?null:'N-NSF',status,contextual_review:'unreviewed'}};
 return {format:'davarqadosh-upstream-verse-concordance/1',verse_reference:ref,inputs:{registry_sha256:'d'.repeat(64),overlay_sha256:'e'.repeat(64)},sources:[{id:sourceId,sha256:sourceHash},{id:dictId,sha256:dictHash}],dictionary_inventory:status==='source_link'?[{entry_key:'G0001',id:dictId+':dStrong:G0001',source_id:dictId,headword:'test',record_kind:'publisher_dictionary_inventory',contextual_adoption:false,primary_sense_rank:null,publisher_fields:['G0001','G0001 =','G0001','test','test','N','gloss','<img src=x onerror=alert(1)>'],raw_line_sha256:'f'.repeat(64)}]:[],occurrences:[word],coverage:{source_word_rows:999,original_occurrences_with_contextual_assignments:999}};
}
const x=fixture(),before=JSON.stringify(x),m=viewer.validate(x);assert.equal(m.kind,'upstream');assert.equal(m.counts.words,1);assert.equal(m.counts.sourceLinks,1);assert.equal(m.counts.originalContextualAssignments,0);assert.equal(JSON.stringify(x),before);
for(const status of ['missing_exact_dStrong','composite_unparsed','incomplete_dictionary_entry']){const model=viewer.validate(fixture(status));assert.equal(model.counts.sourceLinks,0);assert.equal(model.counts.unreviewedWords,1)}
for(const change of [d=>d.occurrences.push(d.occurrences[0]),d=>d.occurrences[0].publisher_fields[0]='wrong',d=>d.occurrences[0].verse_reference='Mat.15.6',d=>d.occurrences[0].dictionary_link.dictionary_entry_id='other',d=>d.occurrences[0].contextual_assignments.push({status:'reviewed'}),d=>d.occurrences[0].contextual_status='reviewed',d=>d.dictionary_inventory[0].contextual_adoption=true,d=>d.dictionary_inventory[0].primary_sense_rank=1]){
 const bad=structuredClone(x);change(bad);assert.throws(()=>viewer.validate(bad),/Invalid concordance/);
}
if(process.argv[2]){
 const real=JSON.parse(fs.readFileSync(process.argv[2],'utf8')),model=viewer.validate(real);assert.equal(model.counts.words,8);assert.equal(model.counts.relatedAssignments,8);assert.equal(model.counts.originalContextualAssignments,0);
 for(const change of [d=>d.occurrences[0].cross_view_research[0].adopted_for_original_occurrence=true,d=>d.occurrences[0].cross_view_research[0].derived_occurrence.position=2,d=>d.occurrences[0].cross_view_research[0].related_contextual_assignments[0].token_id='wrong']){const bad=structuredClone(real);change(bad);assert.throws(()=>viewer.validate(bad),/Invalid concordance/)}
}
console.log('PASS: original publisher fields, literal verse identity, exact dictionary links, recomputed coverage, unresolved statuses, and cross-view adoption/identity rejection');

async function verifyFullStream(file){
 const readline=require('node:readline'),reader=readline.createInterface({input:fs.createReadStream(file),crlfDelay:Infinity});
 let header=null,summary=null,words=0,verses=0,related=0,largestSingleVerseBytes=0;const entries=new Map(),statuses={source_link:0,missing_exact_dStrong:0,composite_unparsed:0,incomplete_dictionary_entry:0};
 for await(const line of reader){
  const r=JSON.parse(line);
  if(r.record_type==='header')header=r;
  else if(r.record_type==='dictionary_entry')entries.set(r.entry_key,r);
  else if(r.record_type==='verse'){
   assert.ok(header);const wanted=new Set(r.occurrences.map(w=>w.dictionary_link.entry_key).filter(k=>k!==null));
   const single={...r,inputs:{registry_sha256:header.registry_sha256,overlay_sha256:header.overlay_sha256},sources:header.sources,dictionary_inventory:[...wanted].map(k=>entries.get(k))};
   const bytes=Buffer.byteLength(JSON.stringify(single),'utf8')+1;largestSingleVerseBytes=Math.max(largestSingleVerseBytes,bytes);assert.ok(bytes<=viewer.MAX_BYTES);
   const model=viewer.validate(single);
   words+=model.counts.words;verses++;related+=model.counts.relatedAssignments;
   for(const w of r.occurrences)statuses[w.dictionary_link.status]++;
   assert.equal(model.counts.originalContextualAssignments,0);
  }else if(r.record_type==='summary')summary=r;
 }
 assert.equal(words,summary.source_word_rows);assert.equal(verses,summary.source_verse_labels);assert.equal(related,summary.related_derived_assignments);assert.equal(entries.size,summary.dictionary_entries);
 for(const [status,n]of Object.entries(summary.dictionary_status_counts))assert.equal(statuses[status],n);
 console.log('PASS: full export viewer-schema compatibility',JSON.stringify({verses,words,dictionaryEntries:entries.size,relatedUnadoptedAssignments:related,largestSingleVerseBytes,statuses}));
}
if(process.argv[3])verifyFullStream(process.argv[3]).catch(e=>{console.error(e);process.exitCode=1});
