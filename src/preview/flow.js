/* Preview only (docs/preview/): a part page with a slim header and Learn shown one card at a time. */
const FLOW_TEXT=new Set(['card','prose','soft','sig','think']);
function flowScreens(blocks){const out=[];blocks.forEach(b=>{if(b.k==='next')return;if(FLOW_TEXT.has(b.k)||!out.length)out.push([b]);else out[out.length-1].push(b)});return out}
const hasCode=s=>/"(java|cpp)"/.test(JSON.stringify(s.blocks));
function themeBtn(){return h('button',{class:'icon','aria-label':'Light or dark',title:'Light or dark',html:'<svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="8.5" fill="none" stroke="currentColor" stroke-width="2"/><path d="M12 3.5a8.5 8.5 0 0 1 0 17z" fill="currentColor"/></svg>',onclick:()=>{const d=document.documentElement;const dark=d.dataset.theme?d.dataset.theme==='dark':matchMedia('(prefers-color-scheme: dark)').matches;d.dataset.theme=dark?'light':'dark'}})}
function partViewFlow(id){
  const p=byId[id];root.innerHTML='';
  const goal=h('div',{class:'obj fgoal',hidden:''},h('b',{},'Goal'),p.obj);
  const gb=h('button',{class:'icon wide','aria-expanded':'false',title:'The goal of this part'},'Goal');
  gb.onclick=()=>{goal.hidden=!goal.hidden;gb.setAttribute('aria-expanded',String(!goal.hidden));gb.classList.toggle('on',!goal.hidden)};
  root.append(h('div',{class:'fhead'},h('a',{href:'#/s/1',class:'fback','aria-label':'Back to Segment 1'},'←'),h('div',{class:'ftitle'},h('span',{class:'fnum'},p.id),h('h2',{},p.title)),gb,themeBtn()),goal);
  const tabs=h('div',{class:'ftabs',role:'tablist'}),box=h('div');
  const sdone=s=>mem.sd&&mem.sd[p.id+':'+s.id];
  const refresh=()=>[...tabs.children].forEach((x,k)=>x.classList.toggle('done',!!sdone(p.steps[k])));
  window.__refreshTabs=refresh;
  let cur=-1;
  const show=i=>{cur=i;box.innerHTML='';[...tabs.children].forEach((x,k)=>{x.classList.toggle('on',k===i);x.setAttribute('aria-selected',String(k===i))});const s=p.steps[i];document.body.classList.toggle('flowing',s.id==='learn'||s.id==='quiz');
    const ctx={done:()=>markStep(p.id,s.id),reached:(s.id==='learn'||s.id==='practice')?()=>markStep(p.id,s.id):null};
    if(hasCode(s))box.append(langBar());
    if(s.id==='learn')learnFlow(p,s,box,ctx);
    else if(s.id==='quiz'&&s.blocks.some(b=>b.k==='quiz')){box.append(h('p',{class:'small muted fopt'},'Optional: the part counts as finished without it.'));quizFlow(p,s,box,ctx)}
    else s.blocks.forEach(b=>renderBlock(b,box,p,ctx))
    if(tabs.dataset.u)window.scrollTo(0,0);tabs.dataset.u='1'};
  p.steps.forEach((s,i)=>tabs.append(h('button',{role:'tab',onclick:()=>show(i)},h('span',{class:'tk'},'✓'),s.label)));
  window.__goStep=sid=>show(p.steps.findIndex(s=>s.id===sid));
  root.append(tabs,box);show(0);refresh();
  const i=P.indexOf(p),ft=h('div',{class:'ft'});
  nav=()=>{ft.innerHTML='';if(i>0)ft.append(h('a',{class:'btn',href:'#/p/'+P[i-1].id,style:'text-decoration:none'},'← '+P[i-1].title));else ft.append(h('span'));
    ft.append(h('a',{class:'btn '+(prog(p)===2?'pri':''),href:'#/p/'+P[i+1].id,style:'text-decoration:none'},P[i+1].title+' →'))};
  nav();root.append(ft);window.scrollTo(0,0)}

/* A deck of screens shown one at a time. sc[k] = {render(pane), gate: null or {msg, met(pane)->bool, watch}}. */
function cardFlow(key,sc,box,last,lab){
  mem.flow=mem.flow||{};mem.flowok=mem.flowok||{};let at=Math.min(mem.flow[key]||0,sc.length-1);
  const dots=h('div',{class:'fdots','aria-hidden':'true'},sc.map(()=>h('i'))),cnt=h('span',{class:'small muted'});
  const stage=h('div',{class:'fstage'});
  const back=h('button',{class:'btn'},'Back'),go=h('button',{class:'btn pri fgo'});
  const why=h('span',{class:'fwhy small'}),skip=h('button',{class:'fskip small'},'Skip for now');
  const bar=h('div',{class:'fnext'},h('div',{class:'fgate'},why,skip),h('div',{class:'fbin'},back,go));
  let ob=null;
  const gateOn=()=>{const g=sc[at].gate,ok=!g||mem.flowok[key+':'+at];go.disabled=!ok;bar.classList.toggle('gated',!ok);if(!ok)why.innerHTML=g.msg};
  const unlock=()=>{mem.flowok[key+':'+at]=1;save();gateOn()};
  const draw=dir=>{if(ob){ob.disconnect();ob=null}stage.innerHTML='';const pane=h('div',{class:'fpane'+(dir?' in'+dir:'')});sc[at].render(pane);stage.append(pane);
    [...dots.children].forEach((d,k)=>{d.className=k<at?'past':k===at?'now':''});cnt.textContent=lab?lab(at):`${at+1} of ${sc.length}`;
    back.style.visibility=at?'visible':'hidden';const isLast=at===sc.length-1;go.textContent=isLast?last.label:'Continue';
    const g=sc[at].gate;if(g&&!mem.flowok[key+':'+at]){const chk=()=>{if(g.met(pane))unlock()};ob=new MutationObserver(chk);ob.observe(pane,{subtree:true,childList:true,attributes:true,attributeFilter:['class']});}
    gateOn();if(isLast&&last.reached)last.reached();mem.flow[key]=at;save()};
  skip.onclick=unlock;
  back.onclick=()=>{if(at>0){at--;draw('L');window.scrollTo(0,0)}};
  go.onclick=()=>{if(go.disabled)return;if(at<sc.length-1){at++;draw('R');window.scrollTo(0,0)}else last.go()};
  box.append(h('div',{class:'fprog'},dots,cnt),stage,bar);draw('')}

function learnFlow(p,s,box,ctx){
  const nx=s.blocks.find(b=>b.k==='next');
  const sc=flowScreens(s.blocks).map(bl=>{const gb=bl.find(b=>b.k==='board'&&b.cfg&&b.cfg.goal);
    return {render:pane=>bl.forEach(b=>renderBlock(b,pane,p,ctx)),gate:gb?{msg:gb.cfg.goal.replace(/<[^>]+>/g,''),met:pane=>!!pane.querySelector('.coach.good')}:null}});
  cardFlow(p.id,sc,box,{label:(nx?nx.label:'Done')+' →',reached:ctx.reached,go:()=>nx&&window.__goStep(nx.goto)})}

function quizFlow(p,s,box,ctx){
  const qb=s.blocks.find(b=>b.k==='quiz'),rest=s.blocks.filter(b=>b!==qb),its=qb.items,n=its.length;
  const tl=blocksOf(p).find(x=>x.k==='link'&&/^#\/p\/.*\.1$/.test(x.href));
  const sc=its.map((it,k)=>({render:pane=>{const c=h('div',{class:'card fq'});renderQuiz(it,c,()=>{if(its.every(i=>mem.q[i.id]))ctx.done();nav()});pane.append(c)},
    gate:{msg:'Pick an answer to go on.',met:()=>!!mem.q[it.id]}}));
  sc.push({render:pane=>{const a=its.filter(i=>mem.q[i.id]).length,o=its.filter(i=>mem.q[i.id]==='ok').length;
    pane.append(h('div',{class:'card'},h('h3',{},a===n?'Quiz done':'End of the quiz'),h('p',{},a?`${o} of ${n} right on the first try.`:'You skipped every question. They stay here for later.'),
      its.some(i=>mem.q[i.id]==='miss')?h('p',{class:'small muted'},'Missed questions go to your revision list on the segment page.'):null));
    rest.forEach(b=>renderBlock(b,pane,p,ctx))},gate:null});
  const i=P.indexOf(p),np=P[i+1];
  cardFlow(p.id+':quiz',sc,box,tl?{label:tl.label+' →',go:()=>{location.hash=tl.href}}:{label:np.title+' →',go:()=>{location.hash='#/p/'+np.id}},k=>k<n?`Question ${k+1} of ${n}`:'Done')}
window.addEventListener('hashchange',()=>document.body.classList.remove('flowing'));
