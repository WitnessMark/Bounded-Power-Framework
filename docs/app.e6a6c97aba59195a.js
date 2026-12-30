'use strict';
const D=window.WM_DATA, main=document.querySelector('#content');
const REPOSITORY=D?.repository||document.querySelector('.source-nav')?.href||'#';
const esc=value=>String(value??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const pretty=s=>String(s??'Unknown').replaceAll('_',' ').replace(/^./,c=>c.toUpperCase());
const cleanName=s=>String(s).replace(/\[CITY\]/g,'City').replace(/\[COUNTY\]/g,'County').replace(/\[STATE\]/g,'State').replace(/\[COUNTRY\]/g,'Country').replace(/^\[([^\]]+)\]$/,(_,v)=>v.toLowerCase().replace(/\b\w/g,c=>c.toUpperCase()));
const label=(x)=>({GOV:'Government',PRV:'Private institution',NPO:'Nonprofit or association',TRB:'Tribal government',INT:'International body',OTH:'Other',UNK:'Unknown'}[x]||x);
const getCard=id=>D.cards.find(c=>c.card_id===id);
const getEvals=(id,p)=>D.evaluations.filter(e=>e.card_id===id&&e.power_id===p).sort((a,b)=>a.evaluation_id.localeCompare(b.evaluation_id)||b.evaluation_version-a.evaluation_version);
const getNotices=(id,p)=>D.notices.filter(n=>n.card_id===id&&(!p||n.power_id===p));
const getResponses=(id,p)=>D.responses.filter(n=>n.card_id===id&&(!p||n.power_ids?.includes(p)));
const getTriggers=(id,p)=>D.triggers.filter(n=>n.card_id===id&&(!p||n.power_id===p));
const sourceLink=(url,txt='View exact source')=>'<a class="source-link" href="'+esc(url)+'" target="_blank" rel="noopener noreferrer">'+esc(txt)+'</a>';
const edition=e=>[e?.core_requirements?.version||'unknown',e?.core_requirements?.date].filter(Boolean).join(' · ');
const hash=(path)=>'#'+path;
const route=(path)=>{if(location.hash===hash(path))render();else location.hash=path;};
const crumb=(parts)=>'<nav class="crumb" aria-label="Breadcrumb"><a href="#home">Home</a>'+parts.map(p=>' <span aria-hidden="true">/</span> '+(p[1]?'<a href="'+esc(p[1])+'">'+esc(p[0])+'</a>':'<span aria-current="page">'+esc(p[0])+'</span>')).join('')+'</nav>';
const badge=(txt,kind='')=>'<span class="tag '+esc(kind)+'">'+esc(txt)+'</span>';
const btn=(text,url,cls='')=>'<a class="btn '+esc(cls)+'" href="'+esc(url)+'">'+esc(text)+'</a>';
const info=(txt,kind='')=>'<div class="notice '+esc(kind)+'">'+esc(txt)+'</div>';
const empty=(txt)=>'<div class="empty">'+esc(txt)+'</div>';
function facts(rows){return '<dl class="facts">'+rows.map(([a,b])=>'<div><dt>'+esc(a)+'</dt><dd>'+esc(b||'UNKNOWN')+'</dd></div>').join('')+'</dl>'}
const READING_GROUPS={
  start:['start'],
  orientation:['orientation'],
  witness:['witness-guide','next-steps','rights'],
  evaluate:['inquiry','reply','classification'],
  catalog:['aggregate','insurance'],
  about:['scope','core','reasoning','faq','history','operations','glossary']
};
const READING_TITLES={
  start:'Start Here',orientation:'Orientation','witness-guide':'Witness Statement Guide','next-steps':'What You Can Do',
  rights:'Your Rights and the Core Requirements',inquiry:'Inquiry Guide',reply:'Right of Reply',
  classification:'Classification key and map',scope:'What This Is and Is Not',core:'Core Requirements',
  reasoning:'BPF Reasoning',faq:'FAQ',history:'Historical Context',operations:'Operations Manual',glossary:'Glossary',aggregate:'Aggregate example report',insurance:'Insurance: the cost of waiting'
};
const readingGroup=key=>Object.keys(READING_GROUPS).find(g=>READING_GROUPS[g].includes(key))||'about';
const readingLink=key=>'#read/'+key+(key==='core'?'':'?view=full');
function readingLinks(keys,heading='Recommended reading'){
 return '<section class="reading-strip" aria-label="'+esc(heading)+'"><h2>'+esc(heading)+'</h2><ul>'+keys.map(k=>'<li><a href="'+readingLink(k)+'">'+esc(READING_TITLES[k])+'</a></li>').join('')+'</ul></section>';
}
function setPage(markup,title='WitnessMark'){
 main.innerHTML=markup;document.title=title+' · WitnessMark';
 const current=location.hash.slice(1).split('?')[0].split('/');
 const active=current[0]==='read'?readingGroup(current[1]):current[0];
 document.querySelectorAll('[data-nav]').forEach(a=>{
  const selected=a.dataset.nav===active||(a.dataset.nav==='catalog'&&['institution','power'].includes(active));
  a.classList.toggle('active',selected);
  if(selected)a.setAttribute('aria-current','page');else a.removeAttribute('aria-current');
 });
}
function searchForm(id,query=''){return '<form class="searchbar" id="'+id+'"><span class="search-icon" aria-hidden="true"></span><input name="q" type="search" value="'+esc(query)+'" placeholder="Search institutions or powers" aria-label="Search institutions or powers"><button class="btn" type="submit">Search</button></form>'}
function registerSearch(id){document.querySelector('#'+id).addEventListener('submit',event=>{event.preventDefault();route('catalog?q='+encodeURIComponent(new FormData(event.currentTarget).get('q').trim()))})}
function cardView(c){return '<a class="record" href="#institution/'+esc(c.card_id)+'">'+badge(label(c.institution.sector))+'<h3>'+esc(cleanName(c.institution.name))+'</h3><span class="meta">'+esc(c.call_number)+(c.legacy?' · illustrative':'')+'</span><span>'+c.powers.length+' '+(c.powers.length===1?'power':'powers')+' recorded'+(getNotices(c.card_id).length?' · '+getNotices(c.card_id).length+' witness '+(getNotices(c.card_id).length===1?'statement':'statements'):'')+'</span><span class="record-link">View registration card</span></a>'}
function home(){
 const samples=['EX-0034','EX-0005','EX-0004'].map(getCard).filter(Boolean);
 setPage('<section class="hero"><div><h1>Keeping power small enough to stop.</h1><p class="lede">Understand what an institution can do, what limits its power, and how people can bring harm to light.</p>'+searchForm('home-search')+'<p class="search-hint">Try “insurance”, “water”, or “police”. All results are fictional.</p><a class="intro-link" href="#read/start?view=full">New to WitnessMark? Start here</a></div><div class="hero-art"><img src="avatar.png" alt="Original WitnessMark compass medallion"></div></section><section class="section" aria-labelledby="ways"><div class="sectionhead"><div><h2 id="ways">What brings you here?</h2></div></div><div class="paths"><a class="path primary" href="#witness"><span class="path-icon" aria-hidden="true">✎</span><h3>Something happened to me</h3><p>Tell what happened in your own words. Start with a guided interview or write a statement yourself.</p><span class="path-action">Make a witness statement</span></a><a class="path" href="#catalog"><span class="path-icon" aria-hidden="true">▤</span><h3>Examine an institution</h3><p>See its individual powers, the evidence about them, and what can stop them.</p><span class="path-action">Explore the catalog</span></a><a class="path" href="#about"><span class="path-icon" aria-hidden="true">◇</span><h3>Understand the framework</h3><p>Read the reasoning and the requirements that make power accountable.</p><span class="path-action">Read the framework</span></a></div></section><section class="section"><div class="sectionhead"><div><h2>Explore the records</h2><p>'+D.cards.length+' fictional institutions · '+D.cards.reduce((n,c)=>n+c.powers.length,0)+' recorded powers</p></div>'+'<div class="actions">'+btn('View outline','#catalog?view=outline','secondary small')+btn('View entire catalog','#catalog?view=cards','secondary small')+'</div>'+'</div><div class="catalog-grid">'+samples.map(cardView).join('')+'</div></section>');
 registerSearch('home-search');
}
const sectorNames=window.WM_READING?.classification?.codes?.sector ?? {GOV:'Government',PRV:'Private institution',NPO:'Nonprofit',TRB:'Tribal government',INT:'International public body',UNK:'Unknown'};
const functionNames=window.WM_READING?.classification?.codes?.function ?? {};
const groupBy=(items,fn)=>items.reduce((out,item)=>{const key=fn(item);(out[key]??=[]).push(item);return out},{});
const orderedGroups=(items,fn)=>Object.entries(groupBy(items,fn)).sort(([a],[b])=>a.localeCompare(b));
const powersCount=cards=>cards.reduce((n,c)=>n+c.powers.length,0);
const openAttr=open=>open?' open':'';
let catalogMode='cards';
function catalogOutline(cards,opened=false){
 return orderedGroups(cards,c=>c.institution.sector).map(([s,sectorCards])=>'<section class="outline-sector"><div class="outline-sector-actions"><button class="textlink" data-sector-expand="'+esc(s)+'">Expand '+esc(s)+' powers</button><button class="textlink" data-sector-collapse="'+esc(s)+'">Collapse</button></div><details class="outline-node sector-node" data-sector-node="'+esc(s)+'"'+openAttr(opened)+'><summary><span>'+esc(s)+' — '+esc(sectorNames[s]||s)+'</span><small>'+sectorCards.length+' institutions · '+powersCount(sectorCards)+' powers</small></summary>'+orderedGroups(sectorCards,c=>c.institution.function).map(([f,functionCards])=>'<details class="outline-node function-node"'+openAttr(opened)+'><summary><span>'+esc(f)+' — '+esc(functionNames[f]||f)+'</span><small>'+powersCount(functionCards)+' powers</small></summary>'+functionCards.map(c=>'<details class="outline-node institution-node"'+openAttr(opened)+'><summary><span>'+esc(cleanName(c.institution.name))+'</span><small>'+esc(c.call_number)+' · '+c.powers.length+' powers</small></summary><a class="outline-cardlink" href="#institution/'+esc(c.card_id)+'">View registration card</a><ul class="power-outline-list">'+c.powers.map(p=>'<li><a href="#power/'+esc(c.card_id)+'/'+esc(p.power_id)+'"><span class="powerid">'+esc(p.power_id)+'</span><span>'+esc(p.short_name)+'</span></a></li>').join('')+'</ul></details>').join('')+'</details>').join('')+'</details></section>').join('');
}
function toggleDetails(container,open){if(!container)return;if(container.tagName==='DETAILS')container.open=open;container.querySelectorAll('details').forEach(d=>d.open=open)}
function catalog(query='',mode){
 if(mode==='outline'||mode==='cards')catalogMode=mode;
 const sectors=[...new Set(D.cards.map(c=>c.institution.sector))].sort();
 setPage('<section class="pageintro">'+crumb([['Catalog']])+'<h1>Explore institutions</h1><p>Find an institution and open its registration card or an individual power. The cards and outline show the same fictional records.</p><div class="actions">'+btn('Register or evaluate an institution','#evaluate','secondary small')+btn('Classification key and map','#read/classification?view=full','secondary small')+btn('Aggregate example report','#read/aggregate?view=full','secondary small')+'</div></section>'+readingLinks(['inquiry','classification','reply'],'Read about examining an institution')+'<section class="catalog-section"><div class="controls">'+searchForm('cat-search',query)+'<label class="filterlabel" for="sector">Sector <select id="sector"><option value="">All sectors</option>'+sectors.map(s=>'<option value="'+esc(s)+'">'+esc(s+' — '+(sectorNames[s]||s))+'</option>').join('')+'</select></label></div><div class="catalog-viewbar"><div class="view-switch" role="group" aria-label="Catalog view"><button type="button" data-mode="cards">Cards</button><button type="button" data-mode="outline">Outline</button></div><div class="outline-controls" id="outline-controls"><button class="textlink" id="expand-catalog">Expand all</button><button class="textlink" id="collapse-catalog">Collapse all</button></div></div><p id="catalog-count" class="countline" role="status"></p><div id="catalog-results"></div></section><section class="section"><div class="panel"><h2>Across the fictional records</h2><p>'+D.notices.length+' witness statements · '+D.responses.length+' authority responses · '+D.triggers.length+' diagnostic stop triggers. Counts are not verified incidents or rates.</p><div class="actions">'+btn('Read the aggregate report','#read/aggregate?view=full','secondary small')+btn('Insurance claim scenario','#read/insurance?view=full','secondary small')+'</div><details><summary>Statements with no known institution or power</summary>'+D.notices.filter(n=>!n.card_id||n.power_id==='UNKNOWN').map(noticeView).join('')+'</details></div></section>','Explore institutions');
 const input=document.querySelector('#cat-search input'), selector=document.querySelector('#sector'), resultsNode=document.querySelector('#catalog-results');
 function update(){const words=input.value.toLowerCase().trim().split(/\s+/).filter(Boolean), sector=selector.value;
 const results=D.cards.filter(c=>(!sector||c.institution.sector===sector)&&words.every(w=>[c.institution.name,cleanName(c.institution.name),c.record_id,c.call_number,c.institution.sector,sectorNames[c.institution.sector],c.institution.function,functionNames[c.institution.function],c.institution.legal_entity,c.institution.locality,c.institution.region,c.powers.map(p=>p.short_name+' '+p.category.replaceAll('_',' ')).join(' ')].join(' ').toLowerCase().includes(w))).sort((a,b)=>cleanName(a.institution.name).localeCompare(cleanName(b.institution.name)));
 document.querySelector('#catalog-count').textContent=results.length+' of '+D.cards.length+' fictional institutions · '+powersCount(results)+' powers';
 document.querySelectorAll('[data-mode]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.mode===catalogMode)));
 document.querySelector('#outline-controls').hidden=catalogMode!=='outline';
 resultsNode.className=catalogMode==='outline'?'catalog-outline':'catalog-grid';
 resultsNode.innerHTML=results.length?(catalogMode==='outline'?catalogOutline(results,Boolean(words.length||sector)):results.map(cardView).join('')):empty('No matching fictional records. Try another term or sector.');
 resultsNode.querySelectorAll('[data-sector-expand]').forEach(b=>b.addEventListener('click',()=>toggleDetails(resultsNode.querySelector('[data-sector-node="'+b.dataset.sectorExpand+'"]'),true)));
 resultsNode.querySelectorAll('[data-sector-collapse]').forEach(b=>b.addEventListener('click',()=>toggleDetails(resultsNode.querySelector('[data-sector-node="'+b.dataset.sectorCollapse+'"]'),false)));
 }
 document.querySelectorAll('[data-mode]').forEach(b=>b.addEventListener('click',()=>{catalogMode=b.dataset.mode;update()}));
 document.querySelector('#expand-catalog').addEventListener('click',()=>toggleDetails(resultsNode,true));document.querySelector('#collapse-catalog').addEventListener('click',()=>toggleDetails(resultsNode,false));
 input.addEventListener('input',update);selector.addEventListener('change',update);document.querySelector('#cat-search').addEventListener('submit',e=>{e.preventDefault();update()});update();
}
function readingNode(n,open=false){return '<details class="reader-node level-'+n.level+'"'+(n.slug?' id="section-'+esc(n.slug)+'"':'')+openAttr(open)+'><summary>'+esc(n.title)+'</summary><div class="reader-content">'+n.html+n.children.map(c=>readingNode(c,open)).join('')+'</div></details>'}
function readDocument(key,continuous=false){
 const d=window.WM_READING?.[key];if(!d){return loadProblem('The requested reading could not load.');}
 const group=readingGroup(key), navTitle={witness:'Make a statement',evaluate:'Register or evaluate',about:'The framework',catalog:'Explore records',start:'Start Here',orientation:'Orientation'}[group];
 const topTab=group==='start'||group==='orientation';
 const trail=topTab?[[d.title]]:[[navTitle,'#'+group],[d.title]];
 const note=key==='core'?'Normative rules and explanatory text; proposed, not adopted.':key==='reasoning'?'The original reasoning document; explanatory, not binding.':'';
 const siblings=READING_GROUPS[group].filter(k=>k!==key);
 const related=topTab?readingLinks(group==='start'?['orientation','witness-guide','inquiry','scope','reasoning','core']:['start','core','reasoning','scope'],'Where to go next'):readingLinks(siblings,'More in this section');
 const back=topTab?'':btn('Return to '+navTitle,'#'+group,'secondary small');
 const outlineSource=d.outlineSource?'<a class="source-link" href="'+esc(d.outlineSource)+'" target="_blank" rel="noopener noreferrer">Original outline on GitHub</a>':'';
 setPage('<section class="pageintro reader-intro">'+crumb(trail)+'<h1>'+esc(d.title)+'</h1><p>'+esc(d.version)+(note?' · '+esc(note):'')+'</p><div class="actions">'+back+'<a class="source-link" href="'+esc(d.source)+'" target="_blank" rel="noopener noreferrer">View exact source on GitHub</a>'+outlineSource+'</div></section><section class="reader panel"><div class="reader-controls"><div class="view-switch" role="group" aria-label="Reading view"><button data-reader-mode="outline" aria-pressed="'+!continuous+'">Outline</button><button data-reader-mode="continuous" aria-pressed="'+continuous+'">Read full text</button></div><div class="outline-controls"><button class="textlink" id="expand-reader">Expand all</button><button class="textlink" id="collapse-reader">Collapse all</button></div></div><div id="reader-body" class="reader-body'+(continuous?' continuous':'')+'">'+d.tree.html+d.tree.children.map(n=>readingNode(n,continuous)).join('')+'</div></section><div class="reader-related">'+related+'</div>',d.title);
 const body=document.querySelector('#reader-body');
 const choose=full=>{body.classList.toggle('continuous',full);toggleDetails(body,full);document.querySelectorAll('[data-reader-mode]').forEach(b=>b.setAttribute('aria-pressed',String((b.dataset.readerMode==='continuous')===full)))};
 document.querySelectorAll('[data-reader-mode]').forEach(b=>b.addEventListener('click',()=>choose(b.dataset.readerMode==='continuous')));
 document.querySelector('#expand-reader').addEventListener('click',()=>toggleDetails(body,true));
 document.querySelector('#collapse-reader').addEventListener('click',()=>{choose(false)});
}
function about(){
 const core=window.WM_READING?.core;if(!core)return loadProblem('The requested reading could not load.');
 setPage('<section class="about pageintro">'+crumb([['The framework']])+'<h1>A power is not the institution.</h1><p>Institutions make decisions that bind people’s lives. Their powers tend to widen, outlast their purpose and become difficult to question or reverse. That tendency can be answered with structure.</p><div class="panel"><h2>Authority does not continue by default.</h2><p>Each power must show that it remains justified. A power that cannot be justified ends; the institution may carry on without it.</p><h2>Evidence, not verdicts</h2><p>WitnessMark brings together registration cards, individual powers, sourced evaluations, stop paths and reports. A record makes evidence visible; it does not adjudicate an allegation or impose an obligation on an institution that has not adopted the framework.</p></div><section class="section read-links"><h2>Read the framework</h2><p>Choose the outline to open only the sections you want, or read the complete text without leaving WitnessMark.</p><div class="reading-cards"><article class="choice-card"><h3>Core Requirements</h3><p>SCBP-04 '+esc(core.version)+' · '+core.rules+' rules in seven parts, plus definitions and explanatory text.</p><div class="actions">'+btn('Open outline','#read/core')+btn('Read full text','#read/core?view=full','secondary')+'</div></article><article class="choice-card"><h3>BPF Reasoning</h3><p>The founding text: keeping power small, stopping harm, and fixing mistakes. Non-binding.</p><div class="actions">'+btn('Open outline','#read/reasoning')+btn('Read full text','#read/reasoning?view=full','secondary')+'</div></article></div></section>'+readingLinks(['start','scope','faq','history','operations','glossary'],'Background and introductory reading')+'<section class="panel"><h2>Put the framework to work</h2><p>Use the current registration and independent review bundles to draft an evidence-based record of a real institution.</p>'+btn('Register or evaluate','#evaluate','secondary')+btn('Classification key and map','#read/classification?view=full','secondary')+'</section></section>','The framework');
}
function evaluation(){
 const b=window.WM_BUNDLES;
 const bundleCard=(k,title,desc)=>'<article class="panel bundle-card"><div class="bundle-top"><div><h2>'+esc(title)+'</h2><p class="meta">'+esc(b[k].title)+' · '+esc(b[k].version)+'</p></div></div><p>'+esc(desc)+'</p><div class="actions"><button class="btn" type="button" data-copy-bundle="'+k+'">Copy '+(k==='registration'?'registration':'review')+' bundle</button><a href="'+esc(b[k].source)+'" class="source-link" target="_blank" rel="noopener noreferrer">View source</a></div><p id="copy-status-'+k+'" class="session-msg" role="status"></p><details id="view-'+k+'"><summary>View exact bundle text</summary><label class="field" for="bundle-'+k+'"><span class="muted">Original Markdown, read-only</span><textarea id="bundle-'+k+'" rows="10" readonly spellcheck="false"></textarea></label></details></article>';
 setPage('<section class="pageintro reader-intro">'+crumb([['Catalog','#catalog'],['Register or evaluate']])+'<h1>Examine a real institution</h1><p>Register an institution on its own, or evaluate one or more of its powers using the Bounded Power Framework and public evidence.</p>'+info('These are the proposed BPF bundles for testing in a separate AI conversation. This preview does not call an AI, accept records, or publish evaluations. Its catalog contains fictional examples only.')+'</section>'+readingLinks(['inquiry','reply','classification'],'Read about examining an institution')+'<div class="evaluation-layout"><div><section class="panel"><h2>How it works</h2><ol class="evaluation-steps"><li><strong>Choose an institution.</strong> Name its location and legal entity in a new AI conversation. The assistant looks for an existing card and identifies the powers it can establish.</li><li><strong>Choose what to make.</strong> Ask for a registration card only, or choose one or more powers to evaluate. No complaint or evaluation is needed to make a card.</li><li><strong>Draft from evidence.</strong> Use the registration bundle. Every factual field requires a source or an explicit UNKNOWN. NONE EXISTS requires evidence of absence. The draft is an observed record, not the institution’s own authorization or an adjudication.</li><li><strong>Independently review the draft.</strong> If ChatGPT wrote it, use Claude; if Claude wrote it, use ChatGPT. The reviewer must check the sources and have web access.</li><li><strong>Check every source yourself.</strong> Resolve review findings with the drafting assistant. The author decides what, if anything, to publish. A draft is not a verified finding.</li></ol></section>'+bundleCard('registration','Draft a card or evaluation','Copy the complete bundle into a new conversation with a browsing-capable assistant. Name the institution and jurisdiction. Say “Create only the registration card” or choose the powers to evaluate.')+bundleCard('review','Review the record independently','Copy the complete review bundle into a new conversation with the other assistant, along with the draft record. Ask it to identify errors, not silently rewrite the record.')+'</div><aside class="sidebar"><section class="panel"><h3>Open an assistant</h3><p>Copy a bundle first, then paste it in a new conversation. Nothing is sent from WitnessMark.</p><div class="assistant-links"><a class="btn secondary" href="https://chatgpt.com/" target="_blank" rel="noopener noreferrer">ChatGPT</a><a class="btn secondary" href="https://claude.ai/" target="_blank" rel="noopener noreferrer">Claude</a></div><p class="hint">These bundles are long. If an assistant cannot accept the full text in a message, use the original source file as an attachment instead.</p></section><section class="panel"><h3>What you receive</h3><p>The proposed bundle delivers one standalone registration card, or one document with the card and separately versioned evaluations for all chosen powers. A new unregistered institution retains NNNN until registry acceptance. Later drafts reuse an existing numbered card. An accepted card would receive one permanent number, reusable by later records. The preview does not accept or number cards. Stop-trigger attachments and registry intake are not connected here yet.</p>'+btn('Explore a fictional example','#catalog?view=outline','secondary small')+'</section><section class="panel"><h3>Read the rules</h3>'+btn('Core Requirements','#read/core','secondary small')+'</section></aside></div>','Register or evaluate');
 for(const k of ['registration','review']){
  const value=b[k].markdown,area=document.querySelector('#bundle-'+k),details=document.querySelector('#view-'+k),status=document.querySelector('#copy-status-'+k);
  // Preserve the source text exactly; assigning value avoids interpreting Markdown as markup.
  area.value=value;
  document.querySelector('[data-copy-bundle="'+k+'"]').addEventListener('click',async()=>{
   try{if(!navigator.clipboard?.writeText)throw Error('Clipboard unavailable');await navigator.clipboard.writeText(value);status.textContent='Entire '+(k==='registration'?'registration':'review')+' bundle copied. Paste it into a new AI conversation.'}
   catch{details.open=true;area.focus();area.select();status.textContent='Automatic copying is unavailable. The complete text is selected; use Ctrl+C (or your browser’s Copy command).'}
  });
 }
}
function noticeView(n){
 return '<article class="mini-record">'+badge('Fictional account','neutral')+'<h3>'+esc(n.institution_name)+'</h3>'+facts([['Record ID',n.notice_id],['Reported event',n.event_date],['Recorded date',n.notice_date],['Report type',n.report_kinds.map(pretty).join(', ')],['Linked power',n.power_id]])+(n.account?'<div class="review-copy">'+esc(n.account)+'</div>':'')+'<p>'+sourceLink(n.source,'Read original statement')+'</p></article>';
}
function responseView(r){
 return '<article class="mini-record">'+badge(pretty(r.response_type),'neutral')+'<h3>'+esc(r.responder_role)+'</h3><p class="meta">'+esc(r.response_id)+' · '+esc(r.filed_date)+'</p>'+facts([['Answers record',r.record_id],['Record version',r.record_version]])+'<p>'+esc(r.summary)+'</p>'+sourceLink(r.source,'Read exact response')+'</article>';
}
function triggerView(n){
 return '<article class="mini-record">'+badge('Diagnostic · fictional','neutral')+'<h3>Stop trigger record</h3>'+facts([['Recorded date',n.recorded_date],['Mode',pretty(n.mode)],['Independent check',n.check_result],['Operation status',n.operation_status],['Disposition',pretty(n.disposition)],['Card version',n.card_version]])+'<h4>Reported condition</h4><p>'+esc(n.condition)+'</p><h4>Route and times</h4><p>'+esc(n.route)+'</p><h4>Recorded disposition</h4><p>'+esc(n.outcome)+'</p>'+sourceLink(n.source,'Read exact trigger record')+'</article>';
}
function institution(id){
 const c=getCard(id);if(!c)return missing();
 const i=c.institution;const unassigned=getNotices(id).filter(n=>n.power_id==='UNKNOWN'), replies=getResponses(id);
 const pl=c.powers.map(p=>{let es=getEvals(id,p.power_id),distinct=new Set(es.map(e=>e.evaluation_id)).size,ns=getNotices(id,p.power_id).length;return '<a class="powerlink" href="#power/'+esc(id)+'/'+esc(p.power_id)+'"><span class="powerid">'+esc(p.power_id)+'</span><div><b>'+esc(p.short_name)+'</b><small>'+distinct+' '+(distinct===1?'evaluation':'evaluations')+' · '+ns+' '+(ns===1?'witness statement':'witness statements')+'</small></div><span class="linktext">View power</span></a>'}).join('');
 setPage('<section class="pageintro">'+crumb([['Catalog','#catalog'],['Registration card']])+badge('Fictional example','neutral')+'<h1>'+esc(cleanName(i.name))+'</h1><p>'+esc(label(i.sector))+' · '+esc(c.call_number)+'</p></section><div class="record-main"><div><section class="panel"><h2>Powers held by this institution</h2><p>Each entry belongs to this institution. A similar power held elsewhere has its own record.</p><div class="p-list">'+pl+'</div></section><section class="panel"><h2>Related entities</h2><p>'+esc(i.related_entities||'UNKNOWN')+'</p></section>'+(unassigned.length?'<section class="panel"><h2>Statements with unknown power</h2><p>The institution is linked, but no particular power has been established.</p>'+unassigned.map(noticeView).join('')+'</section>':'')+(replies.length?'<section class="panel"><h2>Authority responses</h2>'+replies.map(responseView).join('')+'</section>':'')+'</div><aside class="sidebar"><section class="panel"><h3>Registration details</h3>'+facts([['Record ID',c.record_id],['Classification',c.call_number],['Classification status',c.classification_status],['Legal entity',i.legal_entity],['Country / region',i.country+' / '+i.region],['Locality',i.locality],['Card version',c.card_version],['Updated',c.updated]])+'<p>'+sourceLink(c.source,c.legacy?'Read original combined record':'Read original registration card')+'</p></section><section class="panel"><h3>About this record</h3><p>A registration card identifies an institution and its documented powers. It can stand alone; later evaluations, statements and responses can link to it. Registration is not a finding or evidence of adoption.</p>'+btn('Back to catalog','#catalog','secondary small')+'</section></aside></div>',cleanName(i.name));
}
const findingNames={conforming:'Conforming',not_conforming:'Not conforming',not_demonstrated:'Not demonstrated',not_applicable:'Not applicable'};
const findingKind={conforming:'',not_conforming:'warn',not_demonstrated:'neutral',not_applicable:'neutral'};
const requirements=['authorization','maximum_term','harm_thresholds','stop_paths','ending_plan','remedy','data_limits','visibility','floors','evasion'];
let powerTab='overview',selectedEvaluation='';
function power(id,pid){
 const c=getCard(id),p=c?.powers.find(p=>p.power_id===pid);if(!c||!p)return missing();
 const es=getEvals(id,pid),e=es.find(e=>e.evaluation_id+'-v'+e.evaluation_version===selectedEvaluation)||es[0];
 const notices=getNotices(id,pid),responses=getResponses(id,pid),triggers=getTriggers(id,pid);
 const scope=e?.whole_power_stop?.startsWith('UNKNOWN')?'Not demonstrated':!e?'Unknown':e.whole_power_stop?.startsWith('NONE EXISTS')?'None found':'See recorded evidence';
 const tabs=[['overview','Overview'],['evaluation','Evaluations'],['stops','Stop paths & triggers'],['witnesses','Witness statements'],['responses','Responses']];
 setPage('<section class="pageintro">'+crumb([['Catalog','#catalog'],[cleanName(c.institution.name),'#institution/'+id],[pid]])+badge('Fictional example','neutral')+'<h1>'+esc(p.short_name)+'</h1><p>'+esc(cleanName(c.institution.name))+' · '+esc(c.record_id+' · '+pid)+'</p><div class="power-summary"><div class="summary-card"><small>Independent stop of whole power</small><strong>'+esc(scope)+'</strong></div><div class="summary-card"><small>Evaluation versions</small><strong>'+es.length+'</strong></div><div class="summary-card"><small>Witness statements</small><strong>'+notices.length+'</strong></div></div></section><div class="record-main"><section class="panel"><div class="tabbar" role="tablist" aria-label="Power record sections">'+tabs.map(([key,t])=>'<button type="button" role="tab" aria-selected="'+(key===powerTab)+'" data-tab="'+key+'">'+esc(t)+'</button>').join('')+'</div><div id="power-panel" role="tabpanel"></div></section><aside class="sidebar"><section class="panel"><h3>Institution</h3><p>'+esc(cleanName(c.institution.name))+'</p>'+btn('View registration card','#institution/'+id,'secondary small')+'</section><section class="panel"><h3>Report an experience</h3><p>A statement can be linked to this specific power without establishing a finding.</p>'+btn('Try witness interview','#witness?card='+id+'&power='+pid,'small')+'</section><section class="panel"><h3>Related powers</h3><p>Find similar powers elsewhere. Each has its own authorization and record.</p>'+btn('Browse similar powers','#catalog?q='+encodeURIComponent(p.category.replaceAll('_',' ')),'secondary small')+'</section></aside></div>',p.short_name);
 document.querySelectorAll('[data-tab]').forEach(b=>b.addEventListener('click',()=>{powerTab=b.dataset.tab;power(id,pid);document.querySelector('[data-tab="'+powerTab+'"]').focus()}));
 let section=document.querySelector('#power-panel'); 
 const ed=e?'<p class="meta">'+(e.legacy?'Combined record · per-power view':'Power Evaluation')+' · '+esc(e.source_record_id)+' · record v'+e.evaluation_version+' · Core '+esc(edition(e))+' · '+esc(pretty(e.check_status))+'</p><p>'+sourceLink(e.source,'Read original record')+'</p>':'';
 if(powerTab==='overview'){section.innerHTML=e?'<h2>What this power does</h2>'+ed+'<p>'+esc(e.what_it_can_do)+'</p><h3>Who it reaches</h3><p>'+esc(e.who_and_where)+'</p><h3>Can the whole power be stopped?</h3><p>'+esc(e.whole_power_stop)+'</p>'+info('This is a fictional evaluation. A missing independent stop is not established merely by missing evidence. No live stop can be activated here.')+'<div class="actions"><button class="btn secondary" data-open="evaluation">Read the evaluation</button><button class="btn secondary" data-open="stops">Examine the stop paths</button></div>':empty('No evaluation has been recorded.');}
 if(powerTab==='evaluation'){
 section.innerHTML=e?'<h2>Power evaluation</h2><div class="field"><label for="ev-selector">Evaluation and version</label><select id="ev-selector">'+es.map(ev=>'<option value="'+esc(ev.evaluation_id+'-v'+ev.evaluation_version)+'" '+(ev===e?'selected':'')+'>'+esc(ev.source_record_id)+' · record v'+ev.evaluation_version+' · Core '+esc(edition(ev))+'</option>').join('')+'</select></div>'+ed+info('The selected version is shown as recorded. These fictional findings keep the Core version and date used to prepare them. They have not been re-evaluated against the current Core Requirements.')+'<div class="tablewrap"><table><thead><tr><th>Requirement</th><th>Observed evidence</th><th>Finding</th></tr></thead><tbody>'+requirements.map(k=>{let r=e.requirements?.[k];return '<tr><td>'+esc(pretty(k))+'</td><td><p>'+esc(r?.observed||'UNKNOWN')+'</p></td><td>'+badge(findingNames[r?.finding]||'Unknown',findingKind[r?.finding]||'neutral')+'</td></tr>'}).join('')+'</tbody></table></div><details><summary>Floor checklist</summary><div class="stack">'+(e.floors||[]).map(f=>'<div class="mini-record"><strong>'+esc(f.floor)+'</strong><p>'+esc(f.answer)+'</p>'+(f.source?'<p class="meta">'+esc(f.source)+'</p>':'')+'</div>').join('')+'</div></details><details><summary>Sources ('+(e.sources?.length||0)+')</summary>'+((e.sources||[]).map(s=>'<div class="mini-record"><strong>'+esc(s.id||'Source')+' · '+esc(s.title||s.kind||'')+'</strong><p>'+esc(s.link||'')+'\n'+esc(s.where||'')+'</p>'+(s.quote?'<p>'+esc(s.quote)+'</p>':'')+'<p class="meta">Verification: '+esc(s.verified||'UNKNOWN')+'</p></div>').join('')||'<p>Fictional source references are marked [EX].</p>')+'</details>'+(e.version_note?'<details><summary>Revision note</summary><p>'+esc(e.version_note)+'</p></details>':''):empty('No evaluation has been recorded.');
 const selector=document.querySelector('#ev-selector'); if(selector)selector.addEventListener('change',()=>{selectedEvaluation=selector.value;power(id,pid)});
 }
 if(powerTab==='stops'){
 section.innerHTML='<h2>What can stop this power?</h2>'+ed+'<p>'+esc(e?.whole_power_stop||'UNKNOWN')+'</p><div class="stack">'+((e?.stop_paths||[]).map((s,i)=>'<article class="mini-record"><div class="actions compact"><strong>Path '+(i+1)+'</strong>'+badge(pretty(s.reach),'neutral')+'</div><p>'+esc(s.path)+'</p>'+facts([['Held by',s.held_by],['Holder independence',pretty(s.holder_independence)],['Source',s.source]])+'</article>').join('')||empty('No stop paths are recorded in the selected evaluation.'))+'</div>'+(e?.stop_note?'<p>'+esc(e.stop_note)+'</p>':'')+'<h2 class="spaced-heading">Stop-trigger records</h2>'+info('These diagnostic records do not activate an operative stop. A statement does not establish a breach or an actual cessation.','stop')+(triggers.length?triggers.map(triggerView).join(''):empty('No separate stop-trigger record is linked to this power.'));
 }
 if(powerTab==='witnesses'){section.innerHTML='<h2>Witness statements</h2>'+info('A statement is an account, not proof, a count of distinct people, or a petition signature.')+(notices.length?'<div class="stack">'+notices.map(noticeView).join('')+'</div>':empty('No statements are linked to this power.'))+'<div class="actions">'+btn('Try witness interview','#witness?card='+id+'&power='+pid,'small')+'</div>'}
 if(powerTab==='responses'){section.innerHTML='<h2>Authority responses</h2>'+info('Each response names the original record and version it answers. A correction becomes a new version, not a replacement.')+(responses.length?'<div class="stack">'+responses.map(responseView).join('')+'</div>':empty('No authority responses are linked to this power.'));}
 document.querySelectorAll('[data-open]').forEach(b=>b.addEventListener('click',()=>{powerTab=b.dataset.open;power(id,pid)}));
}
function missing(){setPage('<section class="pageintro"><h1>Record not found</h1><p>This fictional record is not in the demonstration.</p>'+btn('Return to catalog','#catalog')+'</section>','Record not found')}
const fields=[
 {key:'own',question:'What happened?',hint:'Tell it as you remember it. Your words are kept exactly as entered. Fictional details only.',multi:true,required:true},
 {key:'date',question:'When did it happen?',hint:'Give an exact or approximate date and time, or leave it unknown.'},
 {key:'place',question:'Where did it happen?',hint:'Use an invented place. You can leave out details you do not know.'},
 {key:'institution',question:'Which institution or office was involved?',hint:'You do not need to know the particular power or its legal name.'},
 {key:'role',question:'What was your connection to what happened?',hint:'For example, a person affected, a witness, or someone told about it. Do not assume firsthand knowledge.'},
 {key:'impact',question:'What effect did it have?',hint:'Describe what you observed or experienced, if known.',multi:true},
 {key:'withheld',question:'Was a claim, benefit, service or payment denied, reduced or delayed?',hint:'If this applies, describe the reason you were given, whether you asked for reconsideration, any deadline and the effects of waiting. Do not include policy or claim numbers.',multi:true},
 {key:'want',question:'What would you like to happen now?',hint:'You can leave this blank.',multi:true},
 {key:'evidence',question:'Is there anything that could help verify the account?',hint:'Describe fictional evidence only; do not upload documents or images.',multi:true}
];
const sample={own:'I came home and found the water had been shut off. There was no notice on my door. I called the water department and was told the building owner had not paid the account. I asked how I could get the water turned back on.',date:'August 12, 2026, approximately 6 p.m.',place:'Example Apartments, Fictional City',institution:'City Water Department',role:'Tenant affected by the shutoff',impact:'My household had no running water that evening.',want:'Restore water service and explain how tenants can receive notice.',evidence:'An invented call log and a fictional photograph of the meter.'};
const insuranceSample={own:'The house had water damage and I was told not to stay in it. I asked my insurance to pay for a place to stay. The letter says it was denied. I sent a request for them to look at it again, but I have not heard back.',date:'December 20, 2026',place:'Fictional location withheld',institution:'Property insurer',role:'Policyholder',impact:'I am paying for temporary accommodation. I am worried I will run out of money before they answer.',withheld:'The letter gave a date for requesting reconsideration; I sent it. The final date for an answer is unknown.',want:'I want someone to look at it before I have nowhere to stay.',evidence:'Denial letter and reconsideration request kept privately; no attachments or policy numbers.'};
let draft=null,journey='choose',step=0,reviewMode='private',publicDraft='',confirmed=false,sessionSaved=false,linked=null;
function resetWitness(){draft=Object.fromEntries(fields.map(f=>[f.key,'']));journey='choose';step=0;reviewMode='private';publicDraft='';confirmed=false;sessionSaved=false;}
function witness(params){
 if(!draft)resetWitness();
 if(params?.get('card')&&params?.get('power')){const c=getCard(params.get('card')),p=c?.powers.find(p=>p.power_id===params.get('power'));if(c&&p)linked={card:c,power:p}}
 else if(journey==='choose')linked=null;
 const wrap=(s)=>'<div class="witness-main">'+crumb([['Witness statement']])+s+'</div>';
 const warn=info('Design demonstration: use fictional details only. The interview is simulated; no AI service is contacted, and nothing you enter is transmitted or stored.', 'warning');
 const linkInfo=linked?info('Suggested link: '+cleanName(linked.card.institution.name)+' — '+linked.power.short_name+'. The link is not a finding.'): '';
 if(journey==='choose'){
 setPage(wrap('<section class="pageintro"><h1>Tell us what happened.</h1><p>A witness statement is your account. Start with a guided interview, write it yourself, or explore a completed fictional example.</p></section>'+warn+linkInfo+readingLinks(['witness-guide','next-steps','rights'],'Read about making a statement')+'<div class="witness-grid"><section class="choice-card recommended">'+badge('Recommended')+'<h2>Start with an AI interview</h2><p>Answer one question at a time. The interviewer organizes the details into a draft without replacing your words.</p><button class="btn" data-method="interview">Begin interview demo</button><small class="muted">Simulated questions in this demonstration.</small><hr><h3>Use a real AI interview</h3><p>Copy the proposed interview bundle into a new AI conversation. It prepares a safe card and linked statement together; nothing is filed.</p><div class="actions"><button class="btn secondary" id="copy-witness-bundle">Copy interview bundle</button><a class="source-link" href="'+esc(window.WM_BUNDLES.witness.source)+'" target="_blank" rel="noopener noreferrer">View source</a></div><p id="witness-bundle-status" role="status" class="session-msg"></p><details id="witness-bundle-details"><summary>View exact bundle text</summary><textarea id="witness-bundle-text" readonly rows="8" aria-label="Original interview bundle"></textarea></details></section><section class="choice-card"><h2>Write a statement</h2><p>Prefer to complete the sections yourself? Record an account directly, with all the same options.</p><button class="btn secondary" data-method="manual">Write directly</button></section></div><section class="panel"><h2>See a completed example</h2><p>Use a fictional insurance denial or water-shutoff account to see the resulting structured statement.</p><div class="actions"><button class="btn secondary" id="insurance-example">Try insurance example</button><button class="btn secondary" id="example">Try water-shutoff example</button></div></section>'),'Make a statement');
 const wtext=document.querySelector('#witness-bundle-text');wtext.value=window.WM_BUNDLES.witness.markdown;
 document.querySelector('#copy-witness-bundle').addEventListener('click',async()=>{const status=document.querySelector('#witness-bundle-status');try{if(!navigator.clipboard?.writeText)throw Error('Clipboard unavailable');await navigator.clipboard.writeText(wtext.value);status.textContent='Interview bundle copied. Open a new AI conversation and paste it.'}catch{document.querySelector('#witness-bundle-details').open=true;wtext.focus();wtext.select();status.textContent='Copy the selected text into a new AI conversation.'}});
 document.querySelectorAll('[data-method]').forEach(b=>b.addEventListener('click',()=>{journey=b.dataset.method;if(linked&&!draft.institution)draft.institution=cleanName(linked.card.institution.name);witness(params)}));const openSample=(sample,id)=>{draft={...sample};linked={card:getCard(id),power:getCard(id).powers.find(p=>p.power_id==='P2')};journey='review';reviewMode='private';publicDraft='';confirmed=false;witness(new URLSearchParams())};document.querySelector('#example').addEventListener('click',()=>openSample(sample,'EX-0005'));document.querySelector('#insurance-example').addEventListener('click',()=>openSample(insuranceSample,'EX-0034'));return;
 }
 if(journey==='interview'){
 const f=fields[step];const prior=fields.slice(0,step).map(q=>'<div class="bubble ai"><span class="speaker">Interview prompt</span>'+esc(q.question)+'</div><div class="bubble you"><span class="speaker">Your answer</span>'+esc(draft[q.key]||'Not provided')+'</div>').join('');
 setPage(wrap('<section class="pageintro"><h1>Witness interview</h1><p>Your original answers are kept. You can go back, skip details you do not know, or switch to the full form.</p></section>'+warn+linkInfo+'<div class="progress"><span>Question '+(step+1)+' of '+fields.length+'</span><button class="textlink" id="manual">Switch to full form</button></div><progress class="track" value="'+(step+1)+'" max="'+fields.length+'" aria-label="Interview progress"></progress><section class="interview">'+(prior?'<details><summary>Earlier answers ('+step+')</summary><div class="chatlog">'+prior+'</div></details>':'')+'<div class="bubble ai"><span class="speaker">Interview prompt · simulation</span>'+esc(f.question)+'</div><form id="answerform"><div class="field"><label for="answer">'+(f.required?'Your account':'Your answer (optional)')+'</label>'+(f.multi?'<textarea id="answer" name="answer" rows="'+(f.key==='own'?7:4)+'" '+(f.required?'required':'')+'>'+esc(draft[f.key])+'</textarea>':'<input id="answer" name="answer" type="text" value="'+esc(draft[f.key])+'">')+'<p class="hint">'+esc(f.hint)+'</p></div><div class="actions"><button class="btn secondary" type="button" id="prev">'+(step?'Back':'Choose another way')+'</button><div class="actioncluster">'+(!f.required?'<button class="btn quiet" type="button" id="skip">Skip</button>':'')+'<button class="btn" type="submit">'+(step===fields.length-1?'Review statement':'Continue')+'</button></div></div></form></section>'),'Witness interview');
 const save=()=>{draft[f.key]=document.querySelector('#answer').value};
 const next=()=>{if(step===fields.length-1){journey='review';reviewMode='private';publicDraft='';confirmed=false}else step++;witness(params)};
 document.querySelector('#answerform').addEventListener('submit',e=>{e.preventDefault();save();next()});document.querySelector('#prev').addEventListener('click',()=>{save();if(step)step--;else journey='choose';witness(params)});document.querySelector('#manual').addEventListener('click',()=>{save();journey='manual';witness(params)});document.querySelector('#skip')?.addEventListener('click',()=>{draft[f.key]='';next()});return;
 }
 if(journey==='manual'){
 setPage(wrap('<section class="pageintro"><h1>Write a witness statement</h1><p>Fill in what you know. Your exact account stays separate from the organized draft.</p></section>'+warn+linkInfo+'<form class="interview" id="manualform">'+fields.map(f=>'<div class="field"><label for="field-'+f.key+'">'+esc(f.question)+' '+(!f.required?'<small>(optional)</small>':'')+'</label>'+(f.multi?'<textarea id="field-'+f.key+'" name="'+f.key+'" '+(f.required?'required':'')+'>'+esc(draft[f.key])+'</textarea>':'<input type="text" id="field-'+f.key+'" name="'+f.key+'" value="'+esc(draft[f.key])+'">')+'<p class="hint">'+esc(f.hint)+'</p></div>').join('')+'<div class="actions"><button type="button" class="btn secondary" id="methods">Choose another way</button><button class="btn" type="submit">Review statement</button></div></form>'),'Write a statement');const save=()=>{let fd=new FormData(document.querySelector('#manualform'));fields.forEach(f=>draft[f.key]=fd.get(f.key))};document.querySelector('#manualform').addEventListener('submit',e=>{e.preventDefault();save();journey='review';reviewMode='private';publicDraft='';confirmed=false;witness(params)});document.querySelector('#methods').addEventListener('click',()=>{save();journey='choose';witness(params)});return;
 }
 if(journey==='review'){
 const formal=standardStatement();
 setPage(wrap('<section class="pageintro"><h1>Review your statement</h1><p>Your exact account and a standardized statement are separate. The standardized text is a draft, not a finding about what happened.</p></section>'+warn+linkInfo+'<div class="tabbar" role="tablist" aria-label="Statement copies"><button role="tab" data-copy="private" aria-selected="'+(reviewMode==='private')+'">Private draft</button><button role="tab" data-copy="public" aria-selected="'+(reviewMode==='public')+'">Shareable copy</button></div><section class="interview" id="reviewarea">'+(reviewMode==='private'?'<h2>Original words</h2><div class="review-copy">'+esc(draft.own||'Not provided')+'</div><h2 class="spaced-heading">Standardized statement</h2><div class="review-copy">'+esc(formal)+'</div><p class="hint">This deterministic draft uses only the supplied details. No fact was added, and “unknown” is not a negative finding.</p><div class="actions"><button class="btn secondary" id="edit">Edit answers</button><button class="btn" id="public">Prepare shareable copy</button></div>':'<h2>Choose what others could see</h2><p>The public copy starts empty. Write or paste only the details you want others to see. Do not include names, exact addresses, contact details or identifying context.</p><div class="field"><label for="public-text">Shareable version</label><textarea id="public-text" rows="9" placeholder="Write a fictional, non-identifying version…">'+esc(publicDraft)+'</textarea><p class="hint">The original private wording above stays unchanged. This demonstration cannot reliably detect identifying information.</p></div><button class="btn secondary small" id="public-sample">Use fictional redacted example</button><label class="check-label"><input type="checkbox" id="confirm-public" '+(confirmed?'checked':'')+'>I reviewed every part of this fictional shareable copy and approve the text.</label><div class="actions"><button class="btn secondary" id="private">View private draft</button><button class="btn" id="save-demo" '+(!confirmed||!publicDraft.trim()?'disabled':'')+'>Save demo to session</button></div><p id="session-status" role="status" class="session-msg">'+(sessionSaved?'Fictional demo saved in this open page only. Nothing was submitted or published.':'')+'</p>')+'</section><div class="actions"><button class="textlink" id="restart">Start a new fictional statement</button><a href="#home">Return home</a></div>'),'Review statement');
 function savePublic(){if(document.querySelector('#public-text'))publicDraft=document.querySelector('#public-text').value;}
 document.querySelectorAll('[data-copy]').forEach(b=>b.addEventListener('click',()=>{savePublic();reviewMode=b.dataset.copy;witness(params)}));document.querySelector('#public')?.addEventListener('click',()=>{reviewMode='public';witness(params)});document.querySelector('#private')?.addEventListener('click',()=>{savePublic();reviewMode='private';witness(params)});document.querySelector('#edit')?.addEventListener('click',()=>{journey='manual';confirmed=false;sessionSaved=false;witness(params)});document.querySelector('#restart').addEventListener('click',()=>{resetWitness();witness(params)});
 if(reviewMode==='public'){
 const text=document.querySelector('#public-text'),check=document.querySelector('#confirm-public'),save=document.querySelector('#save-demo');
 const update=()=>{publicDraft=text.value;confirmed=check.checked;save.disabled=!confirmed||!publicDraft.trim()};
 text.addEventListener('input',()=>{check.checked=false;sessionSaved=false;document.querySelector('#session-status').textContent='';update()});check.addEventListener('change',update);
 document.querySelector('#public-sample').addEventListener('click',()=>{text.value=linked?.card?.card_id==='EX-0034'?'A fictional property insurance policyholder reported that payment for temporary accommodation was denied after water damage. They requested reconsideration and said they were paying for accommodation while waiting. This is an invented account, not a verified event.':'On an approximate date in August 2026, a fictional tenant reported that water to their building had been shut off and said the account had not been paid by the building owner. The tenant requested restoration and an explanation of notice procedures. This is an invented example, not a verified event.';check.checked=false;sessionSaved=false;update()});
 save.addEventListener('click',()=>{update();if(!confirmed||!publicDraft.trim())return;sessionSaved=true;document.querySelector('#session-status').textContent='Fictional demo saved in this open page only. Nothing was submitted or published.'});
 }
 }
}
function standardStatement(){const y=k=>draft[k]||'Not provided';const lead=(draft.date?'On '+draft.date+', ':'At a time not specified, ')+(draft.place?'at '+draft.place+', ':'at a place not specified, ')+'I report the following'+(draft.institution?' concerning '+draft.institution:'')+'. '+(draft.role?'My connection to the event: '+draft.role+'.':'My connection to the event was not specified.');return 'Witness statement — proposed draft\n\n'+lead+'\n\nAccount (witness’s original words):\n'+y('own')+'\n\nEffects as reported:\n'+y('impact')+(draft.withheld?'\n\nReported denial, delay or reduction:\n'+draft.withheld:'')+'\n\nRequested outcome:\n'+y('want')+'\n\nPossible evidence identified (not independently verified):\n'+y('evidence')}
function loadProblem(message='Part of the preview could not load.'){
 setPage('<section class="pageintro"><h1>'+esc(message)+'</h1><p>Refresh the page to load the current version. You can still read the framework directly from its source repository.</p><div class="actions">'+btn('Return home','#home','secondary')+'<a class="btn" href="'+esc(REPOSITORY)+'" target="_blank" rel="noopener noreferrer">Source repository</a></div></section>','Preview loading problem');
}
// Maps tab. The map data is large, so it is loaded only when the tab is first opened.
let mapsLoading=false,mapsIndex=null;
const mapUrl=(m,s)=>'#maps/'+m.key+(s?'?section='+encodeURIComponent(s):'');
const ruleUrl=id=>'#maps/rule/'+id;
const count=(n,one,many=one+'s')=>n+' '+(n===1?one:many);
function loadMaps(then){
 if(window.WM_MAPS)return then();
 setPage('<section class="pageintro"><h1>Framework maps</h1><p>Loading the maps…</p></section>','Maps');
 if(mapsLoading)return;mapsLoading=true;
 const s=document.createElement('script');s.src=document.querySelector('meta[name="maps-data"]').content;
 s.onload=()=>{mapsLoading=false;render()};
 s.onerror=()=>{mapsLoading=false;s.remove();if(location.hash.startsWith('#maps'))loadProblem('The maps could not load.')};
 document.head.append(s);
}
function nestSections(list){
 const root={level:0,children:[]},stack=[root];
 for(const s of list){while(stack.at(-1).level>=s.level)stack.pop();const n={...s,children:[]};stack.at(-1).children.push(n);stack.push(n)}
 return root.children;
}
// Every paragraph, table row and diagram, with the rules it cites.
function mapPassages(){
 if(mapsIndex)return mapsIndex;
 const all=[],parser=new DOMParser();
 for(const m of window.WM_MAPS.maps)for(const s of m.sections){
  all.push({m,s,i:-1,text:s.title,rules:s.rules});
  parser.parseFromString(s.html,'text/html').querySelectorAll('tr,p,pre').forEach((e,i)=>{
   if(e.querySelector('th'))return;
   const text=e.tagName==='TR'?[...e.cells].map(c=>c.textContent.trim()).filter(Boolean).join(' | '):e.textContent;
   all.push({m,s,i,text:text.replace(/\s+/g,' ').trim(),rules:(e.dataset.rules||'').split(' ').filter(Boolean)});
  });
 }
 return mapsIndex=all;
}
function passageGroups(list,words=[]){
 const rx=words.length&&new RegExp('('+words.map(w=>w.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')).join('|')+')','gi');
 const show=p=>{
  const at=words.length?p.text.toLowerCase().indexOf(words[0]):0,from=at>120?at-80:0;
  const cut=(from?'…':'')+p.text.slice(from,from+280)+(p.text.length>from+280?'…':'');
  return '<li><a href="'+esc(mapUrl(p.m,p.s.slug)+(p.i<0?'':'&passage='+p.i))+'"><small>'+esc(p.s.title)+'</small>'+(p.i<0?'<span>Section heading</span>':'<span>'+(rx?cut.split(rx).map((t,i)=>i%2?'<mark>'+esc(t)+'</mark>':esc(t)).join(''):esc(cut))+'</span>')+'</a></li>'};
 return window.WM_MAPS.maps.map(m=>{
  const own=list.filter(p=>p.m===m);
  return own.length?'<details class="reader-node"'+openAttr(list.length<30)+'><summary>'+esc(m.title)+' <span class="meta">'+count(own.length,'passage')+'</span></summary><ul class="passages">'+own.slice(0,60).map(show).join('')+'</ul>'+(own.length>60?'<p>Showing the first 60 of '+own.length+'. Add a word to narrow the search.</p>':'')+'</details>':''}).join('');
}
function mapsMenu(currentKey,rule){
 let group='',maps='',part='',sub='',rules='',open=false;
 const branch=n=>n.children.length?'<details><summary>'+esc(n.title)+'</summary><div>'+(n.html?'<a href="'+esc(mapUrl(branch.map,n.slug))+'">Overview</a>':'')+n.children.map(branch).join('')+'</div></details>':'<a href="'+esc(mapUrl(branch.map,n.slug))+'">'+esc(n.title)+'</a>';
 for(const m of window.WM_MAPS.maps){
  if(m.group!==group){group=m.group;maps+='<h3>'+esc(group)+'</h3>'}
  branch.map=m;
  maps+='<details'+openAttr(m.key===currentKey)+'><summary>'+esc(m.title)+'</summary><div><a href="'+mapUrl(m)+'">Whole map</a>'+nestSections(m.sections).map(branch).join('')+'</div></details>';
 }
 const at=window.WM_MAPS.rules.find(r=>r.id===rule);
 for(const r of window.WM_MAPS.rules){
  if(r.part!==part){if(open)rules+=(sub?'</div></details>':'')+'</div></details>';part=r.part;sub='';open=true;const [a,b='']=part.split(' — ');rules+='<details'+openAttr(at?.part===part)+'><summary>'+esc(a.replace('PART','Part')+': '+b.charAt(0)+b.slice(1).toLowerCase())+'</summary><div>'}
  if(r.group!==sub){if(sub)rules+='</div></details>';sub=r.group;if(sub)rules+='<details'+openAttr(at?.part===part&&at.group===sub)+'><summary>'+esc(sub)+'</summary><div>'}
  rules+='<a href="'+ruleUrl(r.id)+'"'+(r===at?' aria-current="page"':'')+'>'+esc(r.id+' '+r.title)+'</a>';
 }
 if(open)rules+=(sub?'</div></details>':'')+'</div></details>';
 return '<aside class="maps-menu" aria-label="Browse the maps"><details class="maps-branch"'+openAttr(!rule)+'><summary>Browse by map</summary><div>'+maps+'</div></details><details class="maps-branch"'+openAttr(rule)+'><summary>Browse by rule</summary><div>'+rules+'</div></details></aside>';
}
function mapsPage(trail,title,intro,actions,body,currentKey,rule,query=''){
 setPage('<section class="pageintro maps-intro">'+crumb(trail)+'<h1>'+esc(title)+'</h1><p>'+esc(intro)+'</p><form class="searchbar" id="maps-search"><span class="search-icon" aria-hidden="true"></span><input name="q" type="search" value="'+esc(query)+'" placeholder="Search every map, or a rule such as 3.A.7" aria-label="Search every map"><button class="btn" type="submit">Search</button></form></section><div class="maps-layout">'+mapsMenu(currentKey,rule)+'<section class="maps-main">'+(actions?'<div class="actions">'+actions+'</div>':'')+body+'</section></div>',title==='Framework maps'?'Maps':title);
 document.querySelector('#maps-search').addEventListener('submit',e=>{e.preventDefault();const q=new FormData(e.currentTarget).get('q').trim(),r=window.WM_MAPS.rules.find(r=>r.id===q.toUpperCase());route(r?'maps/rule/'+r.id:'maps/search?q='+encodeURIComponent(q))});
}
function mapsHome(){
 let group='',list='';
 for(const m of window.WM_MAPS.maps){if(m.group!==group){group=m.group;list+='<h2>'+esc(group)+'</h2>'}list+='<a class="map-question" href="'+mapUrl(m)+'"><strong>'+esc(m.question||m.title)+'</strong><span>'+(m.question?esc(m.title)+' · ':'')+count(m.cited,'rule')+' cited</span></a>'}
 mapsPage([['Maps']],'Framework maps','Choose a question to open the map that answers it. The maps are working documents and not binding; the Core Requirements control.','',list);
}
function mapView(m,params){
 const section=params.get('section'),passage=params.get('passage');
 const node=(n,i)=>'<details class="reader-node level-'+n.level+'" id="section-'+esc(n.slug)+'"'+openAttr(i===0&&!section)+'><summary>'+esc(n.title)+'</summary><div class="reader-content"><div class="map-text">'+n.html+'</div>'+n.children.map(c=>node(c)).join('')+'</div></details>';
 mapsPage([['Maps','#maps'],[m.title]],m.title,m.question,'<button class="btn secondary small" id="expand-map">Expand all</button><button class="btn secondary small" id="collapse-map">Collapse all</button>'+sourceLink(m.source,'View source on GitHub'),'<div class="reader-body" id="map-body">'+nestSections(m.sections).map((n,i)=>node(n,i)).join('')+'</div>',m.key);
 const body=document.querySelector('#map-body');
 document.querySelector('#expand-map').addEventListener('click',()=>toggleDetails(body,true));
 document.querySelector('#collapse-map').addEventListener('click',()=>toggleDetails(body,false));
 body.querySelectorAll('table').forEach(t=>{const heads=[...t.rows[0].cells].map(c=>c.textContent);t.querySelectorAll('tbody tr').forEach(r=>[...r.cells].forEach((c,i)=>{c.dataset.label=heads[i]||''}))});
 if(section&&passage!==null)return ()=>{const p=document.getElementById('section-'+section)?.querySelector('.map-text').querySelectorAll('tr,p,pre')[passage];if(p){p.classList.add('found');p.scrollIntoView({block:'center'})}};
}
function mapRule(r){
 const found=mapPassages().filter(p=>p.rules.includes(r.id)),maps=new Set(found.map(p=>p.m)).size;
 mapsPage([['Maps','#maps'],['Rule '+r.id]],r.id+' '+r.title,'Cited in '+maps+' of '+count(window.WM_MAPS.maps.length,'map')+', '+count(found.length,'passage')+'.',btn('Read this rule','#read/core?view=full&section='+encodeURIComponent(r.slug),'small'),passageGroups(found)||empty('No map cites this rule yet.'),'',r.id);
}
function mapsSearch(q){
 const words=q.toLowerCase().split(/\s+/).filter(Boolean),has=t=>words.every(w=>t.toLowerCase().includes(w));
 const found=words.length?mapPassages().filter(p=>has(p.text)):[],rules=words.length?window.WM_MAPS.rules.filter(r=>has(r.id+' '+r.title)).slice(0,12):[];
 mapsPage([['Maps','#maps'],['Search']],count(found.length,'match','matches'),'For “'+q+'” in every map.',rules.map(r=>btn(r.id+' '+r.title,ruleUrl(r.id),'secondary small')).join(''),passageGroups(found,words)||empty('No passage contains all of those words. Try fewer words, or use the menu.'),'','',q);
}
function maps(parts,params){
 if(parts[1]==='rule'){const r=window.WM_MAPS.rules.find(r=>r.id===parts[2]);if(r)return mapRule(r)}
 if(parts[1]==='search')return mapsSearch(params.get('q')||'');
 const m=window.WM_MAPS.maps.find(m=>m.key===parts[1]);
 return m?mapView(m,params):mapsHome();
}
function render(){
 try {
 let after;let [raw,q='']=location.hash.slice(1).split('?'),parts=raw.split('/'),params=new URLSearchParams(q);
 if(parts[0]!=='power'){powerTab='overview';selectedEvaluation=''}
 if(parts[0]==='catalog')catalog(params.get('q')||'',params.get('view'));else if(parts[0]==='institution')institution(parts[1]);else if(parts[0]==='power'){powerTab='overview';selectedEvaluation='';power(parts[1],parts[2])}else if(parts[0]==='witness')witness(params);else if(parts[0]==='about')about();else if(parts[0]==='read')readDocument(parts[1],params.get('view')==='full');else if(parts[0]==='evaluate')evaluation();else if(parts[0]==='maps')loadMaps(()=>{after=maps(parts,params)});else home();
 window.scrollTo(0,0);
 if(['read','maps'].includes(parts[0])&&params.get('section')){
  const target=document.getElementById('section-'+params.get('section'));
  if(target){let parent=target;while(parent){if(parent.tagName==='DETAILS')parent.open=true;parent=parent.parentElement;}target.scrollIntoView({block:'start'});}
 }
 after?.();
 } catch(error){console.error('WitnessMark route failed',error);loadProblem();}
}
window.addEventListener('hashchange',render);render();
