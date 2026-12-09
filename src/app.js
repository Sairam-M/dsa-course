/* App shell: home, part view, quiz renderer, revision queue. */
/* Progress: one object, mem, saved under KEY. mem.v is its version; migrate() upgrades older saves on load.
   Quiz answers are keyed by permanent item ids and the recap deck by card ids (content/quiz_ids.json), so
   a later login can sync and merge mem safely. Rules and tests: guide/STORAGE_CHANGE_LOG.md. */
const KEY=window.PREVIEW_KEY||'dsa-m1s1-v1',MEM_V=2;let mem={q:{},v:MEM_V},memLocked=false;
function migrate(m){
  if(!m.v){/* v1 to v2: the recap deck's place moves from its own key (card positions) into mem.deck (card ids) */
    COURSE.parts.forEach(p=>(p.steps?p.steps.flatMap(s=>s.blocks):p.blocks).forEach(b=>{
      if(b.k!=='board'||b.name!=='flash')return;const key=b.cfg.key||'deck',ids=b.cfg.cards.map((c,i)=>c.id||String(i));
      let st=null;try{st=JSON.parse(localStorage.getItem('dsa-flash-'+key))}catch(e){}
      if(!st||!Array.isArray(st.q))return;const f=x=>ids[x],cv=o=>({q:o.q.map(f).filter(Boolean),back:(o.back||[]).map(f).filter(Boolean),miss:(o.miss||[]).map(f).filter(Boolean),knew:o.knew||0,pos:o.pos||0,n:ids.length});
      m.deck=m.deck||{};if(!m.deck[key])m.deck[key]={...cv(st),hist:(st.hist||[]).map(cv)}}));
    m.v=2}
  return m}
const load=()=>{let s=null;try{s=localStorage.getItem(KEY)}catch(e){return}
  let m=null;if(s){try{m=JSON.parse(s)}catch(e){}
    if(!m||typeof m!=='object'){try{localStorage.setItem(KEY+'-broken',s)}catch(e){}m=null}}
  m=m||{};if(m.v>MEM_V){mem=m;mem.q=mem.q||{};memLocked=true;return}/* saved by a newer version: read it, never overwrite it */
  const v0=m.v;mem=migrate(m);mem.q=mem.q||{};if(s&&mem.v!==v0)try{localStorage.setItem(KEY,JSON.stringify(mem))}catch(e){}};
const save=()=>{if(!memLocked)try{localStorage.setItem(KEY,JSON.stringify(mem))}catch(e){}checkWins()};
load();
const P=COURSE.parts,byId=Object.fromEntries(P.map(p=>[p.id,p]));
const blocksOf=p=>p.steps?p.steps.flatMap(s=>s.blocks):p.blocks;
const items=p=>blocksOf(p).filter(b=>b.k==='quiz').flatMap(b=>b.items);
const allItems=()=>P.flatMap(p=>items(p));
const prog=p=>{if(p.kind==='recap')return mem.recap&&mem.recap[p.id]?2:0;if(p.kind==='try'){const ls=blocksOf(p).filter(b=>b.k==='prac').flatMap(b=>b.links);return ls.some(l=>mem.tried&&mem.tried[l.u])?2:0}const it=items(p);const n=it.filter(i=>mem.q[i.id]).length;if(p.steps){/* the Quiz tab is optional: Learn and Challenge finish a part */const sd=s=>mem.sd&&mem.sd[p.id+':'+s.id];const need=p.steps.filter(s=>s.id==='learn'||s.id==='challenge');if(need.every(sd)||(it.length&&n===it.length))return 2;return(n||p.steps.some(sd))?1:0}return n===0?0:(n===it.length?2:1)};
function rng(seed){let s=0;for(const c of seed)s=(s*31+c.charCodeAt(0))>>>0;return()=>{s=(s*1664525+1013904223)>>>0;return s/4294967296}}
function shuffle(a,seed){const r=rng(seed),b=a.slice();for(let i=b.length-1;i>0;i--){const j=Math.floor(r()*(i+1));[b[i],b[j]]=[b[j],b[i]]}return b}
const root=document.getElementById('app');
function codeBlock(c){if(!c)return null;const pre=h('pre',{},LT(c));if(typeof c==='object')onLang(pre,()=>{pre.textContent=LT(c)});return pre}

function renderQuiz(it,box,onAnswer,opts){
  opts=opts||{};const q=h('div',{class:'q'});const fb=h('div');
  const first=!mem.q[it.id]||opts.revise;
  const record=ok=>{if(!mem.q[it.id]||opts.revise){mem.q[it.id]=ok?'ok':'miss';save()}onAnswer&&onAnswer(ok)};
  const finish=(ok)=>{fb.className='msg '+(ok?'ok':'bad');fb.innerHTML=(ok?'Correct. ':'Not quite. ')+it.why;record(ok)};
  q.append(h('div',{html:it.q}));if(it.code)q.append(codeBlock(it.code));
  if(it.k==='mcq'){const list=h('div',{class:'opts'});shuffle(it.o,it.id).forEach(o=>{const b=h('button',{class:'opt'},o);b.onclick=()=>{list.querySelectorAll('button').forEach(x=>{x.disabled=true;if(x.textContent===it.a)x.classList.add('ok')});if(o!==it.a)b.classList.add('bad');finish(o===it.a)};list.append(b)});q.append(list)}
  else if(it.k==='multi'){const sel=new Set(),list=h('div',{class:'opts'});const go=h('button',{class:'btn pri'},'Check');
    shuffle(it.o,it.id).forEach(o=>{const b=h('button',{class:'opt'},h('span',{},'☐'),h('span',{},o));b.onclick=()=>{sel.has(o)?sel.delete(o):sel.add(o);b.classList.toggle('on',sel.has(o));b.firstChild.textContent=sel.has(o)?'☑':'☐'};list.append(b)});
    go.onclick=()=>{list.querySelectorAll('button').forEach(x=>{x.disabled=true;const t=x.lastChild.textContent;if(it.a.includes(t))x.classList.add('ok');else if(sel.has(t))x.classList.add('bad')});go.disabled=true;finish(sel.size===it.a.length&&it.a.every(a=>sel.has(a)))};
    q.append(list,go)}
  else if(it.k==='order'){const picked=[],pool=h('div',{class:'opts'}),line=h('p',{class:'small'},'Your order: ');const go=h('button',{class:'btn pri',disabled:'1'},'Check'),rs=h('button',{class:'btn',style:'margin-left:8px'},'Reset');
    const draw=()=>{line.textContent='Your order: '+picked.join('  →  ');go.disabled=picked.length!==it.items.length};
    shuffle(it.items,it.id).forEach(o=>{const b=h('button',{class:'opt'},o);b.onclick=()=>{picked.push(o);b.disabled=true;draw()};pool.append(b)});
    rs.onclick=()=>{picked.length=0;pool.querySelectorAll('button').forEach(x=>x.disabled=false);draw()};
    go.onclick=()=>{go.disabled=rs.disabled=true;pool.querySelectorAll('button').forEach(x=>x.disabled=true);const ok=picked.join('|')===it.a.join('|');finish(ok);if(!ok)fb.append(h('p',{},'Correct order: '+it.a.join(' → ')))};
    q.append(pool,line,go,rs)}
  q.append(fb);box.append(q);return q}

function topBar(crumb,href){return h('div',{class:'top'},h('a',{href:href||'#/s/1',class:'crumb'},crumb||'← Segment 1'),h('button',{class:'btn sm',onclick:()=>{const d=document.documentElement;const dark=d.dataset.theme?d.dataset.theme==='dark':matchMedia('(prefers-color-scheme: dark)').matches;d.dataset.theme=dark?'light':'dark'}},'Light / dark'))}

function home(){
  root.innerHTML='';root.append(topBar('← '+COURSE.module.title,'#/m/'+COURSE.module.id));
  const done=P.filter(p=>prog(p)===2).length;
  root.append(h('h1',{},COURSE.title),h('p',{class:'muted'},COURSE.sub),
    langBar(),h('div',{class:'card'},h('p',{class:'small muted'},`${done} of ${P.length} parts finished`),h('div',{class:'bar'},h('i',{style:`width:${done/P.length*100}%`}))),planCard(home));
  const miss=allItems().filter(i=>mem.q[i.id]==='miss').length;
  const nxt=P.find(p=>prog(p)!==2&&!(p.tag&&/^(advanced|optional)/.test(p.tag)));
  const row=h('div',{class:'row'});
  if(nxt)row.append(h('a',{class:'btn pri',href:'#/p/'+nxt.id,style:'text-decoration:none'},done?'Continue: '+nxt.id+' '+nxt.title:'Start with '+nxt.title));
  if(miss)row.append(h('a',{class:'btn',href:'#/revise',style:'text-decoration:none'},`Revise ${miss} missed`));
  root.append(row);
  let cur=null;P.forEach(p=>{if(p.topic!==cur){cur=p.topic;root.append(h('div',{class:'topic'},h('div',{class:'small muted'},cur===9?'Wrap-up':'Topic '+cur),h('div',{class:'t'},cur===9?'Checkpoint':COURSE.topics[cur])))}
    const kids=[h('span',{class:'dot '+['','half','done'][prog(p)]}),h('span',{class:'n'},/^S\./.test(p.id)?'':p.id),h('span',{class:'tt'},p.title),p.tag?h('span',{class:'tag'},p.tag):null];
    if(!picking){root.append(h('a',{class:'part'+(p.kind==='try'?' sub':''),href:'#/p/'+p.id},...kids));return}
    const ids=planNow().ids,on=ids.includes(p.id),fin=prog(p)===2;
    const bt=h('button',{class:'part pick'+(p.kind==='try'?' sub':'')+(on?' on':''),'aria-pressed':on?'true':'false',onclick:()=>{const cur=planNow().ids;if(cur.includes(p.id))setPlan(cur.filter(x=>x!==p.id));else if(cur.length<3)setPlan(cur.concat(p.id));const y=scrollY;home();scrollTo(0,y)}},...kids,h('span',{class:'padd'},fin?'Finished':on?'✓ Added':'+ Add'));
    if(fin||(!on&&ids.length>=3))bt.disabled=true;root.append(bt)});
  if(picking)root.append(h('div',{class:'pickbar'},h('span',{},`${planNow().ids.length} of 3 picked`),h('button',{class:'btn pri sm',onclick:()=>{picking=false;home()}},'Done')));
  root.append(h('a',{class:'part',href:'#/rp/'+COURSE.module.id+'/s1'},h('span',{class:'dot '+(COURSE.module.segments[0].rp.every(rpDone)?'done':'')}),h('span',{class:'n'}),h('span',{class:'tt'},'Random practice: 2 problems')));
  root.append(h('p',{class:'small muted',style:'margin-top:28px'},'Progress is saved in this browser only. ',h('button',{class:'btn sm',onclick:()=>{if(confirm('Clear all progress?')){mem={q:{},lang:mem.lang,v:MEM_V};save();try{Object.keys(localStorage).filter(k=>k.startsWith('dsa-flash-')).forEach(k=>localStorage.removeItem(k))}catch(e){}home()}}},'Reset progress')));
  if(!picking)animateHome(true)}

/* Module page: the module's segments, each with its random practice pair, and the module's own 4 at the end. */
const rpDone=p=>!!(mem.rp&&mem.rp[p.u]&&mem.rp[p.u].t);
function rpItem(p,i){mem.rp=mem.rp||{};const st=mem.rp[p.u]=mem.rp[p.u]||{};
  const ta=h('textarea',{rows:'2',placeholder:'Notes (optional): your approach, where you got stuck, what to look at again.'});ta.value=st.a||'';
  const cb=h('input',{type:'checkbox'}),rv=h('input',{type:'checkbox'});cb.checked=!!st.t;rv.checked=!!st.r;
  const hint=h('span',{class:'small muted'}),after=h('div',{class:'small rpafter'});
  const upd=()=>{
    after.innerHTML='';if(cb.checked)after.append('After your try: ',h('a',{href:p.after.u,target:'_blank',rel:'noopener'},p.after.t+' ↗'))};
  ta.oninput=()=>{st.a=ta.value;save();upd()};
  cb.onchange=()=>{st.t=cb.checked?1:0;save();upd();window.__rpCount&&window.__rpCount()};rv.onchange=()=>{st.r=rv.checked?1:0;save()};
  upd();
  return h('div',{class:'rp'},h('div',{class:'small muted'},`Problem ${i} · ${p.d} · 25 min`),h('a',{href:p.u,target:'_blank',rel:'noopener',class:'rpt'},p.t+' ↗'),
    ta,h('div',{class:'ticks'},h('label',{class:'tried'},cb,'I tried it'),h('label',{class:'tried'},rv,'Revisit'),hint),after)}
const RPINTRO=[
  'An interview does not tell you which topic a problem is from. So after each segment you get 2 problems from well-known interview lists, and 4 more at the end of the module.',
  'A problem may need something you have not studied yet. That is part of the practice: start from what you know, and a slow solution is a fair start.',
  'Set a 25-minute timer and think through your approach before you look anything up. Finishing the code is not required: tick I tried it once you have given it a real go. Best on a laptop.'];
const rpSets=M=>[...M.segments.map(s=>({key:'s'+s.n,name:'After Segment '+s.n,list:s.rp,open:s.built,lock:'Opens with Segment '+s.n+'.'})),
  {key:'end',name:'End of '+M.title+': timed round',list:M.end,open:M.segments.every(s=>s.built),lock:'Opens after Segment '+M.segments.length+'.'}];
function rpButton(M,set){const n=set.list.filter(rpDone).length;
  if(!set.open)return h('div',{class:'row',style:'margin-top:10px'},h('button',{class:'btn',disabled:'1'},'Random practice'),h('span',{class:'small muted'},set.lock));
  return h('div',{class:'row',style:'margin-top:10px'},h('a',{class:'btn',href:`#/rp/${M.id}/${set.key}`,style:'text-decoration:none'},(n?'Go to':'Start')+' random practice'),h('span',{class:'small muted'},`${n} of ${set.list.length} tried`))}
function rpPage(mid,key){const M=COURSE.module;const set=rpSets(M).find(x=>x.key===key);if(!set||!set.open||mid!=M.id){location.hash='#/m/'+M.id;return}
  root.innerHTML='';root.append(topBar('← '+M.title,'#/m/'+M.id));
  root.append(h('div',{class:'crumb'},M.title+' · '+set.name),h('h2',{},'Random practice'));
  const anyTried=rpSets(M).some(x=>x.list.some(rpDone));
  const how=h('details',{class:'card rphow'},h('summary',{},'How random practice works'),...RPINTRO.map(t=>h('p',{},t)));if(!anyTried)how.open=true;
  const cnt=h('p',{class:'small muted'});const cc=()=>{cnt.textContent=`${set.list.filter(rpDone).length} of ${set.list.length} tried`};cc();window.__rpCount=cc;
  const box=h('div',{class:'card'});set.list.forEach((p,k)=>box.append(rpItem(p,k+1)));
  root.append(how,cnt,box,h('div',{class:'ft'},h('span'),h('a',{class:'btn pri',href:'#/m/'+M.id,style:'text-decoration:none'},'Back to '+M.title)));window.scrollTo(0,0)}
function modulePage(){const M=COURSE.module;window.__rpCount=null;
  root.innerHTML='';root.append(topBar('← All modules','#/'));
  root.append(h('h1',{},M.title),h('p',{class:'muted'},M.sub));
  const nxt=P.find(p=>prog(p)!==2&&!(p.tag&&/^(advanced|optional)/.test(p.tag)));const done=P.filter(p=>prog(p)===2).length;
  const row=h('div',{class:'row'});if(nxt)row.append(h('a',{class:'btn pri',href:'#/p/'+nxt.id,style:'text-decoration:none'},done?'Continue: '+nxt.id+' '+nxt.title:'Start with '+nxt.title));
  const miss=allItems().filter(i=>mem.q[i.id]==='miss').length;if(miss)row.append(h('a',{class:'btn',href:'#/revise',style:'text-decoration:none'},`Revise ${miss} missed`));
  root.append(row);if(planNow().ids.length)root.append(planCard(modulePage));const sets=rpSets(M);
  M.segments.forEach((s,k)=>{const c=h('div',{class:'card seg'});
    c.append(h('div',{class:'small muted'},'Segment '+s.n),h('h3',{},s.title),h('p',{class:'small muted'},s.topics));
    if(s.built)c.append(h('div',{class:'bar',style:'margin:8px 0'},h('i',{style:`width:${done/P.length*100}%`})),
      h('div',{class:'row'},h('a',{class:'btn pri',href:'#/s/'+s.n,style:'text-decoration:none'},'Open segment'),h('span',{class:'small muted'},`${done} of ${P.length} parts finished`)));
    else c.append(h('span',{class:'tag'},'Coming soon'));
    c.append(rpButton(M,sets[k]));root.append(c)});
  const e=sets[sets.length-1];
  root.append(h('div',{class:'card seg'},h('div',{class:'small muted'},'End of '+M.title),h('h3',{},'Timed round'),h('p',{class:'small muted'},'4 problems, 25 minutes each.'),rpButton(M,e)));
  root.append(h('p',{class:'small muted',style:'margin-top:28px'},'Progress is saved in this browser only.'));window.scrollTo(0,0);animateHome(false)}
function modulesPage(){root.innerHTML='';root.append(topBar('DSA course','#/'));
  root.append(h('h1',{},COURSE.title),h('p',{class:'muted'},'Pick a module.'));
  COURSE.modules.forEach(m=>{const inner=[h('div',{class:'small muted'},m.title),h('h3',{},m.sub)];
    root.append(m.built?h('a',{class:'card seg mod',href:'#/m/'+m.id},...inner,h('span',{class:'small'},'Open →')):h('div',{class:'card seg mod off'},...inner,h('span',{class:'tag'},'Coming soon')))});
  root.append(h('p',{class:'small muted',style:'margin-top:28px'},'Progress is saved in this browser only.'));window.scrollTo(0,0)}

const LN={py:'Python',java:'Java',cpp:'C++'};
const setLang=l=>{mem.lang=l;save();window.dispatchEvent(new Event('langchange'))};
function langBar(){const w=h('div',{class:'langbar'},h('span',{class:'small muted'},'Code in'));Object.keys(LN).forEach(l=>w.append(h('button',{'data-l':l,onclick:()=>setLang(l)},LN[l])));
  const d=()=>[...w.querySelectorAll('button')].forEach(b=>b.classList.toggle('on',b.dataset.l===curLang()));d();onLang(w,d);return w}
function copyText(text,btn,ta){const ok=()=>{btn.textContent='Copied';setTimeout(()=>btn.textContent='Copy prompt',1800)};
  const fb=()=>{try{ta.style.display='block';ta.select();document.execCommand('copy');ok()}catch(e){btn.textContent='Select the text and copy'}};
  try{navigator.clipboard.writeText(text).then(ok,fb)}catch(e){fb()}}
function markStep(pid,sid){mem.sd=mem.sd||{};if(!mem.sd[pid+':'+sid]){mem.sd[pid+':'+sid]=1;save();window.__refreshTabs&&window.__refreshTabs()}}
function renderBlock(b,box,p,ctx){
  if(b.k==='card')box.append(h('div',{class:'card'},h('h3',{},b.h),b.p.map(t=>h('p',{html:t}))));
  else if(b.k==='prose')box.append(h('div',{class:'prose'},b.h?h('h3',{},b.h):null,b.p.map(t=>h('p',{html:t}))));
  else if(b.k==='think'){const a=h('div',{class:'msg info',style:'display:none',html:b.a}),btn=h('button',{class:'btn sm'},'Show answer');btn.onclick=()=>{a.style.display='block';btn.style.display='none'};box.append(h('div',{class:'think'},h('div',{class:'qh'},'Pause and think'),h('p',{html:b.q}),btn,a))}
  else if(b.k==='code'){const wrap=h('div',{class:'codebox'}),pre=h('pre',{}),tabs=h('div',{class:'tabs'});
    if(b.langs){const draw=()=>{const l=mem.lang&&b.langs[mem.lang]?mem.lang:'py';pre.textContent=b.langs[l];[...tabs.children].forEach(x=>x.classList.toggle('on',x.dataset.l===l))};
      Object.keys(b.langs).forEach(l=>tabs.append(h('button',{'data-l':l,onclick:()=>setLang(l)},LN[l])));
      window.addEventListener('langchange',draw);wrap.append(tabs,pre);draw()}else wrap.append(pre.cloneNode(false)).firstChild.textContent=b.c;
    if(b.cap)wrap.append(h('p',{class:'small muted'},b.cap));box.append(wrap)}
  else if(b.k==='prompt'){const cur=()=>b.by?b.by[mem.lang&&b.by[mem.lang]?mem.lang:'py']:b.text;const ta=h('textarea',{class:'copybox',readonly:'1',style:'display:none'});ta.value=cur();if(b.by)window.addEventListener('langchange',()=>{ta.value=cur()});const cb=h('button',{class:'btn sm'},'Copy prompt');cb.onclick=()=>copyText(cur(),cb,ta);
    const tg=h('button',{class:'btn ghost sm',onclick:()=>{ta.style.display=ta.style.display==='none'?'block':'none'}},'Show prompt');
    box.append(h('div',{class:'card soft'},h('h3',{},b.h),h('p',{html:b.blurb}),h('div',{class:'row'},cb,tg),ta))}
  else if(b.k==='table')box.append(h('div',{style:'overflow-x:auto'},h('table',{class:b.plain?'tbl wrap':'tbl lang'},h('tr',{},b.head.map(x=>h('th',{},x))),b.rows.map(r=>h('tr',{},r.map((c,i)=>h('td',{},i&&!b.plain?h('code',{},c):c))))),b.note?h('p',{class:'small muted'},b.note):null));
  else if(b.k==='langtable'){const wrap=h('div',{}),tabs=h('div',{class:'tabs'}),tb=h('div',{style:'overflow-x:auto'}),idx={py:1,java:2,cpp:3};
    const draw=()=>{const l=mem.lang&&idx[mem.lang]?mem.lang:'py';[...tabs.children].forEach(x=>x.classList.toggle('on',x.dataset.l===l));tb.innerHTML='';
      tb.append(h('table',{class:'tbl lang'},h('tr',{},h('th',{},'Task'),h('th',{},LN[l])),b.rows.map(r=>h('tr',{},h('td',{},r[0]),h('td',{},h('code',{},r[idx[l]]))))))};
    Object.keys(idx).forEach(l=>tabs.append(h('button',{'data-l':l,onclick:()=>setLang(l)},LN[l])));
    window.addEventListener('langchange',draw);wrap.append(tabs,tb);if(b.note)wrap.append(h('p',{class:'small muted'},b.note));box.append(wrap);draw()}
  else if(b.k==='sig')box.append(h('div',{class:'card sig'},h('span',{class:'sigtag'},'Signals'),h('h3',{},b.h),b.p.map(t=>h('p',{html:t}))));
  else if(b.k==='soft')box.append(h('div',{class:'card soft'},h('h3',{},b.h),b.p.map(t=>h('p',{html:t}))));
  else if(b.k==='link')box.append(h('div',{class:'row',style:'margin:16px 0'},h('a',{class:'btn pri',href:b.href,style:'text-decoration:none'},b.label+' →')));
  else if(b.k==='next'){const bt=h('button',{class:'btn pri',onclick:()=>{if(ctx&&ctx.reached)ctx.reached();window.__goStep(b.goto)}},b.label+' →');const tl=b.goto==='quiz'&&p.steps&&blocksOf(p).find(x=>x.k==='link'&&/^#\/p\/.*\.1$/.test(x.href)&&byId[x.href.slice(4)]&&byId[x.href.slice(4)].kind==='try');box.append(h('div',{class:'row',style:'margin:16px 0'},bt,tl?h('a',{class:'btn',href:tl.href,style:'text-decoration:none'},tl.label+' →'):null));
    if(ctx&&ctx.reached&&'IntersectionObserver' in window){const ob=new IntersectionObserver(es=>{if(es.some(e=>e.isIntersecting)){ctx.reached();ob.disconnect()}});setTimeout(()=>ob.observe(bt),400)}}
  else if(b.k==='read')box.append(h('div',{class:'card read'},h('h3',{},'Read'),b.links.map(l=>h('a',{href:l.u,target:'_blank',rel:'noopener'},l.t+' ↗'))));
  else if(b.k==='prac'){mem.tried=mem.tried||{};
    const rows=b.links.map(l=>{const cb=h('input',{type:'checkbox'});cb.checked=!!mem.tried[l.u];cb.onchange=()=>{mem.tried[l.u]=cb.checked?1:0;save();if(cb.checked&&ctx&&ctx.done)ctx.done()};
      mem.revisit=mem.revisit||{};const rv=h('input',{type:'checkbox'});rv.checked=!!mem.revisit[l.u];rv.onchange=()=>{mem.revisit[l.u]=rv.checked?1:0;save()};
      return h('div',{class:'pracrow'},h('a',{href:l.u,target:'_blank',rel:'noopener'},h('span',{class:'tier'},l.tier),l.t+' ↗'),h('div',{class:'ticks'},h('label',{class:'tried'},cb,'I tried it'),h('label',{class:'tried'},rv,'Revisit')))});
    box.append(h('div',{class:'card prac'},h('h3',{},'Practice'),h('p',{class:'small muted'},'Opens on GeeksforGeeks or LeetCode. Come back here and tick it when you are done.'),rows))}
  else if(b.k==='board')B[b.name](box,b.cfg,ctx);
  else if(b.k==='quiz'){const card=h('div',{class:'card'},h('h3',{},'Check what you picked up'));const total=b.items.length;const sc=h('p',{class:'small muted'});
    const upd=()=>{const a=b.items.filter(i=>mem.q[i.id]).length,o=b.items.filter(i=>mem.q[i.id]==='ok').length;sc.textContent=`${a} of ${total} answered, ${o} correct on the first try`};
    card.append(sc);b.items.forEach(it=>renderQuiz(it,card,()=>{upd();nav();if(ctx&&b.items.every(i=>mem.q[i.id]))ctx.done()}));upd();box.append(card)}}

let nav=()=>{};
function partView(id){
  const p=byId[id];if(!p){location.hash='#/s/1';return}
  if(COURSE.flow&&COURSE.flow.includes(id)&&p.steps)return partViewFlow(id);
  root.innerHTML='';root.append(topBar());
  root.append(h('div',{class:'crumb'},p.topic===9?'Checkpoint':`Topic ${p.topic}: ${COURSE.topics[p.topic]}`),h('h2',{},(/^S\./.test(p.id)?'':p.id+' ')+p.title),h('div',{class:'obj'},h('b',{},'Objective'),p.obj),p.kind==='try'||p.kind==='recap'?'':langBar());
  const box=h('div');
  if(p.steps){const tabs=h('div',{class:'steps'}),pb=h('div',{class:'bar',style:'margin-bottom:12px'},h('i',{}));
    const label=(s)=>(mem.sd&&mem.sd[p.id+':'+s.id]?'✓ ':'')+s.label;
    const refresh=()=>{[...tabs.children].forEach((x,k)=>x.textContent=label(p.steps[k]));pb.firstChild.style.width=p.steps.filter(s=>mem.sd&&mem.sd[p.id+':'+s.id]).length/p.steps.length*100+'%'};
    window.__refreshTabs=refresh;
    const show=i=>{box.innerHTML='';[...tabs.children].forEach((x,k)=>x.classList.toggle('on',k===i));const s=p.steps[i];if(s.id==='quiz')box.append(h('p',{class:'small muted'},'Optional. These questions help you check yourself; the part counts as finished without them.'));
      s.blocks.forEach(b=>renderBlock(b,box,p,{done:()=>markStep(p.id,s.id),reached:(s.id==='learn'||s.id==='practice')?()=>markStep(p.id,s.id):null}));if(tabs.dataset.u)window.scrollTo(0,tabs.offsetTop-10);tabs.dataset.u='1'};
    p.steps.forEach((s,i)=>tabs.append(h('button',{onclick:()=>show(i)},s.label)));
    window.__goStep=id=>show(p.steps.findIndex(s=>s.id===id));root.append(tabs,pb,box);show(0);refresh()}
  else{root.append(box);p.blocks.forEach(b=>renderBlock(b,box,p,p.kind==='recap'?{done:()=>{mem.recap=mem.recap||{};mem.recap[p.id]=1;save();nav()}}:undefined))}
  const i=P.indexOf(p),ft=h('div',{class:'ft'});
  nav=()=>{ft.innerHTML='';if(i>0)ft.append(h('a',{class:'btn',href:'#/p/'+P[i-1].id,style:'text-decoration:none'},'← '+P[i-1].title));else ft.append(h('span'));
    ft.append(i<P.length-1?h('a',{class:'btn '+(prog(p)===2?'pri':''),href:'#/p/'+P[i+1].id,style:'text-decoration:none'},P[i+1].title+' →'):h('a',{class:'btn pri',href:'#/s/1',style:'text-decoration:none'},'Back to Segment 1'))};
  nav();root.append(ft);window.scrollTo(0,0)}

function revise(){
  root.innerHTML='';root.append(topBar(),h('h2',{},'Revise missed items'),h('p',{class:'muted small'},'Answer correctly to clear an item from this list.'));
  const miss=allItems().filter(i=>mem.q[i.id]==='miss');
  if(!miss.length){root.append(h('div',{class:'card'},'Nothing to revise. Nice.'));return}
  const card=h('div',{class:'card'});root.append(card);miss.forEach(it=>renderQuiz(it,card,null,{revise:true}));
  root.append(h('div',{class:'ft'},h('span'),h('a',{class:'btn pri',href:'#/s/1',style:'text-decoration:none'},'Done')))}

function route(){checkWins();const H=location.hash;let m;if(H!=='#/s/1')picking=false;if(H==='#/wins')return winsPreview();if((m=H.match(/^#\/p\/(.+)$/)))partView(decodeURIComponent(m[1]));else if(H==='#/revise')revise();else if(H==='#/s/1')home();else if((m=H.match(/^#\/m\/(\d+)$/)))modulePage(+m[1]);else if((m=H.match(/^#\/rp\/(\d+)\/(\w+)$/)))rpPage(+m[1],m[2]);else modulesPage()}
window.addEventListener('hashchange',route);route();
