'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs');
const viewer=require('../../davarqadosh/concordance-viewer.js');
const real=JSON.parse(fs.readFileSync(process.argv[2],'utf8')),before=JSON.stringify(real),model=viewer.validate(real);
assert.deepEqual(model.candidateCounts,{words:8,links:8,senses:7,independentApprovals:0,contextVerses:5});
assert.equal(model.counts.relatedAssignments,8);assert.equal(model.counts.originalContextualAssignments,0);assert.equal(JSON.stringify(real),before);
const links=d=>d.candidate_layer.occurrence_links,senses=d=>d.candidate_layer.senses,entries=d=>d.candidate_layer.dictionary_entries;
assert.equal(links(real)[4].sense_id,links(real)[6].sense_id);assert.notEqual(links(real)[4].word_id,links(real)[6].word_id);
const changes=[
 d=>d.policy.candidate_links_are_not_independent_approvals=false,
 d=>d.policy.source_verse_review_state_unchanged=false,
 d=>d.candidate_layer.inputs.registry_sha256='0'.repeat(64),
 d=>d.candidate_layer.inputs.dossier_sha256='0'.repeat(64),
 d=>d.candidate_layer.editorial_source.status='reviewed',
 d=>d.candidate_layer.editorial_source.independent_approvals=1,
 d=>links(d)[0].word_id=links(d)[1].word_id,
 d=>links(d)[0].sense_id=links(d)[1].sense_id,
 d=>links(d)[0].entry_key='G2424H',d=>links(d)[0].id+='wrong',
 d=>links(d)[0].status='reviewed',d=>links(d)[0].reviewer='invented',
 d=>links(d)[0].scope='segment',d=>links(d)[0].surface_spans=[0,1],
 d=>links(d)[0].decision.approval_transferred=true,
 d=>links(d)[0].decision.original_word.source_word_id='wrong',
 d=>links(d)[0].decision.definition='different from sense',
 d=>links(d)[0].decision.publisher_quote='fabricated quote',
 d=>links(d)[0].decision.context_refs=['missing'],
 d=>links(d)[0].decision.related_derived_occurrence_id=links(d)[1].decision.related_derived_occurrence_id,
 d=>senses(d)[0].primary_rank=1,d=>senses(d)[0].status='reviewed',
 d=>entries(d)[0].publisher_fields[1]='G0000 =',
 d=>entries(d)[0].contextual_adoption=true,
 d=>entries(d)[0].evidence.raw_line_sha256='0'.repeat(64),
 d=>d.candidate_layer.original_contexts['Mat.1.1'].reverse(),
 d=>d.candidate_layer.original_contexts['Mat.1.6'][0].word_type='flattened',
 d=>d.candidate_layer.original_contexts['Mat.1.6'][0].raw_fields_json='not JSON',
 d=>links(d).pop(),d=>senses(d).pop(),d=>entries(d).push(entries(d)[0]),
 d=>d.source_verse.occurrences[0].contextual_assignments.push({status:'reviewed'})
];
for(const change of changes){const bad=structuredClone(real);change(bad);assert.throws(()=>viewer.validate(bad),/Invalid concordance/)}
const inflated=structuredClone(real);inflated.coverage.original_occurrences_with_contextual_candidates=999;assert.equal(viewer.validate(inflated).candidateCounts.links,8);
const reordered=structuredClone(real);reordered.candidate_layer.occurrence_links.reverse();assert.equal(viewer.validate(reordered).candidateCounts.links,8);
console.log(JSON.stringify({passed:true,negativeCases:changes.length,candidateCounts:model.candidateCounts,sharedSenseDistinctOccurrences:true,derivedAttachmentsRemainSeparate:8,coverageRecomputed:true,linkArrayOrderDoesNotReplaceWordIdentity:true}));
