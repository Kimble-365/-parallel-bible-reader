'use strict';
/* Optional lossless export viewer. Local files stay local; all supplied text is inert. */
((root)=>{
 const FORMAT='davarqadosh-verse-concordance/1',MAX_BYTES=8*1024*1024;
 const fail=message=>{throw Error('Invalid concordance: '+message)};
 const text=value=>typeof value==='string'&&value.length>0;
 function validateOriginal(data){
  if(!text(data.verse_reference)||!Array.isArray(data.occurrences)||data.occurrences.length>20000||!Array.isArray(data.sources)||!Array.isArray(data.dictionary_inventory)||!['registry_sha256','overlay_sha256'].every(k=>/^[a-f0-9]{64}$/.test(data.inputs?.[k])))fail('original-source format or inputs');
  const sources=new Map(),entries=new Map(),words=new Set();
  for(const s of data.sources){if(!text(s.id)||sources.has(s.id))fail('duplicate original source');sources.set(s.id,s)}
  const source=id=>{if(!sources.has(id))fail('missing original-source provenance');return sources.get(id)};
  for(const e of data.dictionary_inventory){
   const dictionarySource=source(e.source_id);
   if(!/^[a-f0-9]{64}$/.test(dictionarySource.sha256)||e.source_id!=='stepbible-tbesg:'+dictionarySource.sha256||!text(e.entry_key)||entries.has(e.entry_key)||e.id!==e.source_id+':dStrong:'+e.entry_key||!e.source_id.startsWith('stepbible-tbesg:')||e.record_kind!=='publisher_dictionary_inventory'||e.contextual_adoption!==false||e.primary_sense_rank!==null||!Array.isArray(e.publisher_fields)||e.publisher_fields.length<8||e.publisher_fields[3]!==e.headword||!/^[a-f0-9]{64}$/.test(e.raw_line_sha256))fail('publisher dictionary inventory identity/scope');
   const key=/^(G[0-9]+[A-Za-z]?)(?:\s|$)/.exec(e.publisher_fields[1]);if(!key||key[1]!==e.entry_key)fail('publisher dStrong mismatch');entries.set(e.entry_key,e);
  }
  const counts={words:data.occurrences.length,sourceLinks:0,missing:0,composite:0,incomplete:0,unreviewedWords:data.occurrences.length,originalContextualAssignments:0,relatedAssignments:0},relatedStatusCounts={candidate:0,reviewed:0,rejected:0};
  for(const w of data.occurrences){
   const s=source(w.source_id),f=w.publisher_fields,l=w.dictionary_link;
   if(!/^[a-f0-9]{64}$/.test(s.sha256)||!text(w.id)||words.has(w.id)||w.source_id!=='stepbible-tagnt-original:'+s.sha256||w.id!==w.source_id+':'+w.source_word_id||w.source_word_id!==w.word_reference+'='+w.word_type||!w.word_reference.startsWith(data.verse_reference+'#')||w.verse_reference!==data.verse_reference||w.language!=='grc'||!Array.isArray(f)||f.length!==17||f[0]!==w.source_word_id||f[1]!==w.form_field||f[3]!==w.lexical_grammar_field||f[5]!==w.editions||f[7]!==w.spelling_variants||f[9]!==w.publisher_submeaning||!/^[a-f0-9]{64}$/.test(w.raw_line_sha256))fail('original word identity/fields');
   words.add(w.id);
   if(w.contextual_status!=='unreviewed'||!Array.isArray(w.contextual_assignments)||w.contextual_assignments.length||!Array.isArray(w.cross_view_research)||l?.contextual_review!=='unreviewed')fail('original-source senses cannot be adopted in this format');
   const form=/^(.*) \(([^()]*)\)$/.exec(w.form_field);if((form?form[1]:null)!==w.surface_text||w.surface_parse_status!==(form?'exact_parenthetical_transliteration_format':'unresolved_preserve_raw_field'))fail('source surface differs');
   const parsed=/^(G[0-9]+[A-Za-z]?)=([A-Z0-9-]+)$/.exec(w.lexical_grammar_field);
   if(l.status==='source_link'){
    const e=entries.get(l.entry_key);if(!parsed||l.dstrong!==parsed[1]||l.morphology!==parsed[2]||l.entry_key!==l.dstrong||!e||e.id!==l.dictionary_entry_id)fail('original dictionary link');counts.sourceLinks++;
   }else{
    if(l.entry_key!==null||l.dictionary_entry_id!==null)fail('unresolved original link has a target');
    if(l.status==='composite_unparsed'){if(parsed||l.dstrong!==null||l.morphology!==null)fail('composite source scope');counts.composite++}
    else if(['missing_exact_dStrong','incomplete_dictionary_entry'].includes(l.status)){if(!parsed||parsed[1]!==l.dstrong||parsed[2]!==l.morphology)fail('unresolved source tag');if(l.status==='missing_exact_dStrong')counts.missing++;else counts.incomplete++}
    else fail('unknown source dictionary status');
   }
   for(const v of w.cross_view_research){
    const d=v.derived_occurrence,e=v.crosswalk_evidence;
    if(v.adopted_for_original_occurrence!==false||v.relation!=='exact_source_field_crosswalk'||!d||d.id===w.id||d.form!==w.surface_text||d.language!==w.language||d.morphology!==l.morphology||!e||e.source_word_id!==w.source_word_id||e.word_reference!==w.word_reference||e.exact_form!==w.surface_text||e.original_grammar!==w.lexical_grammar_field||e.raw_line_sha256!==w.raw_line_sha256||e.independent_review!==false||!Array.isArray(v.related_contextual_assignments))fail('cross-view identity/adoption');
    const oldCode=/^G([0-9]+)([A-Za-z]?)$/.exec(d.lemma);if(!oldCode||'G'+oldCode[1].padStart(4,'0')+oldCode[2]!==l.dstrong||d.verse_key!==data.verse_reference||w.word_reference!==data.verse_reference+'#'+String(d.position).padStart(2,'0')||e.source_class!==w.word_type||e.derived_lemma_unchanged!==d.lemma||e.publisher_submeaning_is_not_adopted_contextual_sense!==true)fail('cross-view source position/tag');
    source(d.source_id);
    for(const a of v.related_contextual_assignments){
     source(a.source_id);if(a.token_id!==d.id||!text(a.id)||!text(a.definition)||!['candidate','reviewed','rejected'].includes(a.status)||(a.status==='reviewed'&&(!text(a.reviewer)||!text(a.review_reference))))fail('related research scope');counts.relatedAssignments++;relatedStatusCounts[a.status]++;
    }
   }
  }
  return {kind:'upstream',data,counts,sources,entries,relatedStatusCounts};
 }
 function validate(data){
  if(data?.format==='davarqadosh-upstream-verse-concordance/1')return validateOriginal(data);
  if(data?.format!==FORMAT||!text(data.verse?.verse_key)||!Array.isArray(data.occurrences)||!Array.isArray(data.sources)||!/^[a-f0-9]{64}$/.test(data.database_sha256))fail('format or source identity');
  if(data.occurrences.length>20000)fail('word limit');
  const sources=new Map(),words=new Set(),segments=new Set(),assignments=new Set();
  for(const s of data.sources){if(!text(s.id)||sources.has(s.id))fail('duplicate source');sources.set(s.id,s)}
  const counts={words:data.occurrences.length,segments:0,unresolvedWords:0,directSegmentAssignments:0,candidate:0,reviewed:0,rejected:0};
  const source=id=>{if(!sources.has(id))fail('missing provenance');};
  for(const w of data.occurrences){
   if(!text(w.id)||words.has(w.id)||w.verse_key!==data.verse.verse_key||!text(w.form)||!text(w.language)||!Array.isArray(w.segments)||!Array.isArray(w.contextual_assignments))fail('word identity');
   words.add(w.id);source(w.source_id);const local=new Map(),links=new Map(),segmentLinks=new Map(),wordStatuses=new Set();
   for(const s of w.segments){
    if(!text(s.id)||segments.has(s.id)||s.token_id!==w.id||!Array.isArray(s.dictionary_links)||!Array.isArray(s.contextual_assignment_ids))fail('segment identity');
    segments.add(s.id);local.set(s.id,s);counts.segments++;
    if(s.lexeme&&s.lexeme.language!==w.language)fail('lexeme language');
    for(const l of s.dictionary_links){
     const {mapping:m,entry:e,dictionary:d}=l;
     if(!m||!e||!d||m.lemma_id!==s.lemma_id||m.entry_id!==e.id||e.dictionary_id!==d.id||e.language!==w.language||d.language!==w.language||!['candidate','source_link','reviewed','rejected'].includes(m.status)||!Array.isArray(l.sense_inventory))fail('dictionary alignment');
     source(m.source_id);source(d.source_id);
     if(m.status!=='rejected'){links.set(e.id,l);if(!segmentLinks.has(s.id))segmentLinks.set(s.id,new Set());segmentLinks.get(s.id).add(e.id)}
     for(const sense of l.sense_inventory){if(sense.entry_id!==e.id||!text(sense.id)||![0,1].includes(sense.primary_in_dictionary))fail('sense inventory');source(sense.source_id)}
    }
   }
   for(const a of w.contextual_assignments){
    if(!text(a.id)||assignments.has(a.id)||a.token_id!==w.id||!['candidate','reviewed','rejected'].includes(a.status)||!a.sense||a.sense_id!==a.sense.id||a.sense.entry_id!==a.entry?.id||a.entry.dictionary_id!==a.dictionary?.id||a.entry.language!==w.language||a.dictionary.language!==w.language||!links.has(a.entry.id))fail('contextual assignment');
    const linked=links.get(a.entry.id);
    if(['id','entry_key','headword','dictionary_id','language'].some(k=>a.entry[k]!==linked.entry[k])||['id','edition','language','source_id'].some(k=>a.dictionary[k]!==linked.dictionary[k])||!text(a.sense.definition)||![0,1].includes(a.sense.primary_in_dictionary))fail('contextual entry differs from mapping');
    source(a.source_id);source(a.sense.source_id);source(a.dictionary.source_id);
    if(a.segment_id===null){if(a.scope!=='occurrence')fail('whole-word scope')}
    else{if(a.scope!=='segment'||!local.has(a.segment_id)||!local.get(a.segment_id).contextual_assignment_ids.includes(a.id)||!segmentLinks.get(a.segment_id)?.has(a.entry.id))fail('segment scope');counts.directSegmentAssignments++}
    if(a.status==='reviewed'&&(!text(a.reviewer)||!text(a.review_reference)))fail('missing stored review reference');
    assignments.add(a.id);wordStatuses.add(a.status);
   }
   for(const s of local.values())for(const id of s.contextual_assignment_ids){if(!w.contextual_assignments.some(a=>a.id===id&&a.segment_id===s.id))fail('invented segment assignment')}
   for(const status of wordStatuses)counts[status]++;
   if(!w.contextual_assignments.length)counts.unresolvedWords++;
  }
  return {data,counts,sources};
 }
 function mount(host){
  host.style.overflowWrap='anywhere';host.style.minWidth='0';
  const doc=host.ownerDocument,el=(tag,value)=>{const n=doc.createElement(tag);if(value!==undefined)n.textContent=String(value);if(tag==='pre'){n.style.whiteSpace='pre-wrap';n.style.overflowWrap='anywhere'}return n};
  const heading=el('h2','Verse concordance'),input=el('input'),label=el('label','Open a single-verse concordance JSON export '),status=el('p'),output=el('div');
  input.type='file';input.accept='.json,application/json';label.append(input);status.setAttribute('role','status');
  const notice=el('p','Local export files stay in this browser. Stored candidate/review labels are reported as supplied; opening a file does not establish authorship or independent approval.');
  host.replaceChildren(heading,notice,label,status,output);
  function link(parent,id,sources){const s=sources.get(id);if(!s)return;parent.append(el('p',(s.attribution||id)+' · '+(s.license||'Rights not supplied')));const a=el('a','Source / edition');try{const u=new URL(s.url);if(u.protocol==='https:'){a.href=u.href;a.rel='noopener';parent.append(a)}}catch{}parent.append(el('p','Revision: '+(s.revision||'Not supplied')+' · SHA-256: '+(s.sha256||'Not supplied')))}
  function renderOriginal(model){
   const {data,counts,sources,entries}=model,fragment=doc.createDocumentFragment();
   fragment.append(el('h3',data.verse_reference+' — original source'),el('p',`${counts.words} original publisher word rows · ${counts.sourceLinks} exact dictionary links · ${counts.missing} missing exact keys · ${counts.composite} composite/unparsed tags · ${counts.incomplete} incomplete entries.`),el('p',`${counts.unreviewedWords} original word senses unreviewed · 0 adopted contextual assignments · ${counts.relatedAssignments} related-view research attachments, not adopted.`));
   const provenance=el('details');provenance.append(el('summary','Input identities and sources'),el('pre',JSON.stringify(data.inputs,null,2)));fragment.append(provenance);
   for(const w of data.occurrences){
    const item=el('details'),title=el('summary',w.surface_text||w.form_field);title.lang='grc';title.dir='ltr';item.append(title,el('p',w.id),el('p','Publisher word reference: '+w.source_word_id),el('p','Original lexical / morphology field: '+w.lexical_grammar_field),el('p','Publisher word class: '+w.word_type+' · Editions: '+w.editions));
    link(item,w.source_id,sources);
    if(w.spelling_variants)item.append(el('p','Publisher spelling variants: '+w.spelling_variants));
    const raw=el('details');raw.append(el('summary','Exact publisher fields and provenance'),el('pre',JSON.stringify({fields:w.publisher_fields,line:w.line,byte_start:w.byte_start,byte_end:w.byte_end,raw_line_sha256:w.raw_line_sha256},null,2)));item.append(raw);
    const l=w.dictionary_link,e=entries.get(l.entry_key);
    if(e){const dictionary=el('details');dictionary.append(el('summary','Dictionary inventory — '+e.entry_key+' · '+e.headword),el('p','General dictionary record; not an adopted occurrence sense or primary ranking.'),el('pre',e.publisher_fields[7]),el('p',e.id));link(dictionary,e.source_id,sources);item.append(dictionary)}
    else item.append(el('p',l.status==='composite_unparsed'?'Composite/unparsed publisher tag — requires review. No surface segments inferred.':l.status==='missing_exact_dStrong'?'Missing exact dictionary key — unresolved.':'Incomplete dictionary entry — unresolved.'));
    item.append(el('h4','Original-occurrence contextual meaning'),el('p','Unreviewed. No contextual sense has been adopted for this original-source word.'));
    if(w.cross_view_research.length){
     const related=el('details');related.append(el('summary','Related derived-view research — not adopted'));
     for(const v of w.cross_view_research){related.append(el('p','Separate occurrence: '+v.derived_occurrence.id),el('p','Exact source-identity crosswalk; it does not transfer contextual approval.'));
      for(const a of v.related_contextual_assignments){const p=el('section');p.append(el('h4','Related-view '+a.status+' — not adopted for original occurrence'),el('p',a.definition),el('p',a.rationale||'Rationale not supplied'));if(a.status==='reviewed')p.append(el('p','Supplied reviewer: '+a.reviewer+' · '+a.review_reference));link(p,a.source_id,sources);related.append(p)}
     }item.append(related);
    }
    fragment.append(item);
   }
   output.replaceChildren(fragment);status.textContent='Original-source verse opened. Publisher links checked; senses remain unreviewed. Related-view drafts are not adopted.';
  }
  function render(model){
   if(model.kind==='upstream')return renderOriginal(model);
   const {data,counts,sources}=model,fragment=doc.createDocumentFragment();
   fragment.append(el('h3',data.verse.verse_key),el('p',`${counts.words} source words · ${counts.segments} source segments · ${counts.candidate} words with candidates · ${counts.reviewed} with stored reviewed labels · ${counts.rejected} with rejected proposals · ${counts.unresolvedWords} without contextual assignments · ${counts.directSegmentAssignments} direct segment assignments. Status counts can overlap.`));
   fragment.append(el('p','Database SHA-256: '+data.database_sha256));
   const original=el('details');original.append(el('summary','Exact stored source verse'),el('pre',data.verse.display_text));fragment.append(original);
   for(const w of data.occurrences){
    const item=el('details'),title=el('summary',w.display_form||w.form);title.dir=['hbo','heb','arc'].includes(w.language)?'rtl':'ltr';title.lang=w.language;item.append(title,el('p',w.id),el('p',`Source form: ${w.form} · Language: ${w.language} · Morphology: ${w.morphology??'Unresolved'} · Lemma: ${w.lemma??'Unresolved'}`),el('p','Upstream word ID: '+(w.source_word_id??'Unavailable; this occurrence uses its recorded stable identity')));
    link(item,w.source_id,sources);
    for(const s of w.segments){
     const section=el('section');section.append(el('h4','Source segment: '+s.form),el('p',s.id),el('p','Morphology: '+(s.morphology??'Unresolved')+' · Lexeme ID: '+(s.lemma_id??'Unresolved')));
     if(!s.dictionary_links.length)section.append(el('p','Dictionary link unresolved.'));
     for(const l of s.dictionary_links){
      const d=el('details');d.append(el('summary',l.entry.entry_key+' · '+l.entry.headword+' · '+l.mapping.status),el('p',l.dictionary.edition),el('p','Entry identity: '+l.entry.id));link(d,l.dictionary.source_id,sources);
      for(const sense of l.sense_inventory){const inv=el('details');inv.append(el('summary','Inventory record: '+sense.sense_key+(sense.primary_in_dictionary?' · primary flag supplied by source':' · no primary rank asserted')),el('pre',sense.definition),el('p','Inventory membership is not adoption for this occurrence.'));link(inv,sense.source_id,sources);d.append(inv)}section.append(d);
     }
     section.append(el('p',s.contextual_assignment_ids.length?'Direct segment assignment IDs: '+s.contextual_assignment_ids.join(', '):'No direct segment sense assignment. Whole-word proposals are not inherited.'));item.append(section);
    }
    item.append(el('h4','Contextual meanings'));
    if(!w.contextual_assignments.length)item.append(el('p','Unresolved: no contextual assignment.'));
    for(const a of w.contextual_assignments){const p=el('section');p.append(el('h4',a.status==='candidate'?'Candidate — pending independent review':a.status==='reviewed'?'Stored reviewed label — supplied review reference':'Rejected proposal'),el('p',a.sense.definition),el('p',a.rationale||'Rationale not supplied'),el('p','Scope: '+a.scope+(a.segment_id?' · '+a.segment_id:'')),el('p','Entry: '+a.entry.entry_key+' · '+a.entry.id));if(a.status==='reviewed')p.append(el('p','Reviewer: '+a.reviewer+' · Reference: '+a.review_reference));link(p,a.source_id,sources);item.append(p)}
    fragment.append(item);
   }
   output.replaceChildren(fragment);status.textContent='Concordance opened. Exact identities and link alignment checked; research remains in its stored review state.';
  }
  async function open(file){try{if(!file||file.size>MAX_BYTES)throw Error('Choose a single-verse JSON export of at most 8 MiB; full streams cannot be opened here.');const model=validate(JSON.parse(await file.text()));render(model);return model}catch(e){status.textContent=e.message+' Previously opened concordance retained.';throw e}}
  input.onchange=()=>open(input.files[0]).catch(()=>{});
  return {open,render:model=>render(validate(model))};
 }
 const api={validate,mount,MAX_BYTES};
 if(typeof module!=='undefined'&&module.exports)module.exports=api;
 else root.DavarQadoshConcordance=api;
})(typeof window==='undefined'?globalThis:window);
