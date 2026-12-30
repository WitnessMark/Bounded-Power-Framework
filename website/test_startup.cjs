const fs=require('node:fs'), path=require('node:path'),vm=require('node:vm'),assert=require('node:assert/strict'),crypto=require('node:crypto');
const root=path.join(__dirname,'..','docs');
const config=JSON.parse(fs.readFileSync(path.join(__dirname,'site-config.json'),'utf8'));
const html=fs.readFileSync(path.join(root,'index.html'),'utf8');
assert(html.includes('Loading WitnessMark'));
const scripts=[...html.matchAll(/<script src="([^"]+)" defer><\/script>/g)].map(m=>m[1]);
assert.equal(scripts.length,4);
for(const name of [...scripts,...[...html.matchAll(/<link rel="stylesheet" href="([^"]+)"/g)].map(m=>m[1])]){
 const bytes=fs.readFileSync(path.join(root,name));
 assert(name.includes(crypto.createHash('sha256').update(bytes).digest('hex').slice(0,16)));
}
function boot({skip=[],oldReader=false,hash='#home',tab=null,action=null}={}){
 const nodes=new Map();
 function node(s){if(!nodes.has(s))nodes.set(s,{innerHTML:'',value:'',classList:{toggle(){}},addEventListener(){},setAttribute(){},removeAttribute(){},querySelector(){return node('sub')},querySelectorAll(){return []}});return nodes.get(s)}
 const context={console:{error(){}},URLSearchParams,document:{querySelector:node,querySelectorAll(){return []},getElementById(){return null}},location:{hash},window:{addEventListener(){},scrollTo(){}},navigator:{},FormData:class{}};
 vm.createContext(context);
 for(const name of scripts){
  const base=name.split('.')[0];
  if(skip.includes(base))continue;
  vm.runInContext(fs.readFileSync(path.join(root,name),'utf8'),context,{filename:name});
  if(base==='reading'&&oldReader)delete context.window.WM_READING.classification;
 }
 if(tab)vm.runInContext(`powerTab=${JSON.stringify(tab)};power('EX-0034','P2')`,context);
 if(action)vm.runInContext(action,context);
 return node('#content').innerHTML+' '+node('#power-panel').innerHTML;
}
assert(boot().includes('Keeping power small enough to stop.'));
assert(boot({oldReader:true}).includes('Keeping power small enough to stop.'));
assert(boot({skip:['reading']}).includes('Keeping power small enough to stop.'));
assert(boot({skip:['data']}).includes('Part of the preview could not load.'));
assert(boot({skip:['bundles'],hash:'#evaluate'}).includes('Part of the preview could not load.'));
assert(boot({oldReader:true,hash:'#read/classification'}).includes('The requested reading could not load.'));
assert(boot({hash:'#read/classification?view=full'}).includes('Classification key and map'));
assert(boot({hash:'#evaluate'}).includes('Create only the registration card'));
assert(boot({hash:'#evaluate'}).includes('No complaint or evaluation is needed to make a card.'));
const readerChecks={
 orientation:'Safety is not a feeling. It is a structural condition.',
 start:'This is for the people living inside systems they didn',
 'witness-guide':'What happened',
 'next-steps':'This is general information, not legal advice',
 rights:'Your Rights and the Core Requirements',
 inquiry:'An inquiry produces an',
 reply:'Right of Reply',
 scope:'A healthy society is not one that never makes mistakes.',
 faq:'Is this a political system?',
 history:'This is background reading',
 operations:'Operations Manual',
 glossary:'Glossary'
};
for(const [k,x] of Object.entries(readerChecks)){
 const rendered=boot({hash:'#read/'+k+'?view=full'});
 assert(rendered.includes(x), 'Missing reader: '+k);
 assert(rendered.includes('reader-body continuous'), 'Reader should open all sections: '+k);
 assert(rendered.includes('View exact source on GitHub'));
}
assert(boot({hash:'#read/start?view=full'}).includes('section-1-something-happened-to-me'));
assert(boot({hash:'#read/start?view=full'}).includes('#read/witness-guide?view=full'));
assert(boot({hash:'#about'}).includes('What This Is and Is Not'));
assert(boot({hash:'#evaluate'}).includes('Inquiry Guide'));
assert(boot({hash:'#witness'}).includes('What You Can Do'));
assert(boot({hash:'#catalog'}).includes('Inquiry Guide'));
assert(boot({hash:'#home'}).includes('34 fictional institutions · 91 recorded powers'));
assert(boot({hash:'#institution/EX-0034'}).includes('PRV-INS-BPF-NNNN'));
assert(boot({hash:'#institution/EX-0034'}).includes('Claim payment decisions'));
assert(boot({hash:'#institution/EX-0017'}).includes('Statements with unknown power'));
assert(boot({hash:'#power/EX-0034/P1'}).includes('No evaluation has been recorded.'));
assert(boot({hash:'#power/EX-0034/P2',tab:'evaluation'}).includes('No independent power-wide stop') || boot({hash:'#power/EX-0034/P2',tab:'evaluation'}).includes('No stop is designated'));
assert(boot({hash:'#power/EX-0034/P2',tab:'stops'}).includes('Diagnostic · fictional'));
assert(boot({hash:'#power/EX-0034/P2',tab:'stops'}).includes('Unresolved'));
assert(boot({hash:'#power/EX-0034/P2',tab:'witnesses'}).includes('SCBP-WR-EXAMPLE-PROPERTY-DENIAL'));
assert(boot({hash:'#power/EX-0034/P2',tab:'witnesses'}).includes('SCBP-WR-EXAMPLE-PROPERTY-DELAY'));
assert(boot({hash:'#read/aggregate?view=full'}).includes('Distinct current powers'));
assert(boot({hash:'#read/insurance?view=full'}).includes('Fictional source exhibits'));
assert(boot({hash:'#witness'}).includes('Try insurance example'));
assert(boot({hash:'#read/core?view=full'}).includes(config.repository+'/blob/'+config.branch+'/'));

assert(html.includes('data-nav="orientation">Orientation</a>'));
assert(html.includes(config.repository));
const core=boot({hash:'#read/core?view=full'});
assert((core.match(/<summary>[1-7]\.(?:[A-E]\.)?\d+ /g)||[]).length===101);
assert(core.includes('Not in effect · Not adopted by anyone'));
// The site shows the current framework only, with no version history or corrections.
const generated=scripts.filter(n=>/^(reading|app)\./.test(n)).map(n=>fs.readFileSync(path.join(root,n),'utf8')).join('')+html;
// The site is public, and its working witness form keeps its own address.
assert(!/private design/i.test(generated));
assert(fs.existsSync(path.join(root,'witness-report','index.html')));
assert(boot({hash:'#read/witness-guide?view=full'}).includes('href="witness-report/"'));
for(const phrase of ['previous/','change statement','Change-Statement','corrects [v1','corrects <a','development archive','BPF-2026-12-23','release baseline','v1 baseline'])assert(!generated.toLowerCase().includes(phrase.toLowerCase()),'Framework history is shown: '+phrase);
// Maps tab: its data is fingerprinted, loaded on demand, and complete.
const mapsFile=html.match(/<meta name="maps-data" content="([^"]+)">/)[1],mapsText=fs.readFileSync(path.join(root,mapsFile),'utf8');
assert(mapsFile.includes(crypto.createHash('sha256').update(mapsText).digest('hex').slice(0,16)));
const mapsWindow={window:{}};vm.runInNewContext(mapsText,mapsWindow);const {maps:allMaps,rules}=mapsWindow.window.WM_MAPS;
assert.equal(allMaps.length,fs.readdirSync(path.join(__dirname,'..','05-Reference','05-Maps')).filter(f=>f.endsWith('.md')&&f!=='README.md').length);
assert.equal(rules.length,101);
assert(!/ style="/.test(mapsText.replaceAll('\\"','"')),'The security policy blocks inline styles');
const openMaps=hash=>boot({hash,action:mapsText+';render()'});
assert(openMaps('#maps').includes('Browse by rule'));
for(const m of allMaps){
 assert(openMaps('#maps').includes('href="#maps/'+m.key+'"'));
 const shown=openMaps('#maps/'+m.key);
 for(const s of m.sections)assert(shown.includes('id="section-'+s.slug+'"'),m.key+' is missing '+s.title);
}
const coreSlugs=new Set([...core.matchAll(/id="section-([^"]+)"/g)].map(m=>m[1]));
for(const r of rules)assert(coreSlugs.has(r.slug),'No section for rule '+r.id);
console.log('Verified exact fingerprinted release, current and older reader compatibility, visible fallback on missing data or bundle, and key route.');
