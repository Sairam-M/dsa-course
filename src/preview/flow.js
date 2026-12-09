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
  const show=i=>{cur=i;box.innerHTML='';[...tabs.children].forEach((x,k)=>{x.classList.toggle('on',k===i);x.setAttribute('aria-selected',String(k===i))});const s=p.steps[i];document.body.classList.toggle('flowing',s.id==='learn');
    const ctx={done:()=>markStep(p.id,s.id),reached:(s.id==='learn'||s.id==='practice')?()=>markStep(p.id,s.id):null};
    if(hasCode(s))box.append(langBar());
    if(s.id==='learn')learnFlow(p,s,box,ctx);
    else{if(s.id==='quiz')box.append(h('p',{class:'small muted'},'Optional. These questions help you check yourself; the part counts as finished without them.'));s.blocks.forEach(b=>renderBlock(b,box,p,ctx))}
    if(tabs.dataset.u)window.scrollTo(0,0);tabs.dataset.u='1'};
  p.steps.forEach((s,i)=>tabs.append(h('button',{role:'tab',onclick:()=>show(i)},h('span',{class:'tk'},'✓'),s.label)));
  window.__goStep=sid=>show(p.steps.findIndex(s=>s.id===sid));
  root.append(tabs,box);show(0);refresh();
  const i=P.indexOf(p),ft=h('div',{class:'ft'});
  nav=()=>{ft.innerHTML='';if(i>0)ft.append(h('a',{class:'btn',href:'#/p/'+P[i-1].id,style:'text-decoration:none'},'← '+P[i-1].title));else ft.append(h('span'));
    ft.append(h('a',{class:'btn '+(prog(p)===2?'pri':''),href:'#/p/'+P[i+1].id,style:'text-decoration:none'},P[i+1].title+' →'))};
  nav();root.append(ft);window.scrollTo(0,0)}

function learnFlow(p,s,box,ctx){
  const scr=flowScreens(s.blocks),nx=s.blocks.find(b=>b.k==='next');
  mem.flow=mem.flow||{};let at=Math.min(mem.flow[p.id]||0,scr.length-1);
  const dots=h('div',{class:'fdots','aria-hidden':'true'},scr.map(()=>h('i'))),cnt=h('span',{class:'small muted'});
  const stage=h('div',{class:'fstage'});
  const back=h('button',{class:'btn'},'Back'),go=h('button',{class:'btn pri fgo'});
  const bar=h('div',{class:'fnext'},h('div',{class:'fbin'},back,go));
  const draw=dir=>{stage.innerHTML='';const pane=h('div',{class:'fpane'+(dir?' in'+dir:'')});scr[at].forEach(b=>renderBlock(b,pane,p,ctx));stage.append(pane);
    [...dots.children].forEach((d,k)=>{d.className=k<at?'past':k===at?'now':''});cnt.textContent=`${at+1} of ${scr.length}`;
    back.style.visibility=at?'visible':'hidden';const last=at===scr.length-1;go.textContent=last?(nx?nx.label:'Done')+' →':'Continue';
    if(last&&ctx.reached)ctx.reached();mem.flow[p.id]=at;save()};
  back.onclick=()=>{if(at>0){at--;draw('L');window.scrollTo(0,0)}};
  go.onclick=()=>{if(at<scr.length-1){at++;draw('R');window.scrollTo(0,0)}else if(nx)window.__goStep(nx.goto)};
  box.append(h('div',{class:'fprog'},dots,cnt),stage,bar);draw('')}
window.addEventListener('hashchange',()=>document.body.classList.remove('flowing'));
