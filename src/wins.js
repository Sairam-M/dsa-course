/* Celebrations and today's plan (Sairam, 9 Dec). Three tiers, so a big moment feels bigger than a small one:
   part finished = a small pill at the bottom with a sparkle (no popup), and its dot pops on the segment page;
   segment checkpoint finished = a small card with a light confetti burst, the stats and the next step;
   random practice set or module finished = a badge.
   Today's plan: up to 3 parts, each struck off with a sparkle when finished; all done = a small "day done" moment.
   Each moment fires once (mem.won). Everything stays in this browser. Reduced motion: no movement, same content. */
const RM=()=>{try{return matchMedia('(prefers-reduced-motion: reduce)').matches}catch(e){return false}};
const todayKey=()=>{const d=new Date();return d.getFullYear()+'-'+(d.getMonth()+1)+'-'+d.getDate()};
const segDone=s=>s.n===1&&!!byId['S.q']&&prog(byId['S.q'])===2;
function winState(){const M=COURSE.module;
  return {parts:P.filter(p=>prog(p)===2).map(p=>p.id),
    sets:rpSets(M).filter(s=>s.open&&s.list.length&&s.list.every(rpDone)).map(s=>s.key),
    segs:M.segments.filter(s=>s.built&&segDone(s)).map(s=>'s'+s.n),
    mod:M.segments.every(s=>s.built&&segDone(s))&&M.end.every(rpDone)?['m'+M.id]:[]}}
let winsBusy=false;
function checkWins(){if(winsBusy)return;winsBusy=true;try{
  const st=winState(),seed=!mem.won;const W=mem.won=mem.won||{parts:[],sets:[],segs:[],mod:[],fresh:[]};
  const nw={};['parts','sets','segs','mod'].forEach(k=>{nw[k]=st[k].filter(x=>!W[k].includes(x));W[k]=W[k].concat(nw[k])});
  if(!seed){W.fresh=(W.fresh||[]).concat(nw.parts);
    if(nw.mod.length)badge('mod');else if(nw.sets.length)badge('set',nw.sets[0]);else if(nw.segs.length)segCard();
    else if(nw.parts.length)partPill(nw.parts[nw.parts.length-1])}
  rawSave()}finally{winsBusy=false}}
function rawSave(){if(!memLocked)try{localStorage.setItem(KEY,JSON.stringify(mem))}catch(e){}}

/* Sparkles: small four-point stars that fly out of an element and fade. Fixed layer, so nothing scrolls. */
function sparkle(el,n,far){if(RM()||!el||!el.getBoundingClientRect)return;const r=el.getBoundingClientRect();if(!r.width)return;
  const cx=r.left+r.width/2,cy=r.top+r.height/2;n=n||8;far=far||28;
  for(let i=0;i<n;i++){const a=i/n*Math.PI*2+Math.random()*.5,d=far*(.7+Math.random()*.6);
    const s=h('i',{class:'spark',style:`left:${cx-5}px;top:${cy-5}px;--dx:${Math.cos(a)*d}px;--dy:${Math.sin(a)*d}px;animation-delay:${Math.random()*80}ms`});
    document.body.append(s);setTimeout(()=>s.remove(),900)}}
/* Confetti: a burst from a point, in the theme colours. */
function confetti(x,y,n,far){if(RM())return;const cs=['var(--accent)','var(--ok)','var(--hi)','var(--fill)'];
  const lay=h('div',{class:'confetti','aria-hidden':'true'});
  for(let i=0;i<n;i++){const a=-Math.PI/2+(Math.random()-.5)*Math.PI*1.6,d=far*(.45+Math.random()*.7);
    lay.append(h('i',{style:`left:${x}px;top:${y}px;background:${cs[i%cs.length]};--x:${Math.cos(a)*d}px;--y:${Math.sin(a)*d+far*.55}px;--r:${(Math.random()-.5)*720}deg;--t:${1100+Math.random()*700}ms;--d:${Math.random()*120}ms;${i%3?'':'border-radius:50%;width:7px;height:7px;'}`}))}
  document.body.append(lay);setTimeout(()=>lay.remove(),2200)}

/* Tier 1: part finished. A pill slides up, no popup, gone in about 3 seconds. */
let pillT=null;
function partPill(id){const p=byId[id];if(!p)return;const pl=planNow(),inPlan=pl.ids.includes(id);
  const dn=pl.ids.filter(x=>byId[x]&&prog(byId[x])===2).length,day=inPlan&&dn===pl.ids.length;
  let t1=(/^S\./.test(p.id)?'':p.id+' ')+p.title,t0='Part finished',t2=null;
  if(day){t0='Today\'s plan done';t2=`All ${pl.ids.length} of your parts for today are finished.`}
  else if(inPlan)t2=`Today's plan: ${dn} of ${pl.ids.length} done`;
  showPill(t0,t1,t2,day)}
function showPill(t0,t1,t2,big){document.querySelectorAll('.winpill').forEach(x=>x.remove());clearTimeout(pillT);
  const tk=h('span',{class:'tick','aria-hidden':'true'},big?'★':'✓');
  const pill=h('div',{class:'winpill'+(big?' big':''),role:'status'},tk,h('div',{class:'pt'},h('b',{},t0),h('span',{},t1),t2?h('span',{class:'pp'},t2):null));
  document.body.append(pill);requestAnimationFrame(()=>requestAnimationFrame(()=>{pill.classList.add('on');setTimeout(()=>sparkle(tk,big?12:8,big?40:26),180)}));
  pill.onclick=()=>pill.remove();pillT=setTimeout(()=>{pill.classList.remove('on');setTimeout(()=>pill.remove(),300)},big?4200:3000)}

/* Shared shell for the card (tier 2) and the badge (tier 3). */
function winModal(cls,kids,primary){document.querySelectorAll('.winov').forEach(x=>x.remove());const last=document.activeElement;
  const card=h('div',{class:'wincard '+cls,role:'dialog','aria-modal':'true','aria-labelledby':'wint'},...kids);
  const ov=h('div',{class:'winov'},card);const close=()=>{ov.remove();document.removeEventListener('keydown',esc);last&&last.focus&&last.focus()};
  const esc=e=>{if(e.key==='Escape')close()};document.addEventListener('keydown',esc);
  ov.onclick=e=>{if(e.target===ov)close()};
  const row=h('div',{class:'winbtns'});if(primary)row.append(h('a',{class:'btn pri',href:primary.href,style:'text-decoration:none',onclick:close},primary.label));
  row.append(h('button',{class:'btn',onclick:close},primary?'Close':'Nice, close'));card.append(row);
  document.body.append(ov);(row.querySelector('a,button')).focus({preventScroll:true});return card}
const stat=(n,l)=>h('div',{class:'stat'},h('b',{},String(n)),h('span',{},l));

/* Tier 2: segment checkpoint finished. */
function segCard(){const M=COURSE.module,s=M.segments[0],q=byId['S.q']?items(byId['S.q']):[];
  const done=P.filter(p=>prog(p)===2).length,ok=q.filter(i=>mem.q[i.id]==='ok').length,tried=Object.values(mem.tried||{}).filter(Boolean).length;
  const ic=h('div',{class:'winic','aria-hidden':'true',html:'<svg viewBox="0 0 48 48" width="56" height="56"><circle cx="24" cy="24" r="22" style="fill:var(--ok)"/><path d="M14 25l7 7 14-15" fill="none" style="stroke:var(--bg)" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'});
  const card=winModal('wseg',[ic,h('div',{class:'small muted'},M.title+' · Segment '+s.n),h('h2',{id:'wint'},'Segment '+s.n+' done'),h('p',{class:'muted small'},s.title),
    h('div',{class:'stats'},stat(`${done}/${P.length}`,'parts finished'),stat(`${ok}/${q.length}`,'checkpoint right first try'),stat(tried,tried===1?'problem tried':'problems tried')),
    h('p',{class:'small'},'Next: 2 interview problems with no topic labels, 25 minutes each.')],
    {href:'#/rp/'+M.id+'/s1',label:'Start random practice →'});
  requestAnimationFrame(()=>{const r=ic.getBoundingClientRect();confetti(r.left+r.width/2,r.top+r.height/2,30,170)})}

/* Tier 3: random practice set or module finished. A badge with rays. */
const MEDAL=(lab)=>`<svg viewBox="0 0 120 150" width="112" height="140"><path d="M40 84 L26 146 L45 134 L56 150 L63 92Z" style="fill:var(--accent)"/><path d="M80 84 L94 146 L75 134 L64 150 L57 92Z" style="fill:var(--fill)"/><circle cx="60" cy="58" r="46" style="fill:var(--hi)"/><circle cx="60" cy="58" r="37" fill="none" stroke="rgba(0,0,0,.18)" stroke-width="2.5"/><text x="60" y="${lab.length>2?67:70}" text-anchor="middle" font-family="Bricolage Grotesque,Inter,sans-serif" font-weight="700" font-size="${lab.length>2?24:32}" fill="#1f2328">${lab}</text></svg>`;
function badge(kind,key){const M=COURSE.module;let lab,t,sub,line,pr;
  if(kind==='mod'){const sets=rpSets(M).filter(s=>s.list.every(rpDone)).length;lab='M'+M.id;t=M.title+' complete';sub=M.sub;
    line=h('div',{class:'stats'},stat(M.segments.length,'segments'),stat(sets,sets===1?'practice set':'practice sets'),stat(P.filter(p=>prog(p)===2).length,'parts finished'));pr={href:'#/',label:'All modules →'}}
  else{const set=rpSets(M).find(s=>s.key===key)||rpSets(M)[0];lab=key==='end'?'M'+M.id:'S'+key.slice(1);t=key==='end'?'Timed round done':'Practice set done';sub=M.title+' · '+set.name;
    line=h('p',{class:'small'},`You gave ${set.list.length===2?'both problems':'all '+set.list.length+' problems'} a real try. That is the interview skill: starting a problem nobody labelled for you.`);pr={href:'#/m/'+M.id,label:'Back to '+M.title+' →'}}
  const md=h('div',{class:'medal','aria-hidden':'true'},h('i',{class:'rays'}),h('div',{class:'md',html:MEDAL(lab)}));
  winModal('wbadge',[md,h('div',{class:'small muted'},sub),h('h2',{id:'wint'},t),line],pr);
  requestAnimationFrame(()=>{const r=md.getBoundingClientRect();confetti(r.left+r.width/2,r.top+r.height*.4,64,230);setTimeout(()=>sparkle(md,12,80),350)})}

/* Today's plan. mem.plan = {d: day, ids: up to 3 part ids, struck: ids already shown struck}. A new day drops the
   finished parts and keeps the unfinished ones. */
function planNow(){const t=todayKey();let pl=mem.plan;if(!pl)return{d:t,ids:[],struck:[]};pl.ids=pl.ids.filter(x=>byId[x]);pl.struck=pl.struck||[];
  if(pl.d!==t){pl={d:t,ids:pl.ids.filter(x=>byId[x]&&prog(byId[x])!==2),struck:[]};mem.plan=pl;rawSave()}return pl}
const setPlan=ids=>{mem.plan={d:todayKey(),ids:ids.slice(0,3),struck:(planNow().struck||[]).filter(x=>ids.includes(x))};rawSave()};
let picking=false;
const suggest3=()=>P.filter(p=>prog(p)!==2&&!(p.tag&&/^(advanced|optional)/.test(p.tag))).slice(0,3).map(p=>p.id);
/* The plan looks like no other block: a dated header, a 3-step meter and three numbered slots (empty ones dashed). */
function planCard(onPage){const pl=planNow(),card=h('section',{class:'plan','aria-label':'Today\'s plan'});const pick=()=>{picking=true;if(onPage===home)home();else location.hash='#/s/1'};
  const dn=pl.ids.filter(x=>prog(byId[x])===2).length,all=pl.ids.length&&dn===pl.ids.length;
  const dt=new Date().toLocaleDateString('en-GB',{weekday:'short',day:'numeric',month:'short'});
  const meter=h('div',{class:'pmeter','aria-label':`${dn} of ${pl.ids.length||3} done`});for(let k=0;k<3;k++)meter.append(h('i',{class:k<dn?'on':k<pl.ids.length?'set':''}));
  card.append(h('div',{class:'ph'},h('div',{},h('div',{class:'pday'},'Today · '+dt),h('h3',{},'My plan')),meter));
  const ul=h('ol',{class:'plist'});
  pl.ids.forEach(id=>{const p=byId[id];if(!p)return;const d=prog(p)===2,fresh=d&&!pl.struck.includes(id);
    ul.append(h('li',{class:'pitem'+(d?' done':'')+(fresh?' fresh':''),'data-id':id},h('span',{class:'pbox','aria-hidden':'true'},d?'✓':''),
      h('a',{href:'#/p/'+id,class:'ptt'},h('span',{class:'pin'},h('span',{class:'pn'},/^S\./.test(id)?'':id+' '),p.title)),
      d?null:h('button',{class:'px','aria-label':'Remove '+p.title+' from today\'s plan',onclick:()=>{setPlan(planNow().ids.filter(x=>x!==id));onPage()}},'×')))});
  if(!all)for(let k=pl.ids.length;k<3;k++)ul.append(h('li',{class:'pslot'},picking?h('span',{},k===pl.ids.length?'Tap a part below':''):h('button',{onclick:pick},'+ Add a part')));
  card.append(ul);
  if(all)card.append(h('div',{class:'dayd'+(pl.ids.some(x=>!pl.struck.includes(x))?' fresh':'')},h('b',{},'Day done.'),' You finished everything you planned. ',h('button',{class:'btn sm',onclick:()=>{setPlan([]);onPage()}},'Plan more')));
  else if(!pl.ids.length&&!picking)card.append(h('div',{class:'pfoot'},h('span',{},'Pick up to 3 parts to finish today.'),h('button',{class:'btn sm',onclick:()=>{setPlan(suggest3());onPage()}},'Suggest 3')));
  return card}
/* After the segment page draws: pop the dots of newly finished parts, strike newly finished plan items. */
function animateHome(dots){const W=mem.won||{},pl=planNow();
  const fresh=dots?(W.fresh||[]).slice():[];if(dots)W.fresh=[];
  const fr=[...document.querySelectorAll('.pitem.fresh')],dd=document.querySelector('.dayd.fresh');
  if(fresh.length||fr.length){pl.struck=pl.ids.filter(x=>prog(byId[x])===2);mem.plan=pl;rawSave()}
  if(RM()){fr.forEach(x=>x.classList.remove('fresh'));dd&&dd.classList.remove('fresh');return}
  setTimeout(()=>{fresh.forEach(id=>{const d=document.querySelector(`a.part[href="#/p/${CSS.escape(id)}"] .dot`);if(d){d.classList.add('pop');sparkle(d,7,20)}});
    fr.forEach((x,k)=>setTimeout(()=>{x.classList.add('go');setTimeout(()=>sparkle(x.querySelector('.pbox'),8,24),250)},k*350));
    if(dd)setTimeout(()=>{dd.classList.add('go');sparkle(dd,12,60)},fr.length*350+500)},250)}

/* Preview page for review (not linked): #/wins */
function winsPreview(){root.innerHTML='';root.append(topBar('← Segment 1','#/s/1'),h('h2',{},'Celebration preview'),h('p',{class:'small muted'},'Each button plays one moment with sample numbers. Nothing is saved.'));
  const b=(l,f)=>h('button',{class:'btn',onclick:f},l);
  root.append(h('div',{class:'card'},h('h3',{},'Tier 1: part finished'),h('div',{class:'row'},b('Part finished',()=>showPill('Part finished','3.1 When sorting is the first move',null)),
    b('Part in today\'s plan',()=>showPill('Part finished','3.2 Comparators','Today\'s plan: 2 of 3 done')),b('Today\'s plan done',()=>showPill('Today\'s plan done','4.1 Input formats and events','All 3 of your parts for today are finished.',true)))),
    h('div',{class:'card'},h('h3',{},'Tier 2: segment checkpoint'),b('Segment done',segCard)),
    h('div',{class:'card'},h('h3',{},'Tier 3: badges'),h('div',{class:'row'},b('Practice set done',()=>badge('set','s1')),b('Timed round done',()=>badge('set','end')),b('Module done',()=>badge('mod')))),
    h('p',{class:'small muted'},'Turn on "reduce motion" on your phone or computer to see the still versions.'));window.scrollTo(0,0)}
