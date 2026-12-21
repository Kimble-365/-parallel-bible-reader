'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs');
const viewer=require('../../davarqadosh/concordance-viewer.js');
const real=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));
const before=JSON.stringify(real),model=viewer.validate(real);
assert.deepEqual(model.componentCounts,{parents:1,units:2,linked:2,unparsed:0,missing:0,incomplete:0});
assert.equal(model.counts.composite,1);assert.equal(model.counts.originalContextualAssignments,0);
assert.equal(JSON.stringify(real),before);
const word=d=>d.occurrences.find(w=>w.publisher_annotation_components),unit=d=>word(d).publisher_annotation_components.units[0];
const changes=[
 d=>d.base_format='other',d=>d.inputs.component_sha256='wrong',
 d=>d.publisher_component_policy.greek_surface_spans_assigned=true,
 d=>d.publisher_component_policy.field_order_is_surface_order=true,
 d=>d.publisher_component_policy.contextual_adoption=true,
 d=>word(d).publisher_annotation_components.raw_lexical_grammar='wrong',
 d=>unit(d).parent_id='wrong',d=>unit(d).id+='wrong',d=>unit(d).position=2,
 d=>unit(d).annotation_start=1,d=>unit(d).surface_start=0,d=>unit(d).surface_end=1,
 d=>unit(d).contextual_review='reviewed',d=>unit(d).entry_key='G0000',
 d=>unit(d).dstrong+='H',d=>unit(d).morphology='wrong',d=>unit(d).raw_fragment='wrong',
 d=>word(d).publisher_annotation_components.units.reverse(),
 d=>word(d).publisher_annotation_components.units.pop(),
 d=>d.publisher_component_dictionary_inventory[0].contextual_adoption=true,
 d=>d.publisher_component_dictionary_inventory[0].primary_sense_rank=1,
 d=>d.publisher_component_dictionary_inventory[0].source_id='other',
 d=>d.publisher_component_dictionary_inventory[0].publisher_fields[1]='G0000 =',
 d=>d.publisher_component_dictionary_inventory[0].byte_end=-1,
 d=>d.publisher_component_dictionary_inventory.push(d.publisher_component_dictionary_inventory[0]),
 d=>d.occurrences.find(w=>w.publisher_annotation_components===null).publisher_annotation_components={units:[]}
];
for(const change of changes){const bad=structuredClone(real);change(bad);assert.throws(()=>viewer.validate(bad),/Invalid concordance/)}
for(const status of ['missing_exact_dStrong','incomplete_dictionary_entry']){
 const d=structuredClone(real),u=unit(d);d.publisher_component_dictionary_inventory=d.publisher_component_dictionary_inventory.filter(e=>e.entry_key!==u.entry_key);u.entry_key=null;u.status=status;
 const m=viewer.validate(d);assert.equal(m.componentCounts.linked,1);assert.equal(m.componentCounts[status==='missing_exact_dStrong'?'missing':'incomplete'],1);
}
const unparsed=structuredClone(real),w=word(unparsed);w.lexical_grammar_field=w.publisher_fields[3]='unsupported / raw annotation';w.publisher_annotation_components={raw_lexical_grammar:w.lexical_grammar_field,parse_status:'unparsed',units:[]};unparsed.publisher_component_dictionary_inventory=[];assert.equal(viewer.validate(unparsed).componentCounts.unparsed,1);
const inflated=structuredClone(real);inflated.coverage.publisher_annotation_units=99999;assert.equal(viewer.validate(inflated).componentCounts.units,2);
for(const file of process.argv.slice(3))viewer.validate(JSON.parse(fs.readFileSync(file,'utf8')));
console.log(JSON.stringify({passed:true,negativeCases:changes.length,explicitUnresolvedCases:3,countsRecomputed:true,sourceMarkupRemainsInertByRenderingPolicy:true,actual:model.componentCounts}));
