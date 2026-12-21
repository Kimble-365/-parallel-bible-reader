'use strict';
const assert=require('node:assert/strict');
const {validate}=require('../../davarqadosh/concordance-viewer.js');
const fs=require('node:fs');
function fixture(){
 const source={id:'source',url:'https://example.test/source'},dictionary={id:'dict',source_id:'source',language:'grc',edition:'Synthetic'},entry={id:'entry',dictionary_id:'dict',language:'grc',entry_key:'G0001',headword:'test'};
 const sense={id:'sense',entry_id:'entry',source_id:'source',sense_key:'unranked',definition:'<img src=x onerror=alert(1)>',primary_in_dictionary:0};
 const word=n=>({id:'word'+n,verse_key:'Mat.1.1',form:'test',display_form:'test',language:'grc',source_id:'source',morphology:'N-GSM',lemma:'G1',source_word_id:null,
 segments:[{id:'segment'+n,token_id:'word'+n,form:'test',lemma_id:'lemma',morphology:'N-GSM',lexeme:{language:'grc'},contextual_assignment_ids:[],dictionary_links:[{mapping:{lemma_id:'lemma',entry_id:'entry',source_id:'source',status:'source_link'},entry,dictionary,sense_inventory:[sense]}]}],contextual_assignments:[]});
 const x={format:'davarqadosh-verse-concordance/1',database_sha256:'a'.repeat(64),verse:{verse_key:'Mat.1.1',display_text:'test test'},sources:[source],occurrences:[word(1),word(2)],coverage:{source_occurrences:999}};
 x.occurrences[0].contextual_assignments=[{id:'candidate',token_id:'word1',segment_id:null,scope:'occurrence',source_id:'source',sense_id:'sense',sense,entry,dictionary,status:'candidate',rationale:'Synthetic editorial proposal'}];return x;
}
const x=fixture(),before=JSON.stringify(x),c=validate(x).counts;
assert.equal(c.words,2);assert.equal(c.candidate,1);assert.equal(c.unresolvedWords,1);assert.equal(c.reviewed,0);assert.equal(c.directSegmentAssignments,0);assert.equal(JSON.stringify(x),before);
const changes=[d=>d.occurrences[1].id='word1',d=>d.occurrences[0].segments[0].token_id='word2',d=>d.occurrences[0].segments[0].dictionary_links[0].entry.language='hbo',d=>d.occurrences[0].source_id='absent',d=>d.occurrences[0].contextual_assignments[0].sense_id='other',d=>d.occurrences[0].contextual_assignments[0].segment_id='segment2',d=>d.occurrences[0].segments[0].contextual_assignment_ids.push('invented'),d=>d.occurrences[0].contextual_assignments[0].status='reviewed'];
for(const change of changes){const d=structuredClone(x);change(d);assert.throws(()=>validate(d),/Invalid concordance/)}
const direct=structuredClone(x),a=direct.occurrences[0].contextual_assignments[0];a.segment_id='segment1';a.scope='segment';direct.occurrences[0].segments[0].contextual_assignment_ids=['candidate'];assert.equal(validate(direct).counts.directSegmentAssignments,1);
const reviewed=structuredClone(x);Object.assign(reviewed.occurrences[0].contextual_assignments[0],{status:'reviewed',reviewer:'Supplied reviewer',review_reference:'Supplied reference'});assert.equal(validate(reviewed).counts.reviewed,1);
const rejected=structuredClone(x);rejected.occurrences[0].contextual_assignments[0].status='rejected';assert.equal(validate(rejected).counts.rejected,1);
if(process.argv[2]){const real=validate(JSON.parse(fs.readFileSync(process.argv[2],'utf8')));assert.equal(real.counts.words,8);assert.equal(real.counts.candidate,8);assert.equal(real.counts.reviewed,0);assert.equal(real.counts.directSegmentAssignments,0)}
console.log('PASS: recomputed coverage, immutable input, eight invalid-link cases, direct-segment scope, stored review references, rejected proposals'+(process.argv[2]?', real eight-word export':''));
