/* Interactive boards. Each: B[name](el, cfg). Predict first, then reveal. */
function h(t,a,...c){const e=document.createElement(t);for(const k in (a||{})){const v=a[k];if(k==='class')e.className=v;else if(k.startsWith('on'))e.addEventListener(k.slice(2),v);else if(k==='html')e.innerHTML=v;else e.setAttribute(k,v)}
  c.flat(9).forEach(x=>{if(x==null||x===false)return;e.append(x.nodeType?x:document.createTextNode(String(x)))});return e}
const B={};
/* language: one remembered choice (mem.lang), used by every piece of code */
const curLang=()=>{try{return (typeof mem!=='undefined'&&mem.lang)||'py'}catch(e){return 'py'}};
const LT=c=>c&&typeof c==='object'&&!Array.isArray(c)?(c[curLang()]??c.py):c;
const onLang=(node,f)=>{const g=()=>{if(!node.isConnected){window.removeEventListener('langchange',g);return}f()};window.addEventListener('langchange',g)};
function ask(box,q,opts,ans,why,done){ // predict then reveal
  const wrap=h('div',{class:'ask'}),m=h('div');wrap.append(h('p',{html:q}));
  const list=h('div',{class:'opts'});
  opts.forEach(o=>{const b=h('button',{class:'opt'},String(o));b.onclick=()=>{
    list.querySelectorAll('button').forEach(x=>{x.disabled=true;if(x.textContent===String(ans))x.classList.add('ok')});
    if(String(o)!==String(ans))b.classList.add('bad');
    m.className='msg '+(String(o)===String(ans)?'ok':'bad');m.innerHTML=(String(o)===String(ans)?'Yes. ':'Not quite. ')+why;done&&done(String(o)===String(ans))};list.append(b)});
  wrap.append(list,m);box.append(wrap);return wrap}
const SUP='⁰¹²³⁴⁵⁶⁷⁸⁹';
const fmtC=n=>{if(n===Infinity)return 'astronomical';if(n<1e7)return fmt(n);const e=Math.floor(Math.log10(n)),m=n/Math.pow(10,e);return (m>=9.95?'1':(Math.round(m*10)/10).toString().replace(/\.0$/,''))+'×10'+String(m>=9.95?e+1:e).split('').map(d=>SUP[+d]).join('')};
const fmt=n=>n>=1e15?n.toExponential(1):n.toLocaleString('en-US',{maximumFractionDigits:0});
const cells=(arr,cls={},lab=false)=>h('div',{class:'cells'+(lab?' lab':'')},arr.map((v,i)=>h('div',{class:'cell '+(cls[i]||'')},v,lab?h('small',{},i):null)));

/* 1. growth lab */
B.growth=(el,cfg)=>{
  const Ns=[1,10,100,1000,100000,1000000];
  const fns=cfg.mode==='families'?[['log₂ N',n=>Math.log2(n)],['N',n=>n],['N log₂ N',n=>n*Math.log2(n)],['N²',n=>n*n],['2^N',n=>n>1000?Infinity:Math.pow(2,n)]]:cfg.mode==='bigO'?[['2N² + 10N + 100',n=>2*n*n+10*n+100],['N²',n=>n*n],['ratio',n=>(2*n*n+10*n+100)/(n*n)]]
    :[['log₂ N',n=>Math.log2(n)],['N',n=>n],['N log₂ N',n=>n*Math.log2(n)],['1000 N',n=>1000*n],['N²',n=>n*n],['2^N',n=>n>1000?Infinity:Math.pow(2,n)]];
  const tb=h('div');const draw=()=>{tb.innerHTML='';
    const t=h('table',{class:'tbl'},h('tr',{},h('th',{},'N'),fns.map(f=>h('th',{},f[0]))));
    Ns.forEach(n=>t.append(h('tr',{class:n===(cfg.mode==='families'?1000000:1000)?'hl':''},h('td',{},fmt(n)),fns.map(f=>{const v=f[1](n);return h('td',{},f[0]==='ratio'?v.toFixed(2):fmtC(v))}))));tb.append(t)};
  if(cfg.mode==='budget'){
    const box=h('div',{class:'board'},h('div',{class:'cap'},'Waiting time at 10⁸ steps per second'));el.append(box);
    const cls=[['log N',n=>Math.log2(n)],['N',n=>n],['N log N',n=>n*Math.log2(n)],['N²',n=>n*n],['2^N',n=>n>60?Infinity:Math.pow(2,n)]];
    const tm=t=>t===Infinity||t>3.2e8?'never finishes':t<1e-3?'instant':t<1?Math.round(t*1000)+' ms':t<60?t.toFixed(t<10?1:0)+' s':t<3600?Math.round(t/60)+' min':t<86400?(t/3600).toFixed(1)+' hours':t<3.15e7?Math.round(t/86400)+' days':Math.round(t/3.15e7)+' years';
    const out=h('div'),bt=h('div',{class:'row'});
    const show=n=>{out.innerHTML='';out.append(h('p',{html:`N = <b>${fmt(n)}</b>`}),h('table',{class:'tbl'},h('tr',{},h('th',{},'Class'),h('th',{},'Steps'),h('th',{},'Time')),cls.map(c=>{const v=c[1](n);return h('tr',{},h('td',{},c[0]),h('td',{},fmtC(v)),h('td',{},tm(v/1e8)))})))};
    if(cfg.noask){bt.append(...[10,1000,100000,1000000].map(n=>h('button',{class:'btn sm',onclick:()=>show(n)},'N = '+fmt(n))));box.append(h('p',{class:'small muted'},'Pick a size and see how long each class would take.'),bt,out);show(100000);return}
    ask(box,'N = 100,000 items and a computer doing 10⁸ steps per second. How long does an <code>N²</code> solution take?',['Instant','About 1 second','About 100 seconds','About 3 hours'],'About 100 seconds','N² = 10¹⁰ steps, and 10¹⁰ ÷ 10⁸ = 100 seconds. Try other sizes below.',()=>{bt.append(...[10,1000,100000,1000000].map(n=>h('button',{class:'btn sm',onclick:()=>show(n)},'N = '+fmt(n))));box.append(bt,out);show(100000)});
    return}
  const box=h('div',{class:'board'},h('div',{class:'cap'},cfg.mode==='bigO'?'Growth lab: the same expression, bigger and bigger N':'Growth lab: functions at different N'));
  el.append(box);
  if(cfg.mode==='families'){box.append(tb);draw();return}
  if(cfg.mode==='bigO')ask(box,'The ratio of <code>2N² + 10N + 100</code> to <code>N²</code> is 112 at N = 1. As N grows, where does it settle?',['0','1','about 2','it keeps growing'],'about 2','The 10N and 100 matter less and less. Only the 2N² shape remains, and the 2 is a constant. Big O drops it.',()=>{box.append(tb);draw()});
  else ask(box,'<code>1000N</code> starts far above <code>N²</code> (at N = 10 it is 10,000 against 100). When does <code>N²</code> catch up?',['At N = 100','At N = 1000','At N = 10⁶','Never'],'At N = 1000','They tie at N = 1000 (1,000,000 each). After that N² keeps pulling away. The constant 1000 only delays the flip.',()=>{box.append(tb,h('p',{class:'small muted'},'The highlighted row is N = 1000. Read each column top to bottom: the slow ones barely move, the fast ones explode.'));draw()});
};

/* 2. step counter */
B.count=(el,cfg)=>{
  const loops={
    single:{name:'One loop',code:'for i in range(n):\n    step()',f:n=>n,q:'Double n. Steps become…',o:['×2','×4','+1','the same'],a:'×2'},
    tri:{name:'Nested triangle',code:'for i in range(n):\n    for j in range(i):\n        step()',f:n=>n*(n-1)/2,q:'Double n. Steps become about…',o:['×2','×4','×8','+1'],a:'×4'},
    half:{name:'Halving',code:'while n > 1:\n    n //= 2\n    step()',f:n=>{let c=0;while(n>1){n=Math.floor(n/2);c++}return c},q:'Double n. Steps become…',o:['×2','×4','+1','the same'],a:'+1'}};
  const box=h('div',{class:'board'},h('div',{class:'cap'},'Step counter: double n and watch'));const tabs=h('div',{class:'tabs'}),body=h('div');box.append(tabs,body);el.append(box);
  // build ask outside so it is appended once
  const mk=k=>{const L=loops[k];let n=8;const b=h('div');const info=h('p');const upd=()=>{info.innerHTML=`n = <b>${n}</b> &nbsp; steps = <b>${fmt(L.f(n))}</b>`};upd();
    const dbl=h('button',{class:'btn',disabled:'1',onclick:()=>{n*=2;upd()}},'Double n');
    b.append(h('pre',{},L.code),info);ask(b,L.q,L.o,L.a,'Now press Double n a few times and compare each step with the one before.',()=>{dbl.disabled=false});b.append(dbl);return b};
  Object.keys(loops).forEach(k=>{const t=h('button',{'data-k':k,onclick:()=>{tabs.querySelectorAll('button').forEach(x=>x.classList.toggle('on',x===t));body.innerHTML='';body.append(mk(k))}},loops[k].name);tabs.append(t)});
  tabs.firstChild.click();
};

/* 3. deceptive foo */
B.foo=(el,cfg)=>{
  const run=n=>{const out=[];let i=0,j=0;while(i<n){out.push(`(${i}, ${j})`);if(j<i)j++;else{i++;j=0}}return out};
  const fooPre=h('pre',{},LT(cfg.code));const box=h('div',{class:'board'},h('div',{class:'cap'},'Deceptive code: predict, then run'),fooPre);
  onLang(box,()=>{fooPre.textContent=LT(cfg.code)});el.append(box);
  ask(box,'There is only one loop. For <code>n = 3</code>, how many lines does <code>foo</code> print?',['3','6','9','27'],'6','Rows 0, 1, 2 print 1, 2 and 3 pairs: 1 + 2 + 3 = 6.',()=>{
    const out=h('div'),show=n=>{out.innerHTML='';out.append(h('p',{},`n = ${n}: ${run(n).length} lines. `+run(n).join(' ')))};
    box.append(h('div',{class:'row'},[3,4,5,6,10].map(n=>h('button',{class:'btn sm',onclick:()=>show(n)},'n = '+n))),out,h('p',{class:'small muted'},'3, 6, 10, 15, 21, 55 ... that is n(n+1)/2 lines. One while loop, but it walks a triangle, so the work is O(n²).'));show(3)})
};

/* 4. array board: address mode and shift mode */
B.array=(el,cfg)=>{
  const box=h('div',{class:'board'});el.append(box);
  if(cfg.mode==='addr'){
    const base=2000,arr=[7,3,9,1,5,8];let sz=4,sel=null;box.append(h('div',{class:'cap'},'Where is a[i]? Tap a box'));
    const tabs=h('div',{class:'tabs'}),view=h('div'),info=h('p');box.append(tabs,view,info);
    const draw=()=>{view.innerHTML='';view.append(h('div',{class:'cells lab'},arr.map((v,i)=>h('button',{class:'cell'+(i===sel?' sel':''),onclick:()=>{sel=i;draw()}},v,h('small',{},base+i*sz)))));
      info.innerHTML=sel==null?`Start address ${base}. Each element takes ${sz} bytes. Small numbers under the boxes are addresses.`:`a[${sel}] is at <b>${base} + ${sel} × ${sz} = ${base+sel*sz}</b>`;
      tabs.querySelectorAll('button').forEach(x=>x.classList.toggle('on',+x.dataset.s===sz))};
    [[4,'int (4 bytes)'],[8,'long (8 bytes)']].forEach(([n,l])=>tabs.append(h('button',{'data-s':n,onclick:()=>{sz=n;draw()}},l)));
    draw();
    if(cfg.noask)return;
    ask(box,'With 4-byte ints starting at 2000, the address <b>2020</b> holds which index?',['3','4','5','20'],'5','(2020 − 2000) ÷ 4 = 5. Working backwards from an address to an index uses the same formula.');return}
  const base=[10,20,30,40,50,60];let mode='sorted',a=base.slice(),log=h('div');
  const tabs=h('div',{class:'tabs'}),cellsBox=h('div'),acts=h('div',{class:'row'});
  const draw=(cls)=>{cellsBox.innerHTML='';cellsBox.append(cells(a,cls||{},true))};
  const doOp=(kind,pos,label)=>{ // ask the shifts, then do
    log.innerHTML='';const n=a.length,shifts=kind==='ins'?n-pos:n-1-pos;
    const hold=h('div');log.append(hold);
    const opts=[...new Set([0,1,2,3,4,5,6].filter(x=>x<=n))].map(String);
    ask(hold,`${label}: how many elements have to shift?`,opts,String(shifts),kind==='ins'?`Everything from the position onward moves one place right: ${n} − ${pos} = ${shifts}.`:`Everything after the removed slot moves one place left: ${n} − 1 − ${pos} = ${shifts}.`,()=>{
      const cls={};if(kind==='ins'){a.splice(pos,0,mode==='sorted'?{0:5,3:35,6:70}[pos===0?0:pos===n?6:3]:99);for(let i=pos+1;i<a.length;i++)cls[i]='hi';cls[pos]='sel'}
      else{a.splice(pos,1);for(let i=pos;i<a.length;i++)cls[i]='hi'}
      draw(cls);hold.append(h('button',{class:'btn sm',onclick:()=>{a=base.slice();draw();log.innerHTML=''}},'Reset array'))})};
  const buildActs=()=>{acts.innerHTML='';
    if(mode==='sorted'){acts.append(h('button',{class:'btn',onclick:()=>doOp('ins',0,'Insert 5 into the sorted array (lands at the front)')},'Insert 5'),h('button',{class:'btn',onclick:()=>doOp('ins',3,'Insert 35 (lands in the middle)')},'Insert 35'),h('button',{class:'btn',onclick:()=>doOp('ins',a.length,'Insert 70 (lands at the end)')},'Insert 70'))}
    else{acts.append(h('button',{class:'btn',onclick:()=>doOp('ins',0,'Insert at the front')},'Insert at front'),h('button',{class:'btn',onclick:()=>doOp('ins',a.length,'Insert at the end (order does not matter)')},'Insert at end'))}
    acts.append(h('button',{class:'btn',onclick:()=>doOp('del',0,'Delete the first element')},'Delete first'),h('button',{class:'btn',onclick:()=>doOp('del',a.length-1,'Delete the last element')},'Delete last'))};
  ['sorted','unsorted'].forEach(m=>{const b=h('button',{class:m===mode?'on':'',onclick:()=>{mode=m;a=base.slice();tabs.querySelectorAll('button').forEach(x=>x.classList.toggle('on',x===b));draw();log.innerHTML='';buildActs()}},m+' array');tabs.append(b)});
  box.append(h('div',{class:'cap'},'Array board: the cost is the shifting'),tabs,cellsBox,acts,log);draw();buildActs();
  if(mode==='sorted')box.append(h('p',{class:'small muted'},'Pick an operation, predict the shifts, then watch the highlighted cells move.'));
};

/* 5. reverse stepper */
B.swap=(el,cfg)=>{
  let a=cfg.arr.slice(),i=0,j=a.length-1,sw=0;const box=h('div',{class:'board'},h('div',{class:'cap'},'Two ends swap inward'));el.append(box);
  const view=h('div'),btn=h('button',{class:'btn pri',disabled:'1'},'Swap'),info=h('p',{class:'small'});
  const draw=()=>{view.innerHTML='';const c={};if(i<j){c[i]='sel';c[j]='sel'}view.append(cells(a,c,true));info.textContent=i<j?`i = ${i}, j = ${j}. Swaps so far: ${sw}`:`i and j have met or crossed. Swaps used: ${sw}. Done.`;btn.disabled=!(i<j)};
  btn.onclick=()=>{[a[i],a[j]]=[a[j],a[i]];i++;j--;sw++;draw()};
  ask(box,`The array has ${a.length} elements. How many swaps reverse it?`,['2','3','4','7'],String(Math.floor(a.length/2)),'Each swap fixes two positions, so n/2 rounded down. The middle element never moves.',()=>{btn.disabled=false;box.append(view,info,btn);draw()});
};

/* 6. reverse-a-range puzzle */
B.range=(el,cfg)=>{
  const box=h('div',{class:'board'},h('div',{class:'cap'},'Reverse-a-range puzzle'));el.append(box);
  const start=cfg.start,tabs=h('div',{class:'tabs'}),view=h('div'),info=h('p'),msg=h('div');box.append(tabs,view,info,msg);
  let a,tgt,min,moves,first=null;
  const load=k=>{const T=cfg.targets[k];tgt=T.t;min=T.min;a=start.slice();moves=0;first=null;msg.innerHTML='';tabs.querySelectorAll('button').forEach((b,x)=>b.classList.toggle('on',x===k));draw()};
  const draw=()=>{view.innerHTML='';const c={};if(first!=null)c[first]='sel';
    const row=h('div',{class:'cells lab'},a.map((v,i)=>{const e=h('button',{class:'cell '+(c[i]||''),onclick:()=>tap(i)},v,h('small',{},i));return e}));
    view.append(row);info.innerHTML=`Target: <b>${tgt.join(' ')}</b> &nbsp; Reversals used: <b>${moves}</b> &nbsp; <span class="muted small">Tap the first and last cell of a range to reverse it.</span>`};
  const tap=i=>{if(first==null){first=i;draw();return}const l=Math.min(first,i),r=Math.max(first,i);first=null;a=a.slice(0,l).concat(a.slice(l,r+1).reverse(),a.slice(r+1));moves++;draw();
    if(a.join()===tgt.join())msg.innerHTML=`<div class="msg ${moves<=3?'ok':'info'}">${moves<=min?`Solved in ${moves}, the shortest possible. Overlapping ranges can do it in ${min}.`:moves===3?`Solved in 3: the standard recipe (reverse the two blocks, then the whole). The absolute minimum is ${min}, using overlapping ranges, but the recipe works for any k.`:`Solved in ${moves}. Try the recipe: reverse each block, then the whole array (3 reversals).`}</div>`}
  cfg.targets.forEach((T,k)=>tabs.append(h('button',{onclick:()=>load(k)},T.name)));
  box.append(h('button',{class:'btn sm',onclick:()=>{const k=[...tabs.children].findIndex(b=>b.classList.contains('on'));load(k)}},'Reset'));load(0);
};

/* 7. interval timeline */
B.timeline=(el,cfg)=>{
  const I=cfg.iv,T=cfg.T||10;const box=h('div',{class:'board'},h('div',{class:'cap'},'Interval timeline'),h('p',{class:'small muted'},'A visitor is inside from start up to, but not including, end.'));el.append(box);
  const tabs=h('div',{class:'tabs'}),fm=h('div'),tl=h('div',{class:'tl'}),ctl=h('div',{class:'row'}),out=h('p');
  const fmts={pairs:()=>h('pre',{},'['+I.map(x=>`(${x[0]}, ${x[1]})`).join(', ')+']'),arrays:()=>h('pre',{},`starts = [${I.map(x=>x[0])}]\nends   = [${I.map(x=>x[1])}]`),events:()=>{const ev=[];I.forEach(x=>{ev.push([x[0],'+1']);ev.push([x[1],'-1'])});ev.sort((p,q)=>p[0]-q[0]||(p[1]==='-1'?-1:1));return h('pre',{},'events (time, change):\n'+ev.map(e=>`(${e[0]}, ${e[1]})`).join('  '))}};
  const showF=k=>{fm.innerHTML='';fm.append(fmts[k]());tabs.querySelectorAll('button').forEach(b=>b.classList.toggle('on',b.dataset.k===k))};
  Object.keys(fmts).forEach(k=>tabs.append(h('button',{'data-k':k,onclick:()=>showF(k)},{pairs:'Pairs',arrays:'Two arrays',events:'Events'}[k])));
  const cnt=t=>I.filter(x=>x[0]<=t&&t<x[1]).length;
  const draw=t=>{tl.innerHTML='';I.forEach((x,i)=>tl.append(h('div',{class:'tlr'},h('span',{},'#'+(i+1)),h('i',{class:(t!=null&&x[0]<=t&&t<x[1])?'in':'',style:`left:${6+x[0]/T*92}%;width:${(x[1]-x[0])/T*92}%`}))));
    if(t!=null)tl.append(h('div',{class:'scrub',style:`left:${6+t/T*92}%`}));out.innerHTML=t==null?'':`At t = <b>${t}</b>, <b>${cnt(t)}</b> intervals are open.`};
  box.append(tabs,fm,tl,ctl,out);showF('pairs');draw();
  let best=0,bt=0;for(let t=0;t<T;t++)if(cnt(t)>best){best=cnt(t);bt=t}
  const opts=[...new Set([bt,bt+1,bt+2,Math.max(0,bt-1)].filter(x=>x<T))].sort((a,b)=>a-b);
  ask(box,'At which time are the most intervals open together?',opts.map(x=>'t = '+x),'t = '+bt,`${best} intervals are open at t = ${bt}. Scrub the line to see why: you only need the counts at times where something starts.`,()=>{for(let t=0;t<=T;t++)ctl.append(h('button',{class:'btn sm',onclick:()=>draw(t)},t))});
};

/* 8. merge walk */
B.merge=(el,cfg)=>{
  const I=cfg.iv.slice().sort((a,b)=>a[0]-b[0]);const box=h('div',{class:'board'},h('div',{class:'cap'},'Merge intervals: sorted by start'),h('p',{class:'small muted'},'Rule: intervals that touch (next start equals current end) are merged.'));el.append(box);
  let k=1,cur=I[0].slice(),res=[];const view=h('div'),area=h('div');box.append(view,area);
  const draw=()=>{view.innerHTML='';view.append(h('p',{html:`Sorted: <code>${I.map(x=>`[${x}]`).join(' ')}</code>`}),h('p',{html:`Current: <b>[${cur}]</b> &nbsp; Finished: <b>${res.length?res.map(x=>`[${x}]`).join(' '):'none'}</b>`}))};
  const step=()=>{area.innerHTML='';if(k>=I.length){res.push(cur);cur=null;view.innerHTML='';view.append(h('div',{class:'msg ok'},'Result: '+res.map(x=>`[${x}]`).join(' ')));return}
    const nx=I[k],truth=nx[0]<=cur[1]?'Merge':'Start a new one';
    ask(area,`Next interval is <b>[${nx}]</b> and the current one is <b>[${cur}]</b>.`,['Merge','Start a new one'],truth,truth==='Merge'?`Its start ${nx[0]} is not after the current end ${cur[1]}, so they join: [${cur[0]}, ${Math.max(cur[1],nx[1])}].`:`Its start ${nx[0]} is after the current end ${cur[1]}, so the current interval is finished.`,()=>{
      if(truth==='Merge')cur[1]=Math.max(cur[1],nx[1]);else{res.push(cur);cur=nx.slice()}k++;area.append(h('button',{class:'btn pri',onclick:()=>{draw();step()}},'Next'))})};
  draw();step();
};

/* 9. pointer board: twosum / triplet / container / zeros */
B.pointer=(el,cfg)=>{
  const box=h('div',{class:'board'});el.append(box);const mode=cfg.mode;
  if(mode==='container'){const H=cfg.arr;let L=0,R=H.length-1,best=0,miss=0;box.append(h('div',{class:'cap'},'Container: which side moves?'));
    const view=h('div'),area=h('div'),info=h('p'),msg=h('div');box.append(view,info,area,msg);
    const draw=()=>{view.innerHTML='';const mx=Math.max(...H);const bars=h('div',{class:'bars'},H.map((v,i)=>h('div',{class:i===L?'l':i===R?'r':'',style:`height:${v/mx*100}%`},h('b',{},v))));view.append(bars);
      info.innerHTML=`L = ${L}, R = ${R}. Width ${R-L} × shorter side ${Math.min(H[L],H[R])} = <b>${(R-L)*Math.min(H[L],H[R])}</b>. Best so far: <b>${best}</b>`};
    const step=()=>{area.innerHTML='';if(L>=R){msg.innerHTML=`<div class="msg ok">Done. Best area = <b>${best}</b>. Moving the taller side can only shrink the width while the height stays capped by the shorter one, so that move can never win.</div>`;return}
      const a=(R-L)*Math.min(H[L],H[R]);best=Math.max(best,a);draw();const truth=H[L]<=H[R]?'Move L':'Move R';
      ask(area,'Which pointer should move?',['Move L','Move R'],truth,'Move the shorter side. The taller side is not the limit, so keeping the short wall can only give a smaller or equal area.',()=>{truth==='Move L'?L++:R--;area.append(h('button',{class:'btn pri',onclick:step},'Next'))})};
    step();return}
  if(mode==='zeros'){const A=cfg.arr.slice();let r=0,w=0;box.append(h('div',{class:'cap'},'Rearrange: read pointer and write pointer'),h('p',{class:'small muted'},'Rule: if the element at r is not zero, swap it with the element at w, then move w. Always move r.'));
    const view=h('div'),area=h('div');box.append(view,area);
    const draw=()=>{view.innerHTML='';const c={};if(r<A.length)c[r]='sel';if(w<A.length)c[w]=(c[w]?'sel':'hi');view.append(cells(A,c,true));view.append(h('p',{class:'small'},`r (blue) = ${r}, w (yellow) = ${w}`))};
    const next=()=>{area.innerHTML='';if(r>=A.length){view.innerHTML='';view.append(cells(A,{}),h('div',{class:'msg ok'},'Finished in one pass: the non-zeros kept their order and the zeros are at the end.'));return}
      draw();const B0=A.slice(),C=A.slice();if(C[r]!==0){[C[w],C[r]]=[C[r],C[w]]}
      const wrong1=B0.slice(),wrong2=B0.slice();if(B0[r]!==0){wrong1[w]=B0[r]}else{wrong1[w]=0;wrong1.push&&0}wrong2.sort((x,y)=>x-y);
      const optSet=[...new Set([C.join(' '),B0.join(' '),wrong1.join(' '),wrong2.join(' ')])];
      ask(area,`Read r = ${r} (value ${A[r]}). What is the array after this step?`,optSet,C.join(' '),A[r]===0?'A zero is skipped: nothing is written, only r moves.':`The non-zero ${A[r]} swaps into slot w = ${w}, and w moves on.`,()=>{if(A[r]!==0){[A[w],A[r]]=[A[r],A[w]];w++}r++;area.append(h('button',{class:'btn pri',onclick:next},'Next'))})};
    next();return}
  // twosum / triplet
  const arr=cfg.arr,T=cfg.target,n=arr.length,tri=mode==='triplet';let I=tri?0:null,L=tri?1:0,R=n-1,miss=0,found=[],elim=new Set();
  box.append(h('div',{class:'cap'},tri?'Triplets: fix one, run two sum on the rest':'Pointer board'),h('p',{html:`Target sum: <b>${T}</b>`}));
  const view=h('div'),area=h('div'),msg=h('div'),grid=h('div');box.append(view,msg,area,grid);
  const need=()=>tri?T-arr[I]:T;
  const draw=()=>{view.innerHTML='';const c={};if(tri)c[I]='sel';c[L]=(c[L]?c[L]+' ':'')+'hi';c[R]=(c[R]?c[R]+' ':'')+'hi';if(tri){c[I]='sel'}view.append(cells(arr,c,true));
    view.append(h('p',{class:'small'},`${tri?`fixed = ${arr[I]} (need ${need()} from the rest). `:''}L = ${L}, R = ${R}.  ${arr[L]} + ${arr[R]} = <b>${arr[L]+arr[R]}</b>`.replace(/<b>|<\/b>/g,'')))};
  const drawGrid=()=>{grid.innerHTML='';if(tri)return;grid.append(h('p',{class:'small muted'},`Pairs ruled out without checking them: ${elim.size} of ${n*(n-1)/2}`))};
  let checks=0;
  const step=()=>{area.innerHTML='';const lo=tri?I+1:0;if(L>=R){if(tri&&I<n-3){I++;L=I+1;R=n-1;step();return}msg.innerHTML=found.length?`<div class="msg ok">Finished with ${checks} checks. Found: ${found.map(f=>`(${f})`).join(' ')}</div>`:`<div class="msg bad">Pointers met after ${checks} checks. Nothing found. ${cfg.failNote||''}</div>`;view.innerHTML='';view.append(cells(arr,{}));area.innerHTML='';drawGrid();return}
    draw();drawGrid();checks++;const s=arr[L]+arr[R],need_=need();const truth=s<need_?'Move L right':(s>need_?'Move R left':'Found it');
    ask(area,`Sum is ${s}${tri?` against ${need_}`:''}. What now?`,['Move L right','Move R left','Found it'],truth,truth==='Move L right'?`${s} is too small. With R at the largest remaining value, nothing paired with arr[${L}] can reach ${need_}, so arr[${L}] is in no answer.`:truth==='Move R left'?`${s} is too big. With L at the smallest remaining value, arr[${R}] is too large for every partner.`:`${arr[L]} + ${arr[R]} = ${need_}.`,()=>{
      if(truth==='Move L right'){for(let j=L+1;j<=R;j++)elim.add(L+','+j);L++}else if(truth==='Move R left'){for(let i=L;i<R;i++)elim.add(i+','+R);R--}else{found.push(tri?[arr[I],arr[L],arr[R]]:[arr[L],arr[R]]);if(!tri){L=R;} else{L++;R--}}
      area.append(h('button',{class:'btn pri',onclick:step},'Next'))})};
  step();
};

/* 10. counting sort board */
B.tally=(el,cfg)=>{
  const A=cfg.arr,box=h('div',{class:'board'},h('div',{class:'cap'},'Counting instead of sorting'));el.append(box);let k=0;const cnt={0:0,1:0,2:0};
  const view=h('div'),info=h('p'),btn=h('button',{class:'btn pri'},'Read next'),out=h('div');box.append(view,info,btn,out);
  const draw=()=>{view.innerHTML='';view.append(cells(A,{[k]:'sel'},true));info.textContent=`Tally: 0 → ${cnt[0]},  1 → ${cnt[1]},  2 → ${cnt[2]}`};
  btn.onclick=()=>{if(k<A.length){cnt[A[k]]++;k++;draw();if(k===A.length){btn.textContent='Write out';draw()}}else{const r=[];[0,1,2].forEach(v=>{for(let i=0;i<cnt[v];i++)r.push(v)});out.innerHTML='';out.append(h('p',{},'Write each value as many times as counted:'),cells(r),h('p',{class:'small muted'},'One pass to count and one to write: O(n). A general sort could not use the fact that the only values are 0, 1 and 2.'));btn.disabled=true}};
  draw();k=0;draw();
};

/* 11. toy: tap two numbers, see what the check lets you cross out */
B.pairtoy=(el,cfg)=>{
  const A=cfg.arr,T=cfg.target,n=A.length;let alive=A.map(()=>true),sel=[],checks=0,done=false;
  const box=h('div',{class:'board'},h('div',{class:'cap'},'Try it: check pairs'),h('p',{html:`Target: <b>${T}</b>. Tap any two numbers to check their sum.`}));
  const view=h('div'),info=h('p',{class:'small muted'}),coach=h('div',{class:'coach',style:'display:none'}),rs=h('button',{class:'btn ghost small'},'Start over');
  box.append(view,info,coach,h('div',{class:'row',style:'margin-top:10px'},rs));el.append(box);
  const say=(t,c)=>{coach.style.display='block';coach.className='coach '+(c||'');coach.innerHTML=t};
  const draw=()=>{view.innerHTML='';view.append(h('div',{class:'cells'},A.map((v,i)=>h('button',{class:'cell'+(!alive[i]?' dim':'')+(sel.includes(i)?' sel':''),onclick:()=>tap(i)},v))));
    info.textContent=`Checks so far: ${checks}. Numbers crossed out: ${alive.filter(x=>!x).length}.`};
  const tap=i=>{if(!alive[i]||done)return;if(sel.includes(i)){sel=sel.filter(x=>x!==i);draw();return}sel.push(i);if(sel.length<2){draw();return}
    const [i1,j1]=sel.sort((a,b)=>a-b);sel=[];checks++;const s=A[i1]+A[j1],idx=alive.map((x,k)=>x?k:-1).filter(k=>k>=0),lo=idx[0],hi=idx[idx.length-1];
    if(s===T){done=true;say(`${A[i1]} + ${A[j1]} = ${T}. Found it in ${checks} check${checks>1?'s':''}. Trying every pair could take ${n*(n-1)/2}.`,'good')}
    else if(s<T){if(j1===hi){alive[i1]=false;say(`${A[i1]} + ${A[j1]} = ${s}, too small. ${A[j1]} is the biggest number left, so ${A[i1]} cannot reach ${T} with anyone. <b>Crossed out ${A[i1]}.</b>`,'')}else say(`${A[i1]} + ${A[j1]} = ${s}, too small. But ${A[j1]} is not the biggest number left, so ${A[i1]} might still work with a bigger partner. Nothing can be crossed out. Try pairing with the biggest.`,'bad')}
    else{if(i1===lo){alive[j1]=false;say(`${A[i1]} + ${A[j1]} = ${s}, too big. ${A[i1]} is the smallest number left, so ${A[j1]} is too big for everyone. <b>Crossed out ${A[j1]}.</b>`,'')}else say(`${A[i1]} + ${A[j1]} = ${s}, too big. But ${A[i1]} is not the smallest number left, so ${A[j1]} might still work with a smaller partner. Nothing can be crossed out. Try pairing with the smallest.`,'bad')}
    draw()};
  rs.onclick=()=>{alive=A.map(()=>true);sel=[];checks=0;done=false;coach.style.display='none';draw()};
  draw();
};

/* 12. challenge: be the pointers, three tests */
B.ptrchallenge=(el,cfg,ctx)=>{
  const S=cfg.scenarios,box=h('div',{class:'board'},h('div',{class:'cap'},cfg.title||'Challenge'));el.append(box);
  box.append(...cfg.intro.map(t=>h('p',{html:t})));
  const tabs=h('div',{class:'tabs'}),main=h('div');
  const play=k=>{const C=S[k],A=C.arr,T=C.target,n=A.length,limit=n-1;let L=0,R=n-1,checks=0,wrong=0,unjust=0,found=false,over=false,msg='',cls='';
    tabs.querySelectorAll('button').forEach((b,x)=>b.classList.toggle('on',x===k));main.innerHTML='';
    const pairs=()=>{const r=[];for(let i=L;i<=R;i++)for(let j=i+1;j<=R;j++)if(A[i]+A[j]===T)r.push([i,j]);return r};
    const view=h('div'),sum=h('p'),acts=h('div',{class:'row'}),tl=h('ul',{class:'tests'}),coach=h('div',{class:'coach'}),sc=h('p',{class:'small muted'});
    const st=()=>[found?'pass':(over?'fail':'wait'),over?(checks<=limit?'pass':'fail'):(checks>limit?'fail':'wait'),wrong?'fail':(over?'pass':'wait'),unjust?'fail':(over?'pass':'wait')];
    const draw=()=>{view.innerHTML='';view.append(h('div',{class:'cells lab'},A.map((v,i)=>h('div',{class:'cell'+((i===L||i===R)&&!over?' hi':'')+((i<L||i>R)?' dim':'')},v,h('small',{},i===L&&!over?'L':i===R&&!over?'R':'')))));
      sum.innerHTML=over?'':`<code>${A[L]} + ${A[R]} = ${A[L]+A[R]}</code> &nbsp; target ${T}`;
      const s=st(),lab=[`Find two numbers that add up to ${T}`,`Use at most ${limit} checks (you have used ${checks})`,'Never throw away a number that is part of an answer','Every move follows the sum: too small moves L, too big moves R'];
      tl.innerHTML='';lab.forEach((t,i)=>tl.append(h('li',{class:s[i]},h('span',{class:'ic'},{pass:'✓',fail:'✗',wait:'○'}[s[i]]),t)));
      sc.textContent=`${s.filter(x=>x==='pass').length} of ${s.length} tests passing`;coach.className='coach '+cls;coach.innerHTML=msg||'Look at the sum, then choose a move. Every button press counts as one check.';
      acts.querySelectorAll('button').forEach(b=>{if(b.dataset.m)b.disabled=over})};
    const finish=()=>{over=true;const s=st();if(s.every(x=>x==='pass')&&ctx&&ctx.done)ctx.done();msg+=' '+(s.every(x=>x==='pass')?'<b>All tests pass.</b>':(C.failNote?'<b>Not all tests can pass here.</b> '+C.failNote:'Look at the failed test and try again.'));cls=s.every(x=>x==='pass')?'good':'bad'};
    const move=d=>{checks++;const ps=pairs(),cur=d==='L'?L:R,bad=ps.find(p=>p.includes(cur));
      if(bad){wrong++;const o=bad[0]===cur?bad[1]:bad[0];msg=`You threw away ${A[cur]}, but ${A[cur]} + ${A[o]} = ${T} was still possible.`;cls='bad'}
      else{const s=A[L]+A[R];
        if(s===T){unjust++;msg=`${A[L]} + ${A[R]} = ${T} already. You found the pair, so press “These two add up” instead of throwing a number away.`;cls='bad'}
        else if(d==='L'&&s>T){unjust++;msg=`${A[L]} + ${A[R]} = ${s}, which is too big. That proves ${A[R]} is too big for anyone, not ${A[L]}. Throwing away ${A[L]} was a guess, not a proof.`;cls='bad'}
        else if(d==='R'&&s<T){unjust++;msg=`${A[L]} + ${A[R]} = ${s}, which is too small. That proves ${A[L]} can never reach ${T}, not that ${A[R]} is useless. Throwing away ${A[R]} was a guess, not a proof.`;cls='bad'}
        else{msg=d==='L'?`Safe. ${A[L]} + ${A[R]} = ${s} is too small, and ${A[R]} is the biggest left, so ${A[L]} could not reach ${T}.`:`Safe. ${A[L]} + ${A[R]} = ${s} is too big, and ${A[L]} is the smallest left, so ${A[R]} is too big for anyone.`;cls=''}}
      d==='L'?L++:R--;if(L>=R)finish();draw()};
    const hit=()=>{checks++;const s=A[L]+A[R];if(s===T){found=true;msg=`${A[L]} + ${A[R]} = ${T}. Found it.`;finish()}else{msg=`${A[L]} + ${A[R]} = ${s}, not ${T}. That check is spent. Pick a move.`;cls='bad'}draw()};
    const bL=h('button',{class:'btn','data-m':1,onclick:()=>move('L')},'Throw away left number (move L →)'),bR=h('button',{class:'btn','data-m':1,onclick:()=>move('R')},'Throw away right number (← move R)'),bF=h('button',{class:'btn pri','data-m':1,onclick:hit},'These two add up');
    const hint=h('button',{class:'btn ghost small',onclick:()=>{const s=A[L]+A[R];msg=over?msg:(s<T?`The sum is below ${T}. One of the two numbers is paired with the best partner it could ever get, and it still falls short. Which one?`:s>T?`The sum is above ${T}. One of the two numbers is paired with the best partner it could ever get, and it is still too big. Which one?`:'The sum equals the target.');cls='';draw()}},'Hint'),
      rs=h('button',{class:'btn ghost small',onclick:()=>play(k)},'Start over');
    acts.append(bL,bR,bF);main.append(view,sum,acts,h('div',{class:'row',style:'margin-top:8px'},hint,rs),h('p',{class:'small muted',style:'margin-top:12px'},'Tests'),tl,sc,coach);draw()};
  S.forEach((C,k)=>tabs.append(h('button',{onclick:()=>play(k)},C.name)));
  gate(box,cfg.predict,[tabs,main],()=>play(0));
};


/* 5.2: three sum as "fix one, then two sum". mode learn: find one triplet, wrong moves blocked and explained.
   mode chal (cfg.scen tabs): record every distinct triplet; tests: all found, no repeats, every move has a reason (incl. skipping a repeated fixed value). */
const C2=k=>k<2?0:k*(k-1)/2,C3=k=>k<3?0:k*(k-1)*(k-2)/6;
B.tripwalk=(el,cfg,ctx)=>{
  const chal=cfg.mode==='chal',SC=chal?cfg.scen:[{arr:cfg.arr,target:cfg.target}];
  const box=h('div',{class:'board'},h('div',{class:'cap'},cfg.title||'Fix one, then two sum'),cfg.intro?h('p',{html:cfg.intro}):null);el.append(box);
  const tabs=h('div',{class:'tabs'}),main=h('div'),passed={};
  const play=k=>{const A=SC[k].arr.slice(),T=SC[k].target,n=A.length;
    let i=0,L=1,R=n-1,checks=0,settled=0,fin=false,unjust=0,repeats=0,rec=[],acted=false,hintOn=false,ans=null;
    if(chal)tabs.querySelectorAll('button').forEach((b,x)=>b.classList.toggle('on',x===k));main.innerHTML='';
    const all=[];for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)for(let c=b+1;c<n;c++)if(A[a]+A[b]+A[c]===T){const t=[A[a],A[b],A[c]].join(', ');if(!all.includes(t))all.push(t)}
    const view=h('div'),line=h('p'),acts=h('div',{class:'row'}),info=h('p',{class:'small muted'}),recd=h('p',{class:'small'}),tl=h('ul',{class:'tests'}),coach=h('div',{class:'coach'});
    const say=(t,c)=>{coach.className='coach '+(c||'');coach.innerHTML=t};
    const need=()=>T-A[i],sum=()=>A[L]+A[R],trip=()=>[A[i],A[L],A[R]].join(', '),dup=()=>i>0&&A[i]===A[i-1];
    const draw=()=>{view.innerHTML='';
      view.append(h('div',{class:'cells lab ptrs'},A.map((v,j)=>h('div',{class:'cell'+(ans?(ans.includes(j)?' hi':' dim'):(j===i&&!fin?' ba':'')+((j===L||j===R)&&!fin?' hi':'')+(fin||j<i||(j>i&&(j<L||j>R))?' dim':''))},
        (j===i&&!fin)?h('span',{class:'pt'},'fixed'):null,v,h('small',{},fin?'':j===L?'L':j===R?'R':'')))));
      line.innerHTML=fin?(ans?`<code>${ans.map(j=>A[j]).join(' + ')} = ${T}</code>`:''):`Fixed <b>${A[i]}</b>: the other two must add up to <b>${T} − ${A[i]<0?'('+A[i]+')':A[i]} = ${need()}</b>.<br><code>${A[L]} + ${A[R]} = ${sum()}</code> ${sum()<need()?'&lt;':sum()>need()?'&gt;':'='} ${need()}`;
      acts.innerHTML='';if(!fin){acts.append(h('button',{class:'btn',onclick:()=>mv('L')},'Move L →'),h('button',{class:'btn',onclick:()=>mv('R')},'← Move R'),h('button',{class:'btn',onclick:found},chal?'Record triplet':'Found it'));if(chal)acts.append(h('button',{class:'btn',onclick:skip},'Skip this fixed number'))}
      info.innerHTML=`Checks: <b>${checks}</b>`+(chal?'':` · Triplets settled: <b>${settled}</b> of ${C3(n)}`)+` · Checking every triplet would take ${C3(n)}.`;
      if(chal){recd.innerHTML=rec.length?'Recorded: '+rec.map(t=>`(${t})`).join(' '):'';
        testList(tl,['Record every different triplet that adds up to '+T,'Never record the same triplet twice','Every move has a reason: follow the sum, and skip a fixed number equal to the one before'],
          fin?[all.every(t=>rec.includes(t))?'pass':'fail',repeats||!rec.length?'fail':'pass',unjust?'fail':'pass']:['wait',repeats?'fail':'wait',unjust?'fail':'wait'])}};
    const finish=t=>{fin=true;if(!chal){say(t,'good');ctx&&ctx.done&&ctx.done();draw();return}
      const miss=all.filter(x=>!rec.includes(x)),ok=!miss.length&&!repeats&&!unjust;
      if(ok){passed[k]=true;if(SC.every((_,j)=>passed[j])&&ctx&&ctx.done)ctx.done()}
      say(t+' '+(ok?`<b>All tests pass.</b> ${checks} checks instead of ${C3(n)} triplets.`:(miss.length?`Missed: ${miss.map(x=>`(${x})`).join(' ')}. `:'')+'Press Start over and try again.'),ok?'good':'bad');draw()};
    const next=t=>{settled+=C2(n-1-i);i++;L=i+1;R=n-1;acted=false;
      if(i>n-3){finish(t+` Fewer than three numbers are left after it, so the search is over.`);return}
      say(t+` Next fixed number: <b>${A[i]}</b>`+(chal&&dup()?'.':`, so the pair must add up to ${need()}.`),'');draw()};
    const pairDone=t=>{if(L>=R)next(t+` L and R have met: every pair with ${A[i]} is settled.`);else{say(t,'');draw()}};
    const dupWarn=()=>{if(chal&&dup()&&!acted){unjust++;acted=true;return ` (This fixed number is ${A[i]} again: every triplet it can make was found when the first ${A[i]} was fixed. Skip it.)`}acted=true;return ''};
    const mv=d=>{const s=sum(),nd=need();
      if(!chal&&((d==='L'&&s>nd)||(d==='R'&&s<nd)||s===nd)){say(s===nd?`${A[L]} + ${A[R]} = ${nd}: that is the pair you need. Press Found it.`:d==='L'?`${A[L]} + ${A[R]} = ${s} is too big. Moving L right only makes the sum bigger. The big one, ${A[R]}, is too big for any partner left: move R.`:`${A[L]} + ${A[R]} = ${s} is too small. Moving R left only makes the sum smaller. The small one, ${A[L]}, cannot reach ${nd} even with the biggest partner: move L.`,'bad');return}
      checks++;let w=dupWarn(),t;
      if(s===nd)t=rec.includes(trip())?`(${trip()}) is already recorded, so moving on is right.`:`(${trip()}) adds up to ${T} and was not recorded. Moving on loses it.`;
      else if(d==='L'&&s>nd){unjust++;t=`${A[L]} + ${A[R]} = ${s} is too big, so the proof is about ${A[R]}, not ${A[L]}. Moving L was a guess.`}
      else if(d==='R'&&s<nd){unjust++;t=`${A[L]} + ${A[R]} = ${s} is too small, so the proof is about ${A[L]}, not ${A[R]}. Moving R was a guess.`}
      else t=d==='L'?`${A[L]} + ${A[R]} = ${s} is too small, and ${A[R]} is the biggest partner left, so ${A[L]} is out.`:`${A[L]} + ${A[R]} = ${s} is too big, and ${A[L]} is the smallest partner left, so ${A[R]} is out.`;
      d==='L'?L++:R--;pairDone(t+w)};
    const found=()=>{const s=sum(),nd=need();
      if(!chal){if(s!==nd){say(`${A[L]} + ${A[R]} = ${s}, not ${nd}. Move a pointer.`,'bad');return}checks++;ans=[i,L,R];
        finish(`${A[i]} + ${A[L]} + ${A[R]} = ${T}. Found with ${checks} checks. Each fixed number was one two sum pass, and a failed pass settled every triplet that uses that number.`);return}
      let w=dupWarn();
      if(s!==nd){unjust++;say(`${A[L]} + ${A[R]} = ${s}, not ${nd}, so (${trip()}) does not add up to ${T}. Not recorded.`+w,'bad');draw();return}
      checks++;
      if(rec.includes(trip())){repeats++;say(`(${trip()}) is already recorded. Same values, same triplet.`+w,'bad');draw();return}
      rec.push(trip());say(`Recorded (${trip()}). Now move a pointer: this pair is used up, and either side can move.`+w,'good');draw()};
    const skip=()=>{if(!dup()){unjust++;next(`${A[i]} is a new value. Skipping it could miss a triplet that uses it.`);return}
      next(`Skipped the second ${A[i]}: every triplet it could make was found with the first one.`)};
    const hint=h('button',{class:'btn ghost small',onclick:()=>{if(fin)return;const s=sum(),nd=need();
      say(chal&&dup()&&!acted?`${A[i]} is the same as the number before it.`:s<nd?`The sum is below ${nd}. Which of the two can never reach it?`:s>nd?`The sum is above ${nd}. Which of the two is too big for every partner left?`:chal&&rec.includes(trip())?'You have this triplet already.':'The sum is exactly what you need.','');}},'Hint');
    main.append(view,line,acts,info);if(chal)main.append(recd,h('p',{class:'small muted',style:'margin-top:10px'},'Tests'),tl);
    main.append(coach,h('div',{class:'row',style:'margin-top:8px'},hint,h('button',{class:'btn ghost small',onclick:()=>play(k)},'Start over')));
    say(chal?`Fix each number in turn and run two sum on the numbers after it. Record every triplet that adds up to ${T}.`:`Fixed ${A[0]}. Run two sum on the numbers after it: move L or R, or press Found it.`);draw()};
  if(chal){SC.forEach((c,x)=>tabs.append(h('button',{onclick:()=>play(x)},c.name)));box.append(tabs)}
  box.append(main);play(0)};

/* 5.2 stage 1: pick any three numbers and see their sum */
B.tripick=(el,cfg,ctx)=>{
  const A=cfg.arr,T=cfg.target,n=A.length;let sel=[],tries=0,done=false,seen=new Set();
  const box=h('div',{class:'board'},h('div',{class:'cap'},cfg.title||'Try it'),h('p',{html:cfg.intro||`Target <b>${T}</b>. Tap three numbers.`}));
  const view=h('div'),info=h('p',{class:'small muted'}),coach=h('div',{class:'coach'});
  box.append(view,info,coach,h('div',{class:'row',style:'margin-top:8px'},h('button',{class:'btn ghost small',onclick:()=>{sel=[];tries=0;done=false;seen=new Set();coach.innerHTML='';draw()}},'Start over')));el.append(box);
  const draw=()=>{view.innerHTML='';view.append(h('div',{class:'cells'},A.map((v,j)=>{const b=h('button',{class:'cell'+(sel.includes(j)?' sel':''),onclick:()=>tap(j)},v);return b})));
    info.textContent=`Triplets tried: ${tries} of ${C3(n)}.`};
  const tap=j=>{if(done)return;sel.includes(j)?sel=sel.filter(x=>x!==j):sel.push(j);if(sel.length<3){draw();return}
    const t=sel.slice().sort((a,b)=>a-b),key=t.join(),s=t.reduce((q,x)=>q+A[x],0),txt=t.map(x=>A[x]).join(' + ');sel=[];
    if(!seen.has(key)){seen.add(key);tries++}
    if(s===T){done=true;coach.className='coach good';coach.innerHTML=`${txt} = ${T}. Found after ${tries} triplet${tries>1?'s':''}. With ${n} numbers there are ${C3(n)} triplets to try in the worst case.`;ctx&&ctx.done&&ctx.done()}
    else{coach.className='coach';coach.innerHTML=`${txt} = ${s}, ${s<T?'too small':'too big'}. Try another three.`}draw()};
  draw()};


/* ===== Topic 6: special sort ===== */
/* 6.1 count and replace: type how many of each value, then write them back */
B.countfill=(el,cfg,ctx)=>{
  const A=cfg.arr,V=cfg.vals||[0,1,2],n=A.length;let fin=false;
  const box=h('div',{class:'board'},h('div',{class:'cap'},cfg.title||'Count, then write back'),cfg.intro?h('p',{html:cfg.intro}):null);el.append(box);
  const ins=V.map(v=>h('input',{type:'number',min:'0',max:String(n),inputmode:'numeric',class:'cfin','aria-label':`How many ${v}s`}));
  const out=h('div'),coach=h('div',{class:'coach'});const say=(t,c)=>{coach.className='coach '+(c||'');coach.innerHTML=t};
  const go=h('button',{class:'btn pri',onclick:()=>{if(fin)return;const c=V.map(v=>A.filter(x=>x===v).length),g=ins.map(x=>x.value===''?null:+x.value);
    if(g.some(x=>x===null)){say('Type a count for every value first.','bad');return}
    const bad=V.filter((v,k)=>g[k]!==c[k]);
    if(bad.length){const s=g.reduce((p,q)=>p+q,0);say((s!==n?`Your counts add up to ${s}, but there are ${n} numbers. `:'')+`Count the ${bad.map(v=>v+'s').join(' and the ')} again.`,'bad');return}
    fin=true;const r=[];V.forEach((v,k)=>{for(let j=0;j<c[k];j++)r.push(v)});out.innerHTML='';
    out.append(h('p',{class:'small muted',style:'margin:8px 0 0'},'Written back, value by value:'),cells(r));
    say(cfg.doneMsg||`One pass to count and one pass to write: about ${2*n} steps for ${n} numbers, so O(n).`,'good');ctx&&ctx.done&&ctx.done()}},'Write them back');
  box.append(cells(A),h('div',{class:'row cfrow'},V.map((v,k)=>h('label',{class:'cfl'},h('span',{},`${v}s:`),ins[k]))),h('div',{class:'row',style:'margin-top:8px'},go),out,coach);
  say('Count each value and type the counts.')};

/* 6.1 X or not X: pick the trick that fits each situation. cfg.opts=[labels], cfg.items=[{t, a, why, no:{opt:msg}}] */
B.classify=(el,cfg,ctx)=>{
  const box=h('div',{class:'board'},h('div',{class:'cap'},cfg.title||'Which one fits?'),cfg.intro?h('p',{html:cfg.intro}):null);el.append(box);
  const st=cfg.items.map(()=>({ok:false,tries:0,msg:'',cls:''}));const list=h('div'),sc=h('p',{class:'small muted'});box.append(list,sc);
  const draw=()=>{list.innerHTML='';cfg.items.forEach((it,k)=>{const s=st[k];
    list.append(h('div',{class:'clsit'},h('p',{html:`<b>${k+1}.</b> ${it.t}`}),h('div',{class:'chips'},cfg.opts.map(o=>{const b=h('button',{class:'chip'+(s.ok&&o===it.a?' win':''),onclick:()=>tap(k,o)},o);if(s.ok)b.disabled=true;return b})),
      s.msg?h('div',{class:'coach '+s.cls,html:s.msg}):null))});
    const done=st.filter(s=>s.ok).length;sc.textContent=`${done} of ${cfg.items.length} done`+(done===cfg.items.length?`, ${st.filter(s=>s.tries===1).length} right first time.`:'.')};
  const tap=(k,o)=>{const it=cfg.items[k],s=st[k];if(s.ok)return;s.tries++;
    if(o===it.a){s.ok=true;s.msg=it.why;s.cls='good'}else{s.msg=(it.no&&it.no[o])||`Not this one. ${cfg.nudge||''}`;s.cls='bad'}
    draw();if(st.every(x=>x.ok)&&ctx&&ctx.done)ctx.done()};
  draw()};

/* 6.1 index approach: the value tells you its home. learn: cfg.arr, cfg.base (home = v - base). chal: cfg.scen=[{name, arr, base}] */
B.homes=(el,cfg,ctx)=>{
  const chal=cfg.mode==='chal',SC=chal?cfg.scen:[{arr:cfg.arr,base:cfg.base??1}];
  const box=h('div',{class:'board'},h('div',{class:'cap'},cfg.title||'Send each value home'),cfg.intro?h('p',{html:cfg.intro}):null);el.append(box);
  const tabs=h('div',{class:'tabs'}),main=h('div'),passed={};
  const play=k=>{const A=SC[k].arr.slice(),b=SC[k].base,n=A.length,home=v=>v-b;let i=0,sw=0,wasted=0,lazy=0,fin=false,hintOn=!chal;
    if(chal)tabs.querySelectorAll('button').forEach((x,j)=>x.classList.toggle('on',j===k));main.innerHTML='';
    const view=h('div'),info=h('p',{class:'small muted'}),acts=h('div',{class:'row'}),tl=h('ul',{class:'tests'}),coach=h('div',{class:'coach'});
    const say=(t,c)=>{coach.className='coach '+(c||'');coach.innerHTML=t};
    const atHome=j=>A[j]-b===j,hf=()=>b?`v − ${b}`:'v';
    const draw=()=>{view.innerHTML='';
      view.append(h('div',{class:'cells lab ptrs'},A.map((v,j)=>{const c='cell'+(j===i&&!fin?' sel':'')+(hintOn&&atHome(j)?' ok homeok':'')+(j<i&&!fin?' dim':'');
        const x=h('button',{class:c,onclick:()=>tap(j),'aria-label':`index ${j}, value ${v}`},j===i&&!fin?h('span',{class:'pt'},'i'):null,v,h('small',{},j));if(fin||j===i)x.disabled=true;return x})));
      info.innerHTML=fin?'':`At index <b>${i}</b>: value <b>${A[i]}</b>. Swaps: <b>${sw}</b> (at most n − 1 = ${n-1}).`;
      acts.innerHTML='';if(!fin&&chal)acts.append(h('button',{class:'btn',onclick:nextI},'It is home: move i on →'));
      if(chal)testList(tl,['Every value ends up at its home: the array is sorted','At most n − 1 = '+(n-1)+' swaps','Every swap sends the value at i straight to its home'],
        fin?[A.every((v,j)=>j===0||A[j-1]<=v)?'pass':'fail',sw<=n-1?'pass':'fail',wasted?'fail':'pass']:['wait',sw>n-1?'fail':'wait',wasted?'fail':'wait'])};
    const finish=()=>{fin=true;const ok=A.every((v,j)=>j===0||A[j-1]<=v)&&sw<=n-1&&!wasted;
      if(!chal){say(`Sorted with <b>${sw}</b> swaps and one pass of i. Each swap puts one value home for good, so there can be at most n − 1 swaps: O(n) time, O(1) extra space.`,'good');ctx&&ctx.done&&ctx.done()}
      else if(ok){passed[k]=true;say(`<b>All tests pass.</b> ${sw} swaps for ${n} values. The home of value v is index ${hf()}.`,'good');if(SC.every((_,j)=>passed[j])&&ctx&&ctx.done)ctx.done()}
      else say((lazy?'Some values were left away from home. ':'')+(wasted?`${wasted} swap${wasted>1?'s':''} did not send the value home. `:'')+'Press Start over and try again.','bad');draw()};
    const tap=j=>{if(fin||j===i)return;const v=A[i],hm=home(v);
      if(!chal){if(atHome(i)){say(`${v} is already home at index ${i}. Move on to the next index.`,'bad');return}
        if(j!==hm){say(`${v} belongs at index ${v} − ${b} = ${hm}. You tapped index ${j}.`,'bad');return}}
      if(j!==hm||atHome(i))wasted++;
      [A[i],A[j]]=[A[j],A[i]];sw++;
      let t=j===hm?`${v} went home to index ${j}. Index ${i} now holds ${A[i]}${atHome(i)?`, which is home too.`:`: where does it go?`}`:`${v} went to index ${j}, but its home is not there. That swap did not settle anything.`;
      if(!chal&&atHome(i)){const i0=i;while(i<n&&atHome(i))i++;if(i>=n){finish();return}t+=` i moves past the values already home, to index ${i}: value ${A[i]}.`}
      say(t,j===hm?'':'bad');draw()};
    const nextI=()=>{if(fin)return;if(!atHome(i)){if(!chal){say(`${A[i]} is not home yet: its home is index ${A[i]} − ${b} = ${home(A[i])}. Tap that cell to swap it there.`,'bad');return}lazy++}
      i++;
      if(i>=n){finish();return}say(lazy&&!atHome(i-1)?`You moved on, but ${A[i-1]} is not at its home yet. i will not come back for it: it gets home only if a later swap happens to send it there.`:`Index ${i}: value ${A[i]}.`,lazy&&!atHome(i-1)?'bad':'');draw()};
    const hint=h('button',{class:'btn ghost small',onclick:()=>{if(fin)return;hintOn=true;const v=A[i];
      say(chal?`In sorted order the smallest value, ${b}, sits at index 0, so value v belongs at index ${hf()}. Cells already home now show a teal border.`:atHome(i)?`${v} is already home at index ${i}: move i on.`:`Value ${v} belongs at index ${v} − ${b} = ${home(v)}.`,'');draw()}},'Hint');
    main.append(view,info,acts);if(chal)main.append(h('p',{class:'small muted',style:'margin-top:10px'},'Tests'),tl);
    main.append(coach,h('div',{class:'row',style:'margin-top:8px'},hint,h('button',{class:'btn ghost small',onclick:()=>play(k)},'Start over')));
    say(chal?`The values are ${Math.min(...A)} to ${Math.max(...A)}, each once. Tap the cell where the value at i belongs to swap it there, or press “It is home: move i on”.`:`Value v belongs at index v − ${b}. Tap the cell where ${A[0]} belongs to swap it there.`);draw()};
  if(chal){SC.forEach((c,x)=>tabs.append(h('button',{onclick:()=>play(x)},c.name)));box.append(tabs)}
  box.append(main);play(0)};

/* ===== Topic 7: rearrange with a read pointer and a write pointer ===== */
/* cfg.kind: 'two' (keep rule) or 'three' (0s, 1s, 2s). learn: cfg.arr, cfg.rule; chal: cfg.scen=[{name, arr, kind, rule}] */
const RWR={nonzero:{f:x=>x!==0,keep:'not zero',no:'zero',grp:'the non-zeros',rest:'the zeros'},even:{f:x=>x%2===0,keep:'even',no:'odd',grp:'the evens',rest:'the odds'},neg:{f:x=>x<0,keep:'negative',no:'not negative',grp:'the negatives',rest:'the rest'}};
B.rw=(el,cfg,ctx)=>{
  const chal=cfg.mode==='chal',SC=chal?cfg.scen:[{arr:cfg.arr,kind:cfg.kind||'two',rule:cfg.rule}];
  const box=h('div',{class:'board'},h('div',{class:'cap'},cfg.title||'Read pointer and write pointer'),cfg.intro?h('p',{html:cfg.intro}):null);el.append(box);
  const tabs=h('div',{class:'tabs'}),main=h('div'),passed={};
  const play=k=>{const S=SC[k],A=S.arr.slice(),n=A.length,three=S.kind==='three',R=RWR[S.rule||'nonzero'];
    let r=0,w=0,lo=0,mid=0,hi=n-1,fin=false,unjust=0,moves=0,hintOn=false;
    if(chal)tabs.querySelectorAll('button').forEach((x,j)=>x.classList.toggle('on',j===k));main.innerHTML='';
    const view=h('div'),line=h('p'),acts=h('div',{class:'rwacts'}),info=h('p',{class:'small muted'}),tl=h('ul',{class:'tests'}),coach=h('div',{class:'coach'});
    const say=(t,c)=>{coach.className='coach '+(c||'');coach.innerHTML=t};
    const goal=three?A.slice().sort((a,b)=>a-b):[...S.arr.filter(R.f),...S.arr.filter(x=>!R.f(x))];
    const grouped=()=>three?A.every((v,j)=>j===0||A[j-1]<=v):A.every((v,j)=>j===0||!(R.f(v)&&!R.f(A[j-1])));
    const draw=()=>{view.innerHTML='';
      view.append(h('div',{class:'cells lab ptrs'},A.map((v,j)=>{let lab='',pt='',c='cell';
        if(!fin){if(three){const t=[];if(j===lo)t.push('lo');if(j===mid)t.push('mid');if(j===hi)t.push('hi');lab=t.join(' ');if(j<lo)c+=' done0';else if(j>hi)c+=' done2';else if(j<mid)c+=' done1';if(j===mid)c+=' sel'}
          else{const t=[];if(j===w)t.push('w');if(j===r)t.push('r');lab=t.join(' ');if(j<w)c+=' donek';if(j===r)c+=' sel';if(j===w&&j!==r)c+=' hi'}}
        return h('div',{class:c},lab?h('span',{class:'pt'},lab):null,v,h('small',{},j))})));
      line.innerHTML=fin?'':three?`mid reads <b>${A[mid]}</b>. Left of lo: 0s. From lo to mid − 1: 1s. Right of hi: 2s. From mid to hi: not read yet.`:`r reads <b>${A[r]}</b>. Left of w: ${R.grp}, finished.`;
      acts.innerHTML='';if(!fin){if(three)acts.append(
          h('button',{class:'btn',onclick:()=>mv3(0)},'Swap with lo, move lo and mid'),h('button',{class:'btn',onclick:()=>mv3(1)},'Leave it, move mid'),
          h('button',{class:'btn',onclick:()=>mv3(2)},'Swap with hi, move hi only'),h('button',{class:'btn',onclick:()=>mv3(3)},'Swap with hi, move hi and mid'));
        else acts.append(h('button',{class:'btn',onclick:()=>mv2(true)},'Keep: swap to w, move w and r'),h('button',{class:'btn',onclick:()=>mv2(false)},'Skip: move r'))}
      info.innerHTML=fin?'':`Moves: <b>${moves}</b>`;
      if(chal)testList(tl,[three?'0s first, then 1s, then 2s':`${R.grp[0].toUpperCase()+R.grp.slice(1)} first, then ${R.rest}`,'Every move follows the rule'],
        fin?[grouped()?'pass':'fail',unjust?'fail':'pass']:['wait',unjust?'fail':'wait'])};
    const finish=t=>{fin=true;const ok=grouped()&&!unjust;
      if(!chal){say(t,'good');ctx&&ctx.done&&ctx.done()}
      else if(ok){passed[k]=true;say(`<b>All tests pass.</b> ${t}`,'good');if(SC.every((_,j)=>passed[j])&&ctx&&ctx.done)ctx.done()}
      else say((three?'mid has passed hi. ':'r has read every number. ')+(grouped()?'The groups came out right, but some moves did not follow the rule.':'The groups are not in order.')+' Press Start over and try again.','bad');draw()};
    const mv2=keep=>{if(fin)return;const v=A[r],should=R.f(v);
      if(!chal&&keep!==should){say(should?`${v} is ${R.keep}, so it belongs with ${R.grp} on the left. Swap it to w = ${w}.`:`${v} is ${R.no}. Leave it: r moves on and w keeps waiting for the next one to keep.`,'bad');return}
      moves++;if(keep!==should)unjust++;let t;
      if(keep){const wv=A[w];[A[w],A[r]]=[A[r],A[w]];t=r===w?`${v} swapped with itself (r and w were on the same cell). w moves to ${w+1}.`:`${v} swapped with the ${wv} at w = ${w}. w moves to ${w+1}.`;w++}
      else t=`Skipped ${v}. w stays at ${w}, waiting.`;
      if(keep!==should)t=should?`${v} is ${R.keep}, so it should have gone to w. `+t:`${v} is ${R.no}, but it was moved to the left. `+t;
      r++;if(r>=n){finish(`r has read every number once: ${R.grp} are left of w = ${w}, ${R.rest} are after it. One pass, O(n) time, no extra array.`);return}
      say(t,keep!==should?'bad':'');draw()};
    const mv3=c=>{if(fin)return;const v=A[mid],right=v===0?0:v===1?1:2;
      if(!chal&&c!==right){say(c===3&&v===2?`The 2 goes to hi, but the number that comes back from hi has not been read yet. If mid moves on now, nobody ever reads it. Move hi only and read mid again.`
        :v===0?`A 0 belongs on the left. Swap it with lo. What comes back from lo is a 1 (or the same cell), already read, so mid can move too.`:v===1?`A 1 belongs in the middle zone, which grows from lo up to mid. It is already in place: just move mid.`:`A 2 belongs on the right. Swap it with hi and move hi in.`,'bad');return}
      moves++;if(c!==right)unjust++;let t;
      if(c===0){const x=A[lo];[A[lo],A[mid]]=[A[mid],A[lo]];t=lo===mid?`${v} stays where it is (lo and mid were on the same cell). lo and mid move.`:`${v} swapped with the ${x} at lo. lo and mid move.`;lo++;mid++}
      else if(c===1){t=`Left ${v} where it is. mid moves.`;mid++}
      else{const x=A[hi];[A[hi],A[mid]]=[A[mid],A[hi]];t=`${v} swapped with the ${x} at hi. hi moves in`+(c===3?' and so does mid.':`; mid stays, because ${x} has not been read yet.`);hi--;if(c===3)mid++}
      if(c!==right)t=(v===2&&c===3?`The ${A[mid-1]} that came back from hi was never read. `:`${v} needed a different move. `)+t;
      if(mid>hi){finish(`mid has passed hi: every number was read once, in one pass. 0s, then 1s, then 2s, with no counting and no extra array.`);return}
      say(t,c!==right?'bad':'');draw()};
    const hint=h('button',{class:'btn ghost small',onclick:()=>{if(fin)return;
      say(three?(A[mid]===2?'A 2 goes right, to hi. Think about the number that comes back: has anyone read it?':A[mid]===0?'A 0 goes left, to lo.':'A 1 is already in the middle zone.'):(R.f(A[r])?`${A[r]} is ${R.keep}: it belongs on the left, at w.`:`${A[r]} is ${R.no}: it stays where it is for now.`),'')}},'Hint');
    main.append(view,line,acts,info);if(chal)main.append(h('p',{class:'small muted',style:'margin-top:10px'},'Tests'),tl);
    main.append(coach,h('div',{class:'row',style:'margin-top:8px'},hint,h('button',{class:'btn ghost small',onclick:()=>play(k)},'Start over')));
    say(three?'Read the number at mid and pick the move. Each number is read once.':chal?`Put ${R.grp} first. For each number r reads, keep it or skip it.`:`r reads each number once. Keep a number that is ${R.keep} by swapping it to w; skip the others.`);draw()};
  if(chal){SC.forEach((c,x)=>tabs.append(h('button',{onclick:()=>play(x)},c.name)));box.append(tabs)}
  box.append(main);play(0)};

/* ===== Topic 8: container with most water ===== */
/* mode toy: tap any two walls. mode learn: walk with L and R (wrong moves blocked). mode chal: cfg.scen tabs with tests */
B.water=(el,cfg,ctx)=>{
  const mode=cfg.mode||'toy',chal=mode==='chal',SC=chal?cfg.scen:[{arr:cfg.arr}];
  const box=h('div',{class:'board'},h('div',{class:'cap'},cfg.title||'Container with most water'),cfg.intro?h('p',{html:cfg.intro}):null);el.append(box);
  const tabs=h('div',{class:'tabs'}),main=h('div'),passed={};
  const play=k=>{const H=SC[k].arr,n=H.length,mx=Math.max(...H),P=n*(n-1)/2;let best=0,bestPair=null,L=0,R=n-1,moves=0,settled=0,unjust=0,badSave=0,fin=false,sel=[],tried=new Set(),show=null;
    if(chal)tabs.querySelectorAll('button').forEach((x,j)=>x.classList.toggle('on',j===k));main.innerHTML='';
    let trueBest=0;for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)trueBest=Math.max(trueBest,(b-a)*Math.min(H[a],H[b]));
    const view=h('div'),line=h('p'),acts=h('div',{class:'row'}),info=h('p',{class:'small muted'}),tl=h('ul',{class:'tests'}),coach=h('div',{class:'coach'});
    const say=(t,c)=>{coach.className='coach '+(c||'');coach.innerHTML=t};
    const area=(a,b)=>(b-a)*Math.min(H[a],H[b]);
    const draw=()=>{view.innerHTML='';const pr=mode==='toy'?show:(fin?bestPair:[L,R]);
      const wrap=h('div',{class:'wbars'});
      if(pr){const [a,b]=pr,m=Math.min(H[a],H[b]);wrap.append(h('div',{class:'wwater',style:`left:${(a+.5)/n*100}%;width:${(b-a)/n*100}%;height:${m/mx*100}%`}))}
      H.forEach((v,j)=>{const on=pr&&(j===pr[0]||j===pr[1]),c='wcol'+(on?' on':'')+(mode!=='toy'&&!fin&&(j<L||j>R)?' gone':'')+(mode==='toy'&&sel.includes(j)?' on':'');
        const col=h(mode==='toy'?'button':'div',{class:c,'aria-label':`wall ${j}, height ${v}`},h('i',{style:`height:${v/mx*100}%`},h('b',{},v)),h('small',{},mode!=='toy'&&!fin?(j===L?'L':j===R?'R':j):j));
        if(mode==='toy')col.onclick=()=>tapT(j);wrap.append(col)});
      view.append(wrap);
      if(mode==='toy'){line.innerHTML=show?`Width ${show[1]-show[0]} × shorter wall ${Math.min(H[show[0]],H[show[1]])} = <b>${area(...show)}</b>`:'';info.innerHTML=`Pairs tried: <b>${tried.size}</b> of ${P}. Best so far: <b>${best}</b>.`;return}
      line.innerHTML=fin?'':`L = ${L}, R = ${R}. Width ${R-L} × shorter wall ${Math.min(H[L],H[R])} = <b>${area(L,R)}</b>.`+(chal?'':` Best so far: <b>${Math.max(best,area(L,R))}</b>.`);
      acts.innerHTML='';if(!fin){acts.append(h('button',{class:'btn',onclick:()=>mv('L')},'Move L →'),h('button',{class:'btn',onclick:()=>mv('R')},'← Move R'));if(chal)acts.append(h('button',{class:'btn',onclick:save},'Save as best'))}
      info.innerHTML=`Moves: <b>${moves}</b> · Pairs settled: <b>${settled}</b> of ${P}`+(chal?` · Saved best: <b>${best||'none'}</b>`:'');
      if(chal)testList(tl,['Save the largest area there is','Every move drops the shorter wall','Save only an area that beats the saved best'],
        fin?[best===trueBest?'pass':'fail',unjust?'fail':'pass',badSave?'fail':'pass']:['wait',unjust?'fail':'wait',badSave?'fail':'wait'])};
    const tapT=j=>{if(sel.includes(j)){sel=sel.filter(x=>x!==j);draw();return}sel.push(j);if(sel.length<2){draw();return}
      const [a,b]=sel.slice().sort((x,y)=>x-y);sel=[];show=[a,b];tried.add(a+','+b);const ar=area(a,b),nb=ar>best;if(nb)best=ar;
      say(`Walls ${a} and ${b}: the water stops at the shorter wall, ${Math.min(H[a],H[b])}, across a width of ${b-a}. Area ${ar}${nb&&tried.size>1?', a new best':''}.`+(tried.size>=3?` Checking every pair would take ${P} tries here.`:''),'');
      draw();if(tried.size>=3&&ctx&&ctx.done)ctx.done()};
    const finish=t=>{fin=true;
      if(!chal){bestPair=bestPair||[0,n-1];say(t,'good');ctx&&ctx.done&&ctx.done()}
      else{const ok=best===trueBest&&!unjust&&!badSave;if(ok){passed[k]=true;if(SC.every((_,j)=>passed[j])&&ctx&&ctx.done)ctx.done()}
        say(ok?`<b>All tests pass.</b> Best area ${best}, found with ${moves} moves instead of ${P} pairs.`:(best!==trueBest?`The largest area here is ${trueBest}, and you saved ${best||'none'}. `:'')+(unjust?'Some moves dropped the taller wall. ':'')+(badSave?'Some saves did not beat the saved best. ':'')+'Press Start over and try again.',ok?'good':'bad')}draw()};
    const mv=d=>{if(fin)return;const a=area(L,R),hl=H[L],hr=H[R],shortL=hl<hr,eq=hl===hr;
      if(!chal&&!eq&&((d==='L')!==shortL)){const s=shortL?L:R,t=shortL?R:L;
        say(`The ${H[t]} wall is the taller one. Keep the ${H[s]} wall and any partner closer in: the width shrinks and the water still cannot rise above ${H[s]}. So the ${H[s]} wall can never beat ${a}. Drop the shorter wall: move ${shortL?'L':'R'}.`,'bad');return}
      if(!chal&&a>best){best=a;bestPair=[L,R]}
      moves++;settled+=R-L;const wrong=!eq&&((d==='L')!==shortL);if(wrong)unjust++;
      const s=d==='L'?L:R;let t=wrong?`The ${H[s]} wall is the taller one. Dropping it can lose the best container: the shorter ${Math.min(hl,hr)} wall was the limit, not this one.`
        :R-L===1?`L and R were neighbours, so that was the last pair: ${a}.`:eq?`Both walls are ${hl}. Each pair with either wall and a closer partner is narrower and no taller than ${hl}, so either can go.`:`The ${H[s]} wall is the shorter one. Every container with it and a closer partner is narrower and no taller, so it can never beat ${a}. Dropped.`;
      d==='L'?L++:R--;
      if(!chal&&R-L===1){const a2=area(L,R);if(a2>best){best=a2;bestPair=[L,R]}moves++;settled++;L=R;t+=` Now L and R are neighbours: the last pair holds ${a2}.`}
      if(L>=R){finish(chal?t:`${t} Best area <b>${best}</b>, with ${moves} moves instead of ${P} pairs. Each move settled every pair that uses the dropped wall.`);return}
      say(t,wrong?'bad':'');draw()};
    const save=()=>{if(fin)return;const a=area(L,R);if(a<=best){badSave++;say(`${a} does not beat the saved best, ${best}. Not saved.`,'bad');draw();return}best=a;say(`Saved ${a} as the best so far.`,'good');draw()};
    const hint=h('button',{class:'btn ghost small',onclick:()=>{if(fin||mode==='toy')return;
      say(chal&&area(L,R)>best?`${area(L,R)} beats the saved best${best?` (${best})`:''}. Save it before you move.`:`Which wall limits the water? Keeping it can only give a narrower container that is no taller.`,'')}},'Hint');
    main.append(view,line,acts,info);if(chal)main.append(h('p',{class:'small muted',style:'margin-top:10px'},'Tests'),tl);
    main.append(coach);if(mode!=='toy')main.append(h('div',{class:'row',style:'margin-top:8px'},hint,h('button',{class:'btn ghost small',onclick:()=>play(k)},'Start over')));
    say(mode==='toy'?'Tap any two walls to see the water between them.':chal?'Start with the widest container. Save an area when it beats your saved best, then drop one wall.':'Start with the widest container, L and R at the two ends. Which wall do you drop?');draw()};
  if(chal){SC.forEach((c,x)=>tabs.append(h('button',{onclick:()=>play(x)},c.name)));box.append(tabs)}
  box.append(main);play(0)};

/* segment recap: flashcards. cfg.cards=[{part, front, back}]. Tap to flip, then Knew it / Not yet; a Not-yet card comes back once at the end. */
B.flash=(el,cfg,ctx)=>{
  const C=cfg.cards,box=h('div',{class:'board'},h('div',{class:'cap'},cfg.title||'Recap'),cfg.intro?h('p',{html:cfg.intro}):null);el.append(box);
  const main=h('div');box.append(main);
  /* The deck's place is saved in mem.deck[key] by card id (the v2 progress format), so adding, removing or
     reordering cards keeps a learner's place: new cards join the end of the first pass, removed ones are skipped. */
  const DK=cfg.key||'deck',ids=C.map((c,i)=>c.id||String(i)),ix=Object.fromEntries(ids.map((x,i)=>[x,i]));
  const toIds=o=>({q:o.q.map(i=>ids[i]),back:o.back.map(i=>ids[i]),miss:o.miss.map(i=>ids[i]),knew:o.knew,pos:o.pos,n:C.length});
  const fit=o=>{/* ids back to positions in today's deck */
    const n=o.n||C.length,has=x=>x in ix,F=o.q.slice(0,n),R=o.q.slice(n),Fk=F.filter(has),add=ids.filter(x=>!Fk.includes(x));
    let pos,Rk;if(o.pos<=n){pos=F.slice(0,o.pos).filter(has).length;Rk=R.filter(has)}
    else{pos=Fk.length;Rk=R.slice(o.pos-n).filter(has);if(!add.length)pos=Fk.length}
    return {q:Fk.concat(add,Rk).map(x=>ix[x]),back:(o.back||[]).filter(has).map(x=>ix[x]),miss:(o.miss||[]).filter(has).map(x=>ix[x]),knew:o.knew||0,pos}};
  const same=o=>(o.n||C.length)===C.length&&o.q.slice(0,C.length).every(x=>x in ix);
  const load=()=>{const o=mem.deck&&mem.deck[DK];if(!o||!Array.isArray(o.q))return null;const st=fit(o);st.hist=same(o)?(o.hist||[]).map(fit):[];return st};
  const play=(fresh,hist0)=>{const st=!fresh&&load();let q=st?st.q:C.map((_,i)=>i),back=new Set(st?st.back:[]),miss=new Set(st?st.miss:[]),knew=st?st.knew:0,pos=st?st.pos:0,flip=false,hist=hist0||(st&&st.hist)||[];
    const snap=()=>({q:q.slice(),back:[...back],miss:[...miss],knew,pos});
    const keep=()=>{mem.deck=mem.deck||{};mem.deck[DK]={...toIds(snap()),hist:hist.slice(-20).map(toIds)};rawSave()};
    const undo=()=>{const h0=hist.pop();if(!h0)return;q=h0.q;back=new Set(h0.back);miss=new Set(h0.miss);knew=h0.knew;pos=h0.pos;flip=false;draw()};
    const tools=()=>{const u=h('button',{class:'btn ghost small',onclick:undo},'↶ Undo last card');if(!hist.length)u.disabled=true;
      return h('div',{class:'row ftools'},u,h('button',{class:'btn ghost small',onclick:()=>{hist.push(snap());play(true,hist)}},'Start over'))};
    const draw=()=>{main.innerHTML='';keep();
      if(pos>=q.length){const ms=[...miss];
        main.append(h('div',{class:'fdone'},h('div',{class:'fscore'},`${knew} / ${C.length}`),h('div',{},'knew it the first time')));
        if(ms.length){main.append(h('p',{class:'small muted'},'You marked these “Not yet”. Go back to their parts:'),h('ul',{class:'flashmiss'},ms.map(i=>h('li',{},h('a',{href:'#/p/'+C[i].part},C[i].part),' ',h('span',{html:C[i].front})))))}
        main.append(tools());
        ctx&&ctx.done&&ctx.done();return}
      const i=q[pos],c=C[i],again=pos>=C.length,left=q.length-pos;
      const fin=h('div',{class:'fin'},
        h('div',{class:'face front'},h('div',{class:'ftop'},h('span',{class:'flab'},again?'Again':'Question'),h('span',{class:'fpart'},c.part)),h('div',{class:'ftext'},h('div',{html:c.front})),h('div',{class:'fhint'},'Say it to yourself, then tap to flip ↻')),
        h('div',{class:'face back'},h('div',{class:'ftop'},h('span',{class:'flab'},'Answer'),h('a',{class:'fpart',href:'#/p/'+c.part,onclick:e=>e.stopPropagation()},'Open '+c.part)),h('div',{class:'ftext'},h('div',{html:c.back}))));
      const card=h('div',{class:'fcard',role:'button',tabindex:'0','aria-label':'Flip the card'},fin);
      const deck=h('div',{class:'fdeck'+(left>2?' d2':left>1?' d1':'')},card);
      const acts=h('div',{class:'frow'});
      const go=(ok)=>{hist.push(snap());if(ok){if(!again)knew++}else{miss.add(i);if(!back.has(i)){back.add(i);q.push(i)}}
        card.classList.add(ok?'outR':'outL');setTimeout(()=>{pos++;flip=false;draw()},matchMedia('(prefers-reduced-motion: reduce)').matches?0:260)};
      const showActs=()=>{acts.innerHTML='';if(!flip){acts.append(h('button',{class:'btn fflip',onclick:doFlip},'Flip'));return}
        acts.append(h('button',{class:'btn fno',onclick:()=>go(false)},'✗ Not yet'),h('button',{class:'btn fyes',onclick:()=>go(true)},'✓ Knew it'))};
      const doFlip=()=>{flip=!flip;card.classList.toggle('flipped',flip);showActs()};
      card.onclick=doFlip;card.onkeydown=e=>{if(e.key===' '||e.key==='Enter'){e.preventDefault();doFlip()}};
      const done=Math.min(pos,C.length);
      main.append(h('div',{class:'fprog'},h('div',{class:'fbar'},h('i',{style:`width:${done/C.length*100}%`})),h('span',{class:'small muted'},again?`Again ${pos-C.length+1} of ${q.length-C.length}`:`${pos+1} / ${C.length}`)),deck,acts,tools());
      showActs()};
    draw()};
  play(false)};

/* shared: board is shown but locked until the prediction is answered (or skipped) */
function gate(box,predict,targets,init){
  if(!predict){box.append(...targets);init();return}
  const pr=h('div');box.append(pr,...targets);init();targets.forEach(t=>t.classList.add('locked'));
  const sk=h('button',{class:'btn ghost small',style:'margin-top:8px'},'Skip and just play');
  const unlock=()=>{targets.forEach(t=>t.classList.remove('locked'));sk.remove()};
  sk.onclick=()=>{pr.remove();unlock()};
  ask(pr,predict.q,predict.o,predict.a,predict.why,()=>unlock());pr.append(h('p',{class:'small muted'},'The board below unlocks when you answer, or skip.'),sk)}

/* 13. slider toy: two growth functions at a chosen N */
const FN={'1000N':n=>1000*n,'N2':n=>n*n,'50NlogN':n=>50*n*Math.log2(n)};
B.slider=(el,cfg,ctx)=>{
  const [fa,fb]=cfg.fns,A=FN[fa.k],Bf=FN[fb.k];let x=1;
  const box=h('div',{class:'board'},h('div',{class:'cap'},'Try it: slide N'),h('p',{html:cfg.goal}));
  const sl=h('input',{type:'range',class:'slider',min:0,max:7,step:0.05,value:1}),nl=h('p'),bars=h('div'),coach=h('div',{class:'coach'});
  const upd=()=>{const N=Math.round(Math.pow(10,x)),a=A(N),b=Bf(N),m=Math.max(a,b);nl.innerHTML=`N = <b>${fmt(N)}</b>`;
    bars.innerHTML='';[[fa,a],[fb,b]].forEach(([f,v])=>bars.append(h('div',{class:'cmp'},h('div',{class:'lab'},h('span',{},f.name+'  ('+f.f+')'),h('b',{},fmtC(v))),h('div',{class:'tr'},h('i',{style:`width:${v/m*100}%`})))));
    if(a===b){coach.className='coach good';coach.innerHTML=`<b>A tie.</b> Both do ${fmt(a)} steps at N = ${fmt(N)}. This is the flip point: below it ${fb.name} is cheaper, above it ${fa.name} is.`;ctx&&ctx.done&&0}
    else{const bigger=a>b?fa:fb,smaller=a>b?fb:fa,r=Math.max(a,b)/Math.min(a,b);coach.className='coach';coach.innerHTML=`${bigger.name} does <b>${r>=10?fmt(r)+'×':r.toFixed(1)+'×'}</b> more work than ${smaller.name}.`}};
  sl.oninput=()=>{x=+sl.value;upd()};box.append(nl,sl,bars,coach);el.append(box);upd();
};

/* 14. challenge: pick the cheapest algorithm for each job */
B.jobs=(el,cfg,ctx)=>{
  const algos=cfg.algos.map(a=>({...a,fn:FN[a.k]})),jobs=cfg.jobs;
  const box=h('div',{class:'board'},h('div',{class:'cap'},cfg.title),...cfg.intro.map(t=>h('p',{html:t})));el.append(box);
  const main=h('div'),tl=h('ul',{class:'tests'}),coach=h('div',{class:'coach'}),sc=h('p',{class:'small muted'}),pick={};
  const best=n=>algos.reduce((p,q)=>q.fn(n)<p.fn(n)?q:p);
  const flip=(f,g,lo,hi)=>{for(let i=0;i<60;i++){const m=(lo+hi)/2;(f(m)<g(m))?(lo=m):(hi=m)}return Math.round(hi)};
  const draw=()=>{tl.innerHTML='';let pass=0;jobs.forEach((n,i)=>{const st=pick[i]==null?'wait':(pick[i]===best(n).id?'pass':'fail');if(st==='pass')pass++;tl.append(h('li',{class:st},h('span',{class:'ic'},{pass:'✓',fail:'✗',wait:'○'}[st]),`Job ${i+1} (N = ${fmt(n)}) uses the fewest steps`))});sc.textContent=`${pass} of ${jobs.length} tests passing`;
    if(pass===jobs.length){const f1=flip(n=>algos[1].fn(n),n=>algos[2].fn(n),20,5000),f2=Math.pow(2,20);coach.className='coach good';coach.innerHTML=`<b>All pass.</b> No single algorithm is best everywhere. ${algos[1].name} (${algos[1].f}) wins below about N = ${fmt(f1)}, ${algos[2].name} (${algos[2].f}) in the middle, and ${algos[0].name} (${algos[0].f}) from about N = ${fmt(f2)}. The formula that grows fastest, N², is the cheapest for small jobs and by far the worst for large ones. That flip is what order of growth is about.`;ctx&&ctx.done&&ctx.done()}};
  jobs.forEach((n,i)=>{const row=h('div',{class:'job'}),info=h('p',{class:'small'});row.append(h('div',{html:`<b>Job ${i+1}:</b> N = ${fmt(n)} items`}));const bs=h('div',{class:'row',style:'margin:6px 0'});
    algos.forEach(a=>{const b=h('button',{class:'btn small',onclick:()=>{pick[i]=a.id;[...bs.children].forEach(x=>x.classList.toggle('sel',x===b));const v=a.fn(n),bt=best(n);
      info.innerHTML=`${a.name} (${a.f}) takes <b>${fmt(v)}</b> steps, about ${(v/1e8<0.001?'instant':v/1e8<60?(v/1e8).toFixed(2)+' s':(v/1e8/3600).toFixed(1)+' hours')} at 10⁸ steps per second.`;
      if(a.id===bt.id){coach.className='coach good';coach.innerHTML=`Job ${i+1}: ${a.name} is the cheapest here.`}else{coach.className='coach bad';coach.innerHTML=`Job ${i+1}: ${bt.name} (${bt.f}) needs only ${fmt(bt.fn(n))} steps. ${a.name} needs ${fmt(v)}.`}draw()}},`${a.name}: ${a.f}`);bs.append(b)});
    row.append(bs,info);main.append(row)});
  const hint=h('button',{class:'btn ghost small',onclick:()=>{coach.className='coach';coach.innerHTML='Do not guess from the shape of the formula. Put this job\'s N into each formula and compare the three numbers.'}},'Hint');
  main.append(h('p',{class:'small muted',style:'margin-top:10px'},'Tests'),tl,sc,coach,h('div',{class:'row',style:'margin-top:8px'},hint));
  gate(box,cfg.predict,[main],draw);
};

/* 15. challenge: compute addresses */
B.addrchal=(el,cfg,ctx)=>{
  const box=h('div',{class:'board'},h('div',{class:'cap'},cfg.title),...cfg.intro.map(t=>h('p',{html:t})));el.append(box);
  const main=h('div'),strip=h('div'),tl=h('ul',{class:'tests'}),coach=h('div',{class:'coach'}),sc=h('p',{class:'small muted'}),state=cfg.tasks.map(()=>'wait');
  let hl=null,size=16;
  const drawStrip=()=>{strip.innerHTML='';strip.append(h('div',{class:'cells lab'},Array.from({length:10},(_,i)=>h('div',{class:'cell'+(i===hl?' hi':'')},'',h('small',{},i)))),h('p',{class:'small muted'},`Start address ${cfg.base}. Each element takes ${size} bytes.`))};
  const draw=()=>{sc.textContent=`${state.filter(x=>x==='pass').length} of ${state.length} tests passing`;if(state.every(x=>x==='pass')&&ctx&&ctx.done)ctx.done()};
  cfg.tasks.forEach((T,i)=>{const li=h('li',{class:'wait',style:'flex-wrap:wrap'}),ic=h('span',{class:'ic'},'○'),inp=h('input',{class:'numin',type:'text',inputmode:'numeric',placeholder:'answer'}),go=h('button',{class:'btn small'},'Check');
    const set=st=>{state[i]=st;li.className=st;ic.textContent={pass:'✓',fail:'✗',wait:'○'}[st]};
    go.onclick=()=>{const v=parseInt(inp.value.trim(),10);if(isNaN(v))return;size=T.size;
      if(v===T.a){set('pass');hl=T.hl;coach.className='coach good';coach.innerHTML=T.ok}else{set('fail');const d=T.wrong&&T.wrong[v];coach.className='coach bad';coach.innerHTML=d||'Not quite. Remember: address = start + index × size, and the first index is 0.'}drawStrip();draw()};
    li.append(ic,h('span',{style:'flex:1;min-width:60%',html:T.q}),h('div',{class:'row',style:'width:100%;margin-left:30px'},inp,go));tl.append(li)});
  const hint=h('button',{class:'btn ghost small',onclick:()=>{coach.className='coach';coach.innerHTML='The computer does not count boxes. It multiplies: <b>start + index × size</b>. To go back from an address to an index, subtract the start and divide by the size.'}},'Hint');
  main.append(strip,h('p',{class:'small muted',style:'margin-top:10px'},'Tests'),tl,sc,coach,h('div',{class:'row',style:'margin-top:8px'},hint));
  gate(box,cfg.predict,[main],()=>{drawStrip();draw()});
};

/* 16. families table without the prediction (reference table) */
/* 17. mystery programs: identify the growth family from how steps change when N doubles */
B.mystery=(el,cfg,ctx)=>{
  const M=[{n:'Mystery 1',f:n=>5*Math.log2(n)+20,fam:'log N'},{n:'Mystery 2',f:n=>40*n+500,fam:'N'},{n:'Mystery 3',f:n=>3*n*Math.log2(n),fam:'N log N'},{n:'Mystery 4',f:n=>n*n/2+10*n,fam:'N²'}];
  const FAM=['log N','N','N log N','N²','2^N'],say={'log N':'Doubling N adds only a few steps. That is logarithmic growth.','N':'Doubling N doubles the steps. That is linear growth.','N log N':'Doubling N a bit more than doubles the steps. That is N log N.','N²':'Doubling N makes the steps four times bigger. That is quadratic growth.','2^N':'The steps explode.'};
  const box=h('div',{class:'board'},h('div',{class:'cap'},cfg.title),...cfg.intro.map(t=>h('p',{html:t})));el.append(box);
  const st=M.map(()=>({n:1024,rows:[],res:'wait'}));st.forEach((s,i)=>s.rows.push({n:1024,v:M[i].f(1024),r:null}));
  const tabs=h('div',{class:'tabs'}),main=h('div'),view=h('div'),acts=h('div',{class:'row'}),fams=h('div',{class:'row',style:'margin:8px 0'}),coach=h('div',{class:'coach'}),tl=h('ul',{class:'tests'}),sc=h('p',{class:'small muted'});let k=0;
  const draw=()=>{const s=st[k];tabs.querySelectorAll('button').forEach((b,x)=>b.classList.toggle('on',x===k));
    view.innerHTML='';view.append(h('table',{class:'tbl wrap num'},h('tr',{},h('th',{},'N'),h('th',{},'N grew'),h('th',{},'Steps'),h('th',{},'Steps grew')),s.rows.slice(-6).map(r=>h('tr',{},h('td',{},fmtC(r.n)),h('td',{},r.m?'× '+r.m:''),h('td',{},fmtC(r.v)),h('td',{},r.r==null?'':'× '+r.r.toFixed(2))))));
    tl.innerHTML='';st.forEach((x,i)=>tl.append(h('li',{class:x.res},h('span',{class:'ic'},{pass:'✓',fail:'✗',wait:'○'}[x.res]),`${M[i].n}: name its growth family`)));
    const p=st.filter(x=>x.res==='pass').length;sc.textContent=`${p} of ${M.length} tests passing`;if(p===M.length&&ctx&&ctx.done)ctx.done()};
  const grow=m=>{const s=st[k],n=s.rows[s.rows.length-1].n*m,v=M[k].f(n),pv=s.rows[s.rows.length-1].v;s.rows.push({n,v,r:v/pv,m});draw()};
  acts.append(h('button',{class:'btn',onclick:()=>grow(2)},'Double N'),h('button',{class:'btn',onclick:()=>grow(10)},'Make N ten times bigger'),h('button',{class:'btn ghost small',onclick:()=>{st[k].rows=[{n:1024,v:M[k].f(1024),r:null}];draw()}},'Reset N'));
  FAM.forEach(f=>fams.append(h('button',{class:'btn small',onclick:()=>{const s=st[k],last=s.rows[s.rows.length-1];
    if(s.rows.length<2){coach.className='coach';coach.innerHTML='Grow N first: press Double N a few times and watch the last column. Then name the family.';return}
    if(f===M[k].fam){s.res='pass';coach.className='coach good';coach.innerHTML=`Yes, ${f}. ${say[f]}`}
    else{s.res='fail';coach.className='coach bad';coach.innerHTML=last.m===10?`Not ${f}. When N grew ×10, the steps grew × ${last.r.toFixed(2)}. For N ×10: barely moves means log N, about × 10 means N, a bit over × 10 means N log N, about × 100 means N².`:`Not ${f}. When N doubled, the steps grew × ${last.r.toFixed(2)}. For N ×2: barely moves means log N, about × 2 means N, a bit over × 2 means N log N, about × 4 means N².`}draw()}},f)));
  const hint=h('button',{class:'btn ghost small',onclick:()=>{coach.className='coach';coach.innerHTML='Double N several times and ignore the exact step counts. Only the last column matters: how many times bigger do the steps get when N doubles?'}},'Hint');
  M.forEach((m,i)=>tabs.append(h('button',{onclick:()=>{k=i;coach.className='coach';coach.innerHTML='';draw()}},m.n)));
  main.append(tabs,view,acts,h('p',{class:'small muted',style:'margin-top:10px'},'Which family is it?'),fams,h('p',{class:'small muted'},'Tests'),tl,sc,coach,h('div',{class:'row',style:'margin-top:8px'},hint));
  gate(box,cfg.predict,[main],draw);
};

/* 18. toy: read marks[i] */
B.idx=(el,cfg)=>{
  const A=cfg.arr,name=cfg.var,n=A.length;let sel=null;const box=h('div',{class:'board'},h('div',{class:'cap'},'Try it: read '+name+'[i]'),h('p',{html:cfg.goal}));
  const view=h('div'),bs=h('div',{class:'row'}),coach=h('div',{class:'coach'});
  const draw=()=>{view.innerHTML='';view.append(h('div',{class:'cells lab'},A.map((v,i)=>h('div',{class:'cell'+(i===sel?' hi':'')},v,h('small',{},i)))))};
  for(let i=0;i<=n+1;i++)bs.append(h('button',{class:'btn small',onclick:()=>{sel=i<n?i:null;draw();if(i<n){coach.className='coach';coach.innerHTML=`<code>${name}[${i}]</code> is <b>${A[i]}</b>. That is the box with ${i} box${i===1?'':'es'} before it.`}else{coach.className='coach bad';coach.innerHTML=`<code>${name}[${i}]</code> fails: there is no box ${i}. ${name} has ${n} boxes, so the valid indexes are 0 to ${n-1}. Python and Java stop with an error. C++ does not check, and reads whatever happens to be in memory, which is worse.`}}},`${name}[${i}]`));
  box.append(view,h('p',{class:'small muted'},'Pick an index:'),bs,coach);el.append(box);draw();
};

/* 19. challenge: a list of mixed tasks (choice or number) */
B.tasks=(el,cfg,ctx)=>{
  const box=h('div',{class:'board'},h('div',{class:'cap'},cfg.title),...cfg.intro.map(t=>h('p',{html:t})));el.append(box);
  const main=h('div'),strip=h('div'),tl=h('ul',{class:'tests'}),coach=h('div',{class:'coach'}),sc=h('p',{class:'small muted'}),state=cfg.tasks.map(()=>'wait');let hl=null;
  const A=cfg.arr?cfg.arr.slice():null,grown={};const drawStrip=()=>{strip.innerHTML='';if(A)strip.append(h('div',{class:'cells lab'},A.map((v,i)=>h('div',{class:'cell'+(i===hl?' hi':'')},v,h('small',{},i)))))};
  const draw=()=>{sc.textContent=`${state.filter(x=>x==='pass').length} of ${state.length} tests passing`;if(state.every(x=>x==='pass')&&ctx&&ctx.done)ctx.done()};
  cfg.tasks.forEach((T,i)=>{const li=h('li',{class:'wait',style:'flex-wrap:wrap'}),ic=h('span',{class:'ic'},'○');
    const set=st=>{state[i]=st;li.className=st;ic.textContent={pass:'✓',fail:'✗',wait:'○'}[st]};
    const verdict=(v,ok)=>{if(ok){set('pass');if(T.hl!=null)hl=T.hl;coach.className='coach good';coach.innerHTML=T.ok}else{set('fail');coach.className='coach bad';coach.innerHTML=(T.wrong&&T.wrong[v])||T.generic||'Not quite. Try again.'}drawStrip();draw()};
    li.append(ic,h('span',{style:'flex:1;min-width:60%',html:T.q}));const row=h('div',{class:'row',style:'width:100%;margin:6px 0 0 30px'});
    const needGrow=()=>{if(T.grow!=null&&!grown[i]){coach.className='coach bad';coach.innerHTML='Press “Add a student” first, then answer.';return true}return false};
    if(T.type==='num'){const inp=h('input',{class:'numin',type:'text',inputmode:'numeric',placeholder:'answer'}),go=h('button',{class:'btn small'},'Check');go.onclick=()=>{if(needGrow())return;const v=parseInt(inp.value.trim(),10);if(!isNaN(v))verdict(String(v),v===T.a)};row.append(inp,go)}
    else T.opts.forEach(o=>row.append(h('button',{class:'btn small',onclick:()=>{if(!needGrow())verdict(o,o===T.a)}},o)));
    if(T.grow!=null){const g=h('button',{class:'btn small',onclick:()=>{if(!grown[i]){grown[i]=1;A.push(T.grow);drawStrip();coach.className='coach';coach.innerHTML='Added. The array has one more box now.'}}},'Add a student');row.prepend(g)}
    li.append(row);tl.append(li)});
  const hint=h('button',{class:'btn ghost small',onclick:()=>{coach.className='coach';coach.innerHTML=cfg.hint}},'Hint');
  main.append(strip,h('p',{class:'small muted',style:'margin-top:10px'},'Tests'),tl,sc,coach,h('div',{class:'row',style:'margin-top:8px'},hint));
  gate(box,cfg.predict,[main],()=>{drawStrip();draw()});
};

/* 20. toy: find a value by looking at boxes; a sorted array lets one look cross out many */
B.looktoy=(el,cfg,ctx)=>{
  const T=cfg.target,box=h('div',{class:'board'},h('div',{class:'cap'},'Try it: find '+T),h('p',{html:`Find <b>${T}</b> with as few looks as you can. Tap a box to look inside it.`}));
  const tabs=h('div',{class:'tabs'}),view=h('div'),info=h('p',{class:'small muted'}),coach=h('div',{class:'coach'});box.append(tabs,view,info,coach);el.append(box);
  let mode='unsorted',A,seen,gone,looks,done;
  const reset=()=>{A=cfg[mode];seen=A.map(()=>false);gone=A.map(()=>false);looks=0;done=false;coach.innerHTML='';coach.className='coach';draw();[...tabs.children].forEach(x=>x.classList.toggle('on',x.dataset.m===mode))};
  const draw=()=>{view.innerHTML='';view.append(h('div',{class:'cells'},A.map((v,i)=>h('button',{class:'cell'+(gone[i]?' dim':'')+(seen[i]&&v===T?' hi':''),onclick:()=>look(i)},seen[i]?v:'?'))));info.textContent=`Looks so far: ${looks}. Boxes crossed out: ${gone.filter(x=>x).length} of ${A.length}.`};
  const look=i=>{if(gone[i]||done)return;looks++;seen[i]=true;const v=A[i];
    if(v===T){done=true;gone[i]=false;coach.className='coach good';coach.innerHTML=mode==='sorted'?`Found ${T} in <b>${looks}</b> look${looks>1?'s':''}. Halving each time, ${A.length} numbers need at most ${Math.ceil(Math.log2(A.length+1))} looks.`:`Found ${T} in <b>${looks}</b> look${looks>1?'s':''}. In the worst case you would look inside all ${A.length} boxes.`;ctx&&ctx.done&&ctx.done()}
    else if(mode==='sorted'){let c=0;if(v<T){for(let k=0;k<=i;k++){if(!gone[k])c++;gone[k]=true}coach.innerHTML=`${v} is less than ${T}, and the array is sorted, so this box and everything to its left are too small. <b>Crossed out ${c}.</b>`}else{for(let k=i;k<A.length;k++){if(!gone[k])c++;gone[k]=true}coach.innerHTML=`${v} is more than ${T}, and the array is sorted, so this box and everything to its right are too big. <b>Crossed out ${c}.</b>`}coach.className='coach'}
    else{gone[i]=true;coach.className='coach';coach.innerHTML=`${v} is not ${T}. The array is not sorted, so this tells you nothing about the other boxes. Only this one is crossed out.`}
    draw()};
  ['unsorted','sorted'].forEach(m=>tabs.append(h('button',{'data-m':m,onclick:()=>{mode=m;reset()}},m==='sorted'?'Sorted array':'Unsorted array')));
  box.append(h('div',{class:'row',style:'margin-top:8px'},h('button',{class:'btn ghost small',onclick:reset},'Start over')));reset();
};

/* 21. toy: shifting, one element at a time, with an empty box */
B.shift=(el,cfg)=>{
  const SC=[
    {name:'Insert 35 (sorted)',init:[10,20,30,40,50,60,null],steps:[
      {t:'The array is sorted, so 35 belongs between 30 and 40. There is one empty box at the end. Everything from 40 onward has to move right to open a gap, <b>starting with the last element</b>.',a:[10,20,30,40,50,60,null],hi:[]},
      {t:'60 moves into the empty box. The gap is now where 60 was.',a:[10,20,30,40,50,null,60],hi:[6]},
      {t:'50 moves into the gap.',a:[10,20,30,40,null,50,60],hi:[5]},
      {t:'40 moves into the gap. The gap is now exactly where 35 belongs.',a:[10,20,30,null,40,50,60],hi:[4]},
      {t:'35 goes into the gap. <b>3 elements moved.</b> The further left the insert, the more elements move.',a:[10,20,30,35,40,50,60],hi:[3]}]},
    {name:"Insert 35 (order doesn't matter)",init:[40,10,60,20,50,30,null],steps:[
      {t:'Order does not matter here, and there is an empty box at the end.',a:[40,10,60,20,50,30,null],hi:[]},
      {t:'35 goes straight into the empty box. <b>0 elements moved.</b> This is why inserting into an unsorted array is O(1).',a:[40,10,60,20,50,30,35],hi:[6]}]},
    {name:'Delete 20',init:[10,20,30,40,50,60],steps:[
      {t:'We want to delete 20 from the array.',a:[10,20,30,40,50,60],hi:[]},
      {t:'Remove 20. That leaves a gap in the middle, and arrays cannot have a gap in the middle.',a:[10,null,30,40,50,60],hi:[1]},
      {t:'30 moves left into the gap, starting with the element <b>right after the gap</b>.',a:[10,30,null,40,50,60],hi:[1]},
      {t:'40 moves left.',a:[10,30,40,null,50,60],hi:[2]},
      {t:'50 moves left.',a:[10,30,40,50,null,60],hi:[3]},
      {t:'60 moves left. The gap is now at the end, so the array is one shorter. <b>4 elements moved.</b>',a:[10,30,40,50,60,null],hi:[4]}]}];
  let k=0,s=0;const box=h('div',{class:'board'},h('div',{class:'cap'},'Try it: watch the elements shift'));
  const tabs=h('div',{class:'tabs'}),view=h('div'),coach=h('div',{class:'coach'}),info=h('p',{class:'small muted'}),nx=h('button',{class:'btn pri'},'Next step');
  box.append(tabs,view,info,coach,h('div',{class:'row',style:'margin-top:8px'},nx,h('button',{class:'btn ghost small',onclick:()=>{s=0;draw()}},'Start over')));el.append(box);
  const draw=()=>{const S=SC[k].steps[s];tabs.querySelectorAll('button').forEach((b,i)=>b.classList.toggle('on',i===k));
    view.innerHTML='';view.append(h('div',{class:'cells lab'},S.a.map((v,i)=>h('div',{class:'cell'+(v==null?' gap':'')+(S.hi.includes(i)?' hi':'')},v==null?'':v,h('small',{},i)))));
    coach.className='coach';coach.innerHTML=S.t;info.textContent=`Step ${s} of ${SC[k].steps.length-1}`;nx.disabled=s>=SC[k].steps.length-1};
  nx.onclick=()=>{s++;draw()};
  SC.forEach((c,i)=>tabs.append(h('button',{onclick:()=>{k=i;s=0;draw()}},c.name)));draw();
};

/* 21b. challenge: do the shifting yourself */
B.shiftchal=(el,cfg,ctx)=>{
  const SC=[
    {name:'Insert 35 (sorted)',type:'ins',init:[10,20,30,40,50,60,null],val:35,best:3,goal:'Insert 35 so the array stays sorted. Tap an element to move it into the empty box next to it, then put 35 in the gap.',tests:['35 is in the right place (the array is still sorted)','You moved only 3 elements, the fewest possible']},
    {name:"Insert 35 (order doesn't matter)",type:'ins',init:[40,10,60,20,50,30,null],val:35,best:0,goal:'Insert 35. The order does not matter.',tests:['35 is in the array','You moved 0 elements']},
    {name:'Delete 20',type:'del',init:[10,20,30,40,50,60],val:20,best:4,goal:'Delete 20. Tap 20 to remove it, then tap elements to close the gap.',tests:['20 is gone and there is no gap in the middle','You moved only 4 elements, the fewest possible']}];
  const box=h('div',{class:'board'},h('div',{class:'cap'},cfg.title),...cfg.intro.map(t=>h('p',{html:t})));el.append(box);
  const tabs=h('div',{class:'tabs'}),main=h('div'),done={};
  const play=k=>{const C=SC[k];let a=C.init.slice(),moves=0,fin=false,removed=false;tabs.querySelectorAll('button').forEach((b,i)=>b.classList.toggle('on',i===k));main.innerHTML='';
    const view=h('div'),goal=h('p',{html:C.goal}),info=h('p',{class:'small muted'}),tl=h('ul',{class:'tests'}),coach=h('div',{class:'coach'}),put=h('button',{class:'btn pri'},'Put 35 in the gap');
    const gapAt=()=>a.indexOf(null);
    const res=()=>{if(!fin)return['wait','wait'];const vals=a.filter(x=>x!=null);let t1;
      if(C.type==='ins'){t1=vals.includes(C.val)&&(C.best===0||vals.every((x,i)=>i===0||vals[i-1]<=x))}else t1=!vals.includes(C.val)&&a.slice(0,-1).every(x=>x!=null)&&a[a.length-1]==null;
      return[t1?'pass':'fail',moves===C.best?'pass':'fail']};
    const draw=()=>{view.innerHTML='';view.append(h('div',{class:'cells lab'},a.map((v,i)=>(()=>{const bt=h('button',{class:'cell'+(v==null?' gap':''),onclick:()=>tap(i)},v==null?'':v,h('small',{},i));if(fin)bt.disabled=true;return bt})())));
      info.textContent=`Elements moved: ${moves}`;put.style.display=(C.type==='ins'&&!fin)?'inline-block':'none';
      const r=res();tl.innerHTML='';C.tests.forEach((t,i)=>tl.append(h('li',{class:r[i]},h('span',{class:'ic'},{pass:'✓',fail:'✗',wait:'○'}[r[i]]),t)));
      if(fin){done[k]=r.every(x=>x==='pass');if(Object.keys(done).length===SC.length&&Object.values(done).every(Boolean)&&ctx&&ctx.done)ctx.done()}};
    const say=(t,c)=>{coach.className='coach '+(c||'');coach.innerHTML=t};
    const tap=i=>{if(fin)return;const g=gapAt();
      if(C.type==='ins'){if(g>=0&&i===g-1){a[g]=a[i];a[i]=null;moves++;draw();say(`${a[g]} moved right into the gap.`)}else say('You can only move the element right next to the empty box, into the box. Start from the end.','bad')}
      else{if(!removed){if(a[i]===C.val){a[i]=null;removed=true;draw();say('20 is removed. There is now a gap in the middle. Tap the element right after the gap to move it left.')}else say(`That is ${a[i]}. Tap 20 to remove it.`,'bad')}
        else if(g>=0&&i===g+1){a[g]=a[i];a[i]=null;moves++;if(gapAt()===a.length-1){fin=true;draw();say(fin?(moves===C.best?`Done. The gap reached the end, so the array is one shorter. <b>${moves} elements moved</b>, the fewest possible.`:`Done, but you moved ${moves} elements.`):'','good')}else{draw();say(`${a[g]} moved left into the gap.`)}}
        else say('Tap the element right after the gap to move it left.','bad')}};
    put.onclick=()=>{const g=gapAt();a[g]=C.val;fin=true;draw();
      const vals=a.filter(x=>x!=null),sorted=vals.every((x,i)=>i===0||vals[i-1]<=x);
      if(C.best===0)say(moves===0?'35 went straight into the empty box. <b>0 elements moved.</b> When order does not matter, insert is O(1).':'You moved elements that did not need to move. With no order to keep, 35 can go straight into the empty box.',moves===0?'good':'bad');
      else if(!sorted)say('35 is not between 30 and 40, so the array is not sorted. Start over and keep shifting until the gap is where 35 belongs.','bad');
      else say(moves===C.best?`35 is in place. <b>${moves} elements moved</b>, the fewest possible.`:`35 is in place, but you moved ${moves} elements. Only the elements after 35's position need to move.`,moves===C.best?'good':'bad')};
    const hint=h('button',{class:'btn ghost small',onclick:()=>say(C.type==='ins'?'The empty box is at the end. The element next to it moves first, then the next one, until the gap is where the new number belongs.':'Remove the element, then move the elements after the gap left, one at a time, starting with the one right after the gap.')},'Hint');
    main.append(goal,view,info,put,h('p',{class:'small muted',style:'margin-top:10px'},'Tests'),tl,coach,h('div',{class:'row',style:'margin-top:8px'},hint,h('button',{class:'btn ghost small',onclick:()=>play(k)},'Start over')));draw()};
  SC.forEach((c,i)=>tabs.append(h('button',{onclick:()=>play(i)},c.name)));box.append(tabs,main);play(0);
};

/* 22. challenge: choose sorted, unsorted or neither for a workload */
B.workloads=(el,cfg,ctx)=>{
  const n=cfg.n,budget=1e8,U=j=>j.s*n+j.i+j.d*n,S=j=>j.s*Math.log2(n)+j.i*n+j.d*n;
  const tm=v=>{const t=v/1e8;return t<0.05?'instant':t<60?(t<10?t.toFixed(1):Math.round(t))+' s':t<3600?Math.round(t/60)+' min':(t/3600).toFixed(1)+' hours'};
  const right=j=>{const u=U(j),s=S(j);if(u>budget&&s>budget)return 'Neither is fast enough';return u<=s?'Unsorted array':'Sorted array'};
  const box=h('div',{class:'board'},h('div',{class:'cap'},cfg.title),...cfg.intro.map(t=>h('p',{html:t})));el.append(box);
  const main=h('div'),tl=h('ul',{class:'tests'}),coach=h('div',{class:'coach'}),sc=h('p',{class:'small muted'}),state=cfg.jobs.map(()=>'wait');
  const draw=()=>{tl.innerHTML='';cfg.jobs.forEach((j,i)=>tl.append(h('li',{class:state[i]},h('span',{class:'ic'},{pass:'✓',fail:'✗',wait:'○'}[state[i]]),j.name+': choose well')));const p=state.filter(x=>x==='pass').length;sc.textContent=`${p} of ${state.length} tests passing`;if(p===state.length&&ctx&&ctx.done)ctx.done()};
  cfg.jobs.forEach((j,i)=>{const row=h('div',{class:'job'}),info=h('p',{class:'small'}),bs=h('div',{class:'row',style:'margin:6px 0'});
    row.append(h('div',{html:`<b>${j.name}.</b> ${j.text}`}));
    ['Unsorted array','Sorted array','Neither is fast enough'].forEach(o=>{const b=h('button',{class:'btn small',onclick:()=>{[...bs.children].forEach(x=>x.classList.toggle('sel',x===b));
      const ok=o===right(j);info.innerHTML=ok?`Unsorted: <b>${fmtC(U(j))}</b> steps (${tm(U(j))}). Sorted: <b>${fmtC(S(j))}</b> steps (${tm(S(j))}).`:'';state[i]=ok?'pass':'fail';coach.className='coach '+(ok?'good':'bad');coach.innerHTML=ok?j.ok:(j.wrong&&j.wrong[o])||'Compare the two step counts above with the budget of about 10⁸ steps (a second).';draw()}},o);bs.append(b)});
    row.append(bs,info);main.append(row)});
  const hint=h('button',{class:'btn ghost small',onclick:()=>{coach.className='coach';coach.innerHTML=cfg.hint}},'Hint');
  main.append(h('p',{class:'small muted',style:'margin-top:10px'},'Tests'),tl,sc,coach,h('div',{class:'row',style:'margin-top:8px'},hint));
  gate(box,cfg.predict,[main],draw);
};

/* 22. generic step-through toy: cfg.scen=[{name,steps:[{t,a,cls:{i:cls},p:{i:label},tmp,code}]}] */
B.steps=(el,cfg)=>{
  let k=0,s=0;const SC=cfg.scen;const box=h('div',{class:'board'},h('div',{class:'cap'},cfg.title||'Try it'));
  const tabs=h('div',{class:'tabs'}),view=h('div'),code=h('pre',{class:'stepcode'}),coach=h('div',{class:'coach'}),info=h('p',{class:'small muted'}),nx=h('button',{class:'btn pri'},'Next step');
  if(SC.length>1)box.append(tabs);box.append(view,code,info,coach,h('div',{class:'row',style:'margin-top:8px'},nx,h('button',{class:'btn ghost small',onclick:()=>{s=0;draw()}},'Start over')));el.append(box);
  const draw=()=>{const S=SC[k].steps[s];tabs.querySelectorAll('button').forEach((b,i)=>b.classList.toggle('on',i===k));
    view.innerHTML='';const P=S.p||{},C=S.cls||{},hasP=Object.keys(P).length>0;
    const row=h('div',{class:'cells lab'+(hasP?' ptrs':'')},S.a.map((v,i)=>h('div',{class:'cell'+(v==null?' gap':'')+(C[i]?' '+C[i]:'')},v==null?'':v,h('small',{},i),P[i]!=null?h('span',{class:'pt'},P[i]):null)));
    view.append(row);if(S.tmp!==undefined)view.append(h('div',{class:'tmpbox'},h('span',{class:'small muted'},S.tl||'temp'),h('div',{class:'cell'+(S.tmp==null?' gap':'')},S.tmp==null?'':S.tmp)));
    code.textContent=LT(S.code)||'';code.style.display=S.code?'block':'none';
    coach.className='coach';coach.innerHTML=S.t;info.textContent=`Step ${s} of ${SC[k].steps.length-1}`;nx.disabled=s>=SC[k].steps.length-1};
  nx.onclick=()=>{s++;draw()};onLang(box,draw);
  SC.forEach((c,i)=>tabs.append(h('button',{onclick:()=>{k=i;s=0;draw()}},c.name)));draw();
};

/* 23. challenge: reverse by swapping. cfg.scen=[{name,init,l,r,min,goal}] */
B.revchal=(el,cfg,ctx)=>{
  const SC=cfg.scen;const box=h('div',{class:'board'},h('div',{class:'cap'},cfg.title),...(cfg.intro||[]).map(t=>h('p',{html:t})));el.append(box);
  const tabs=h('div',{class:'tabs'}),main=h('div'),done={};
  const play=k=>{const C=SC[k];let a=C.init.slice(),sw=0,sel=null,fin=false;tabs.querySelectorAll('button').forEach((b,i)=>b.classList.toggle('on',i===k));main.innerHTML='';
    const tgt=C.init.slice(0,C.l).concat(C.init.slice(C.l,C.r+1).reverse(),C.init.slice(C.r+1));
    const view=h('div'),info=h('p',{class:'small muted'}),tl=h('ul',{class:'tests'}),coach=h('div',{class:'coach'});
    const tests=['The range is reversed and nothing outside it moved',`You used only ${C.min} swap${C.min===1?'':'s'}, the fewest possible`];
    const say=(t,c)=>{coach.className='coach '+(c||'');coach.innerHTML=t};
    const draw=()=>{view.innerHTML='';view.append(h('div',{class:'cells lab'},a.map((v,i)=>{const out=i<C.l||i>C.r;const bt=h('button',{class:'cell'+(out?' dim':'')+(sel===i?' sel':'')+(fin&&!out?' ok':''),onclick:()=>tap(i)},v,h('small',{},i));if(fin)bt.disabled=true;return bt})));
      info.textContent=`Swaps used: ${sw}`;const r=fin?['pass',sw===C.min?'pass':'fail']:['wait','wait'];
      tl.innerHTML='';tests.forEach((t,i)=>tl.append(h('li',{class:r[i]},h('span',{class:'ic'},{pass:'✓',fail:'✗',wait:'○'}[r[i]]),t)));
      if(fin){done[k]=r.every(x=>x==='pass');if(Object.keys(done).length===SC.length&&Object.values(done).every(Boolean)&&ctx&&ctx.done)ctx.done()}};
    const tap=i=>{if(fin)return;if(i<C.l||i>C.r){say(`Index ${i} is outside the range ${C.l} to ${C.r}. Leave it where it is.`,'bad');return}
      if(sel===null){sel=i;draw();say(`Picked ${a[i]} at index ${i}. Now tap the element to swap it with.`);return}
      if(sel===i){sel=null;draw();say('Unpicked.');return}
      const x=sel,y=i;sel=null;[a[x],a[y]]=[a[y],a[x]];sw++;
      const okx=a[x]===tgt[x],oky=a[y]===tgt[y];
      if(a.join()===tgt.join()){fin=true;draw();say(sw===C.min?`Reversed with <b>${sw} swap${sw===1?'':'s'}</b>. Each swap fixed two positions, and ${(C.r-C.l+1)%2?'the middle element never had to move':'the two ends met in the middle'}.`:`Reversed, but with ${sw} swaps. Each swap of the two outer unfinished elements fixes two positions at once, so ${C.min} is enough.`,sw===C.min?'good':'bad');return}
      draw();
      if(okx&&oky)say(`Good: ${a[x]} and ${a[y]} are both in their final places. Move inward and swap the next pair.`,'good');
      else say(`That swap did not finish either position: index ${x} should end up holding ${tgt[x]}, and index ${y} should hold ${tgt[y]}. Try swapping the two outermost elements that are not done yet.`,'bad')};
    const hint=h('button',{class:'btn ghost small',onclick:()=>say(`Swap the element at index ${C.l} with the one at index ${C.r}. Then move both ends one step inward and repeat until they meet.`)},'Hint');
    main.append(h('p',{html:C.goal}),view,info,h('p',{class:'small muted',style:'margin-top:10px'},'Tests'),tl,coach,h('div',{class:'row',style:'margin-top:8px'},hint,h('button',{class:'btn ghost small',onclick:()=>play(k)},'Start over')));draw()};
  SC.forEach((c,i)=>tabs.append(h('button',{onclick:()=>play(i)},c.name)));box.append(tabs,main);play(0);
};

/* 24. challenge: rotate with range reversals. cfg.scen=[{name,init,target,blockA:[values],goal,hint,min}] */
B.rotchal=(el,cfg,ctx)=>{
  const SC=cfg.scen;const box=h('div',{class:'board'},h('div',{class:'cap'},cfg.title),...(cfg.intro||[]).map(t=>h('p',{html:t})));el.append(box);
  const tabs=h('div',{class:'tabs'}),main=h('div'),done={};
  const play=k=>{const C=SC[k];let a=C.init.slice(),mv=0,first=null,fin=false,col=false;tabs.querySelectorAll('button').forEach((b,i)=>b.classList.toggle('on',i===k));main.innerHTML='';
    const view=h('div'),info=h('p',{class:'small muted'}),tl=h('ul',{class:'tests'}),coach=h('div',{class:'coach'});
    const tests=['The array is rotated correctly','You used at most 3 reversals'];
    const say=(t,c)=>{coach.className='coach '+(c||'');coach.innerHTML=t};
    const draw=()=>{view.innerHTML='';view.append(h('div',{class:'cells lab'},a.map((v,i)=>{const bt=h('button',{class:'cell'+(col?(C.blockA.includes(v)?' ba':' bb'):'')+(first===i?' rng':''),onclick:()=>tap(i)},v,h('small',{},i));if(fin)bt.disabled=true;return bt})));
      info.innerHTML=`Target: <b>${C.target.join(' ')}</b> · Reversals used: <b>${mv}</b>`;const r=fin?['pass',mv<=3?'pass':'fail']:['wait','wait'];
      tl.innerHTML='';tests.forEach((t,i)=>tl.append(h('li',{class:r[i]},h('span',{class:'ic'},{pass:'✓',fail:'✗',wait:'○'}[r[i]]),t)));
      if(fin){done[k]=r.every(x=>x==='pass');if(Object.keys(done).length===SC.length&&Object.values(done).every(Boolean)&&ctx&&ctx.done)ctx.done()}};
    const tap=i=>{if(fin)return;if(first===null){first=i;draw();say(`Range starts at index ${i}. Tap the last element of the range (tap the same one again to cancel).`);return}
      if(first===i){first=null;draw();say('Cancelled.');return}
      const l=Math.min(first,i),r=Math.max(first,i);first=null;a=a.slice(0,l).concat(a.slice(l,r+1).reverse(),a.slice(r+1));mv++;
      const ok=a.filter((v,j)=>v===C.target[j]).length;
      if(a.join()===C.target.join()){fin=true;draw();say(mv===3?'Rotated with the standard recipe: <b>3 reversals</b>, each O(n), no extra array. It works for any k.':mv<3?`Rotated with only <b>${mv}</b> reversals, using overlapping ranges. Clever, but the 3-reversal recipe is the one to remember: it works for every k.`:`Rotated, but with ${mv} reversals. The recipe needs only 3: reverse each block, and the whole array.`,mv<=3?'good':'bad');return}
      draw();say(`You reversed indexes ${l} to ${r}. ${ok} of ${a.length} elements are now in their final place.${mv>=3?' That is already 3 reversals. Start over and try the recipe from the hint.':''}`,mv>=3?'bad':'')};
    const hint=h('button',{class:'btn ghost small',onclick:()=>{col=true;draw();say(C.hint+' The colours now show the two blocks: teal is block A, yellow is block B.')}},'Hint');
    main.append(h('p',{html:C.goal}),view,info,h('p',{class:'small muted',style:'margin-top:10px'},'Tests'),tl,coach,h('div',{class:'row',style:'margin-top:8px'},hint,h('button',{class:'btn ghost small',onclick:()=>play(k)},'Start over')));draw()};
  SC.forEach((c,i)=>tabs.append(h('button',{onclick:()=>play(i)},c.name)));box.append(tabs,main);play(0);
};

/* shared: tests list renderer */
const testList=(tl,tests,r)=>{tl.innerHTML='';tests.forEach((t,i)=>tl.append(h('li',{class:r[i]},h('span',{class:'ic'},{pass:'✓',fail:'✗',wait:'○'}[r[i]]),t)))};

/* 25. 1.2 toy: term shares + drop the constant. cfg.share={terms,rows:[{n,vals}]}, cfg.cst={rows:[{n,a,b}]} */
B.terms=(el,cfg)=>{
  const box=h('div',{class:'board'},h('div',{class:'cap'},cfg.title||'Try it'));el.append(box);
  const tabs=h('div',{class:'tabs'}),body=h('div');box.append(tabs,body);
  const share=()=>{body.innerHTML='';const S=cfg.share;let k=0;const nb=h('div',{class:'tabs'}),out=h('div');
    const draw=()=>{const R=S.rows[k],tot=R.vals.reduce((x,y)=>x+y,0);[...nb.children].forEach((b,i)=>b.classList.toggle('on',i===k));out.innerHTML='';
      out.append(h('p',{html:`Steps for <b>${S.expr}</b> at N = <b>${fmtC(R.n)}</b>: <b>${fmtC(tot)}</b>`}),
        h('div',{class:'sbar'},R.vals.map((v,i)=>h('span',{class:'seg s'+i,style:`width:${(100*v/tot).toFixed(3)}%`}))),
        h('table',{class:'tbl'},h('tr',{},h('th',{},'Term'),h('th',{},'Steps'),h('th',{},'Share')),S.terms.map((t,i)=>h('tr',{},h('td',{},h('span',{class:'key s'+i}),t),h('td',{},fmtC(R.vals[i])),h('td',{},pct(R.vals[i]/tot))))),
        h('div',{class:'coach',html:R.note}))};
    S.rows.forEach((R,i)=>nb.append(h('button',{onclick:()=>{k=i;draw()}},'N = '+fmtC(R.n))));body.append(nb,out);draw()};
  const pct=x=>x>=0.9999&&x<1?'99.99%':x===1?'100%':x<0.0001&&x>0?'under 0.01%':(x*100>=10?Math.round(x*100):Math.round(x*1000)/10)+'%';
  const cst=()=>{body.innerHTML='';const C=cfg.cst;let k=0;const out=h('div'),bt=h('button',{class:'btn pri'},'Double N'),rs=h('button',{class:'btn ghost small'},'Start over');
    const draw=()=>{const R=C.rows[k],P=k?C.rows[k-1]:null;out.innerHTML='';
      out.append(h('table',{class:'tbl'},h('tr',{},h('th',{},'N'),h('th',{},'3N²'),h('th',{},'N²')),C.rows.slice(0,k+1).map((r,i)=>h('tr',{},h('td',{},fmtC(r.n)),h('td',{},fmtC(r.a)+(i?' (×'+r.a/C.rows[i-1].a+')':'')),h('td',{},fmtC(r.b)+(i?' (×'+r.b/C.rows[i-1].b+')':''))))),
        h('div',{class:'coach',html:k===0?'Press Double N and watch both columns.':`Both grew <b>×4</b>. The 3 makes 3N² three times taller at every N, but it never changes how fast it grows. That is why Big O drops it.`}));bt.disabled=k>=C.rows.length-1};
    bt.onclick=()=>{k++;draw()};rs.onclick=()=>{k=0;draw()};body.append(out,h('div',{class:'row',style:'margin-top:8px'},bt,rs));draw()};
  [['Which term matters',share],['Drop the constant',cst]].forEach(([n,f],i)=>{const b=h('button',{onclick:()=>{[...tabs.children].forEach(x=>x.classList.toggle('on',x===b));f()}},n);tabs.append(b)});tabs.firstChild.click();
};

/* 26. 1.2 challenge: strike out terms and constants. cfg.exprs=[{name,terms:[{c,v,top}],ans}] */
B.simplify=(el,cfg,ctx)=>{
  const box=h('div',{class:'board'},h('div',{class:'cap'},cfg.title),...(cfg.intro||[]).map(t=>h('p',{html:t})));el.append(box);
  const tabs=h('div',{class:'tabs'}),main=h('div'),done={};box.append(tabs,main);
  const play=k=>{const E=cfg.exprs[k];const st=E.terms.map(()=>({t:false,c:false}));let fin=false;[...tabs.children].forEach((b,i)=>b.classList.toggle('on',i===k));main.innerHTML='';
    const view=h('div',{class:'expr'}),left=h('p'),tl=h('ul',{class:'tests'}),coach=h('div',{class:'coach'}),chk=h('button',{class:'btn pri'},'Check');
    const tests=['Only the fastest-growing term is left','Its constant is dropped'];
    const say=(t,c)=>{coach.className='coach '+(c||'');coach.innerHTML=t};
    const lefts=()=>E.terms.map((t,i)=>st[i].t?null:((st[i].c||!t.c?'':t.c)+t.v)).filter(x=>x!=null);
    const draw=()=>{view.innerHTML='';E.terms.forEach((t,i)=>{if(i)view.append(h('span',{class:'plus'},'+'));
        const chip=h('span',{class:'term'+(st[i].t?' gone':'')});
        if(t.c){const cb=h('button',{class:'tc'+(st[i].c?' gone':'')},t.c);cb.onclick=()=>{if(fin||st[i].t)return;st[i].c=!st[i].c;draw();say(st[i].c?`Dropped the constant ${t.c} from ${t.v}.`:`Brought back ${t.c}.`)};chip.append(cb)}
        const vb=h('button',{class:'tv'},t.v);vb.onclick=()=>{if(fin)return;st[i].t=!st[i].t;draw();say(st[i].t?`Struck out ${t.c||''}${t.v}.`:`Brought back ${t.c||''}${t.v}.`)};chip.append(vb);view.append(chip)});
      const L=lefts();left.innerHTML=`What is left: <b>${L.length?'O('+L.join(' + ')+')':'nothing'}</b>`;chk.disabled=fin;
      const top=E.terms.findIndex(t=>t.top);const r=fin?[E.terms.every((t,i)=>st[i].t===!t.top)?'pass':'fail',(!E.terms[top].c||st[top].c)&&!st[top].t?'pass':'fail']:['wait','wait'];testList(tl,tests,r);
      if(fin){done[k]=r.every(x=>x==='pass');if(Object.keys(done).length===cfg.exprs.length&&Object.values(done).every(Boolean)&&ctx&&ctx.done)ctx.done()}};
    chk.onclick=()=>{const top=E.terms.findIndex(t=>t.top);
      if(st[top].t){say(`You struck out ${E.terms[top].v}, but it is the fastest-growing term here. Bring it back.`,'bad');return}
      const kept=E.terms.filter((t,i)=>!t.top&&!st[i].t);if(kept.length){say(kept.length>1?`${kept.map(t=>(t.c||'')+t.v).join(' and ')} grow slower than ${E.terms[top].v}. At large N they are slivers, so strike them out.`:`${(kept[0].c||'')+kept[0].v} grows slower than ${E.terms[top].v}. At large N it is a sliver, so strike it out.`,'bad');return}
      if(E.terms[top].c&&!st[top].c){say(`Nearly there. Tap the ${E.terms[top].c} in front of ${E.terms[top].v}: a constant multiplier does not change how fast it grows.`,'bad');return}
      fin=true;draw();say(`Right: <b>O(${E.ans})</b>. ${E.why}`,'good')};
    const hint=h('button',{class:'btn ghost small',onclick:()=>say('Order of growth, slowest first: 1, log N, N, N log N, N², N³, 2^N. Keep the term furthest right, then tap its number to drop it.')},'Hint');
    main.append(h('p',{class:'small muted'},'Tap a term to strike it out. Tap the number in front of a term to drop just the constant.'),view,left,chk,h('p',{class:'small muted',style:'margin-top:10px'},'Tests'),tl,coach,h('div',{class:'row',style:'margin-top:8px'},hint,h('button',{class:'btn ghost small',onclick:()=>play(k)},'Start over')));draw()};
  cfg.exprs.forEach((e,i)=>tabs.append(h('button',{onclick:()=>play(i)},e.name)));play(0);
};

/* 27. 1.3 toy: line counter. cfg.progs=[{name,lines,counts:{n:[..]},inner,note}], cfg.ns, cfg.pairs */
B.linecount=(el,cfg)=>{
  const box=h('div',{class:'board'},h('div',{class:'cap'},cfg.title||'Try it'));el.append(box);
  const tabs=h('div',{class:'tabs'}),nb=h('div',{class:'tabs'}),view=h('div',{class:'lc'}),sum=h('div',{class:'coach'});box.append(tabs,h('p',{class:'small muted'},'Pick n. The number next to each line is how many times it ran.'),nb,view,sum);
  let k=0,n=cfg.ns[0];
  const draw=()=>{const P=cfg.progs[k];[...tabs.children].forEach((b,i)=>b.classList.toggle('on',i===k));[...nb.children].forEach(b=>b.classList.toggle('on',+b.dataset.n===n));
    view.innerHTML='';const C=P.counts[n];LT(P.lines).forEach(([l,li])=>view.append(h('div',{class:'lcrow'+(li!=null&&li===P.inner?' inner':'')},h('code',{},l),h('span',{class:'cnt'},li==null||C[li]==null?'':fmtC(C[li])))));
    const pr=cfg.pairs.find(p=>p[1]===n);let t=`The innermost line ran <b>${fmtC(C[P.inner])}</b> times.`;
    if(pr){const a=P.counts[pr[0]][P.inner],b=C[P.inner];t+=a&&b-a<=3&&b/a<1.5?` Doubling n from ${fmtC(pr[0])} to ${fmtC(n)} added just <b>${b-a}</b>: that is log n.`:` Doubling n from ${fmtC(pr[0])} to ${fmtC(n)} multiplied it by <b>${a?(b/a).toFixed(2).replace(/\.?0+$/,''):'–'}</b>.`}
    else t+=` Now try n = ${fmtC(cfg.pairs.find(p=>p[0]===n)[1])} to see what doubling does.`;
    sum.innerHTML=t+(P.note?' '+P.note:'')};
  onLang(box,()=>draw());cfg.progs.forEach((p,i)=>tabs.append(h('button',{onclick:()=>{k=i;draw()}},p.name)));cfg.ns.forEach(v=>nb.append(h('button',{'data-n':v,onclick:()=>{n=v;draw()}},'n = '+fmtC(v))));draw();
};

/* 28. 1.3 challenge: build a program for a target class. cfg.outer,cfg.inner,cfg.combo{"o,i":{code,c1,c2,fam}},cfg.targets */
B.build=(el,cfg,ctx)=>{
  const box=h('div',{class:'board'},h('div',{class:'cap'},cfg.title),...(cfg.intro||[]).map(t=>h('p',{html:t})));el.append(box);
  const tabs=h('div',{class:'tabs'}),main=h('div'),done={};box.append(tabs,main);let redraw=null;onLang(box,()=>redraw&&redraw());
  const play=k=>{const T=cfg.targets[k];let o=0,ii=0,fin=false;[...tabs.children].forEach((b,i)=>b.classList.toggle('on',i===k));main.innerHTML='';
    const ob=h('div',{class:'tabs'}),ib=h('div',{class:'tabs'}),pre=h('pre'),info=h('p',{class:'small'}),tl=h('ul',{class:'tests'}),coach=h('div',{class:'coach'}),chk=h('button',{class:'btn pri'},'Check');
    const say=(t,c)=>{coach.className='coach '+(c||'');coach.innerHTML=t};
    const res=()=>{const C=cfg.combo[o+','+ii];return T.tests.map(t=>t.k==='fam'?C.fam===T.fam:t.k==='nested'?ii!==0:ii===0)};
    const draw=()=>{const C=cfg.combo[o+','+ii];[...ob.children].forEach((b,i)=>b.classList.toggle('on',i===o));[...ib.children].forEach((b,i)=>b.classList.toggle('on',i===ii));
      pre.textContent=LT(C.code);info.innerHTML=`The line <code>step()</code> runs <b>${fmtC(C.c1)}</b> times at n = 1,024 and <b>${fmtC(C.c2)}</b> times at n = 2,048.`;
      const r=fin?res().map(x=>x?'pass':'fail'):T.tests.map(()=>'wait');testList(tl,T.tests.map(t=>t.t),r);chk.disabled=fin;
      if(fin){done[k]=r.every(x=>x==='pass');if(Object.keys(done).length===cfg.targets.length&&Object.values(done).every(Boolean)&&ctx&&ctx.done)ctx.done()}};
    redraw=draw;const pick=(set,i)=>{if(fin)return;if(set==='o')o=i;else ii=i;draw();say('')};
    cfg.outer.forEach((x,i)=>ob.append(h('button',{onclick:()=>pick('o',i)},x)));cfg.inner.forEach((x,i)=>ib.append(h('button',{onclick:()=>pick('i',i)},x)));
    chk.onclick=()=>{const C=cfg.combo[o+','+ii],r=res();
      if(r.every(Boolean)){fin=true;draw();say(`Yes: this is <b>O(${C.fam})</b>. ${T.why}`,'good');return}
      if(C.fam!==T.fam)say(`This program is <b>O(${C.fam})</b>, not O(${T.fam}). Look at how the count changes when n doubles. ${C.tip||''}`,'bad');
      else say(T.tests.find((t,i)=>!r[i]).miss,'bad')};
    const hint=h('button',{class:'btn ghost small',onclick:()=>say(T.hint)},'Hint');
    main.append(h('p',{html:T.goal}),h('p',{class:'small muted'},'Outer loop'),ob,h('p',{class:'small muted'},'Inner loop'),ib,pre,info,chk,h('p',{class:'small muted',style:'margin-top:10px'},'Tests'),tl,coach,h('div',{class:'row',style:'margin-top:8px'},hint,h('button',{class:'btn ghost small',onclick:()=>play(k)},'Start over')));draw()};
  cfg.targets.forEach((t,i)=>tabs.append(h('button',{onclick:()=>play(i)},t.name)));play(0);
};

/* 29. 1.4 challenge: find the line that decides the cost. cfg.progs=[{name,goal,lines,key,notes,opts,ans,why}] */
B.spot=(el,cfg,ctx)=>{
  const box=h('div',{class:'board'},h('div',{class:'cap'},cfg.title),...(cfg.intro||[]).map(t=>h('p',{html:t})));el.append(box);
  const tabs=h('div',{class:'tabs'}),main=h('div'),done={};box.append(tabs,main);let redraw=null;onLang(box,()=>redraw&&redraw());
  const play=k=>{const P=cfg.progs[k];let ln=null,cx=null,fin=false;[...tabs.children].forEach((b,i)=>b.classList.toggle('on',i===k));main.innerHTML='';
    const view=h('div',{class:'lc'}),ob=h('div',{class:'tabs'}),tl=h('ul',{class:'tests'}),coach=h('div',{class:'coach'}),chk=h('button',{class:'btn pri'},'Check');
    const tests=[P.test||'You found the line that decides the cost','You gave the real time complexity'];
    const say=(t,c)=>{coach.className='coach '+(c||'');coach.innerHTML=t};
    const draw=()=>{view.innerHTML='';LT(P.lines).forEach(([l,li])=>{const r=h('button',{class:'lcrow pick'+(li!=null&&ln===li?' on':'')},h('code',{},l));r.onclick=()=>{if(fin)return;if(li==null){say('That line only closes a block. It costs nothing.');return}ln=li;draw();say(P.notes[li]||'Now pick the real time complexity below.')};view.append(r)});
      [...ob.children].forEach(b=>b.classList.toggle('on',b.textContent===cx));const r=fin?[ln===P.key?'pass':'fail',cx===P.ans?'pass':'fail']:['wait','wait'];testList(tl,tests,r);chk.disabled=fin;
      if(fin){done[k]=r.every(x=>x==='pass');if(Object.keys(done).length===cfg.progs.length&&Object.values(done).every(Boolean)&&ctx&&ctx.done)ctx.done()}};
    redraw=draw;P.opts.forEach(x=>ob.append(h('button',{onclick:()=>{if(fin)return;cx=x;draw()}},x)));
    chk.onclick=()=>{if(ln==null||cx==null){say('Tap a line in the code and pick a time complexity first.','bad');return}
      if(ln!==P.key){say(`Not that line. ${P.notes[ln]||''} Look for the line whose cost depends on n.`,'bad');return}
      if(cx!==P.ans){say(`Right line, but the total is not ${cx}. ${P.cxwhy}`,'bad');return}
      fin=true;draw();say(P.why,'good')};
    const hint=h('button',{class:'btn ghost small',onclick:()=>say(P.hint)},'Hint');
    main.append(h('p',{html:P.goal}),h('p',{class:'small muted'},P.ask||'Tap the line that decides the cost.'),view,h('p',{class:'small muted'},'Real time complexity'),ob,chk,h('p',{class:'small muted',style:'margin-top:10px'},'Tests'),tl,coach,h('div',{class:'row',style:'margin-top:8px'},hint,h('button',{class:'btn ghost small',onclick:()=>play(k)},'Start over')));draw()};
  cfg.progs.forEach((p,i)=>tabs.append(h('button',{onclick:()=>play(i)},p.name)));play(0);
};

/* 30. 1.3 toy: which variable grows? cfg.items=[{name,code,var,big,presets:[{label,parts,total}],note}] */
B.growvar=(el,cfg)=>{
  const box=h('div',{class:'board'},h('div',{class:'cap'},cfg.title||'Try it'));el.append(box);
  const tabs=h('div',{class:'tabs'}),pre=h('pre'),pb=h('div',{class:'tabs'}),out=h('div'),coach=h('div',{class:'coach'});
  box.append(tabs,pre,h('p',{class:'small muted'},'Try different inputs:'),pb,out,coach);
  let k=0,q=0;
  const draw=()=>{const I=cfg.items[k],P=I.presets[q];[...tabs.children].forEach((b,i)=>b.classList.toggle('on',i===k));
    pre.textContent=LT(I.code);pb.innerHTML='';I.presets.forEach((x,i)=>pb.append(h('button',{class:i===q?'on':'',onclick:()=>{q=i;draw()}},x.label)));
    out.innerHTML='';out.append(h('table',{class:'tbl'},h('tr',{},h('th',{},'Part'),h('th',{},'Steps')),P.parts.map(([l,v])=>h('tr',{},h('td',{},l),h('td',{},fmtC(v)))),P.parts.length>1&&P.total!=null?h('tr',{},h('td',{},h('b',{},'Total')),h('td',{},h('b',{},fmtC(P.total)))):null));
    coach.innerHTML=q===I.presets.length-1?`${I.note}`:`Now try the other input${I.presets.length>2?'s':''} and compare the steps.`};
  cfg.items.forEach((x,i)=>tabs.append(h('button',{onclick:()=>{k=i;q=0;draw()}},x.name)));onLang(box,draw);draw();
};

/* 3.1 chocolate packets, built up in stages.
   chocpick: pick m of a tiny array, then check every group (cfg.arr, cfg.m)
   chocgrow: guess the number of groups for a bigger array, then a growth table (cfg.q, cfg.o, cfg.a, cfg.why, cfg.rows)
   chocslide: sorted array; pick the fairest group for the smallest packet, then drop it and slide (cfg.arr sorted, cfg.m)
   choc: challenge; sort, then tap the first packet of each window (cfg.scen=[{name,arr,m,goal,doneNote}]) */
const nCr=(n,r)=>{let c=1;for(let i=1;i<=r;i++)c=c*(n-r+i)/i;return Math.round(c)};
const combos=(n,m)=>{const out=[],cur=[];const go=s=>{if(cur.length===m){out.push(cur.slice());return}for(let i=s;i<n;i++){cur.push(i);go(i+1);cur.pop()}};go(0);return out};
B.chocpick=(el,cfg,ctx)=>{
  // every triplet of a tiny array is listed; type each gap, then tap the smallest
  const A=cfg.arr,m=cfg.m,G=combos(A.length,m).map(ix=>{const v=ix.map(i=>A[i]).sort((a,b)=>a-b);return {v,hi:v[m-1],lo:v[0],g:v[m-1]-v[0],ok:false}});
  const best=Math.min(...G.map(x=>x.g));let picked=false;
  const box=h('div',{class:'board'},h('div',{class:'cap'},cfg.title||'Try it'));el.append(box);
  const list=h('div'),tl=h('ul',{class:'tests'}),coach=h('div',{class:'coach'});
  const say=(t,c)=>{coach.className='coach '+(c||'');coach.innerHTML=t};
  const allOk=()=>G.every(x=>x.ok);
  const draw=()=>{list.innerHTML='';G.forEach((x,k)=>{
      const row=h('div',{class:'trow'+(picked&&x.g===best?' best':'')},h('span',{class:'tv'},x.v.join(', ')));
      if(x.ok){const b=h('button',{class:'btn sm'+(picked&&x.g===best?' pri':''),onclick:()=>pick(k)},`gap ${x.g}`);if(!allOk()||picked)b.disabled=true;row.append(h('span',{class:'tg'},`${x.hi} − ${x.lo} =`),b)}
      else{const inp=h('input',{class:'numin',type:'text',inputmode:'numeric',placeholder:'?','aria-label':`gap for ${x.v.join(', ')}`});const go=h('button',{class:'btn sm',onclick:()=>check(k,inp.value)},'Check');inp.onkeydown=e=>{if(e.key==='Enter')check(k,inp.value)};row.append(h('span',{class:'tg'},'gap ='),inp,go)}
      list.append(row)});
    testList(tl,[`Type the gap for all ${G.length} triplets`,'Tap the triplet with the smallest gap'],[allOk()?'pass':'wait',picked?'pass':'wait'])};
  const check=(k,val)=>{const x=G[k],n=Number(val);if(val===''){say('Type a number first.','bad');return}
    if(n===x.g){x.ok=true;const left=G.filter(y=>!y.ok).length;say(left?`Right: ${x.hi} − ${x.lo} = ${x.g}. ${left} to go.`:`All ${G.length} gaps found. Now tap the triplet with the smallest gap.`,'good')}
    else if(n===x.hi+x.lo)say(`${n} is ${x.hi} + ${x.lo}. The gap is a difference: biggest minus smallest.`,'bad');
    else if(x.v.includes(x.hi-n)&&x.hi-n!==x.lo)say(`${n} is ${x.hi} − ${x.hi-n}. Subtract the <b>smallest</b> packet, ${x.lo}.`,'bad');
    else say(`Not ${n}. Find the biggest and the smallest of ${x.v.join(', ')}, then subtract.`,'bad');draw()};
  const pick=k=>{if(G[k].g!==best){say(`Gap ${G[k].g} is not the smallest. Compare all ${G.length} gaps.`,'bad');return}picked=true;
    say(`Fairest: <b>${G[k].v.join(', ')}</b>, gap ${best}. To be sure, you worked out ${G.length} gaps, one per triplet.`,'good');ctx&&ctx.done&&ctx.done();draw()};
  box.append(h('p',{html:cfg.intro}),list,h('p',{class:'small muted',style:'margin-top:10px'},'Goals'),tl,coach);say('Type the gap for each triplet: the biggest packet minus the smallest.');draw()};
B.chocslide=(el,cfg,ctx)=>{
  // sorted array; for the smallest packet left, list every triplet that uses it, tap the fairest, then drop it
  const A=cfg.arr,m=cfg.m,n=A.length,W=n-m+1,TOT=nCr(n,m);let start=0,phase='pick',settled=0,best=null,bi=0,fin=false,tried=new Set();
  const box=h('div',{class:'board'},h('div',{class:'cap'},cfg.title||'Try it'));el.append(box);
  const prompt=h('p'),view=h('div'),chips=h('div',{class:'chips'}),info=h('p',{class:'small muted'}),coach=h('div',{class:'coach'}),drop=h('button',{class:'btn pri'},'');
  const say=(t,c)=>{coach.className='coach '+(c||'');coach.innerHTML=t};
  const trips=()=>{const s=start,out=[];for(const ix of combos(n-s-1,m-1)){const v=[A[s],...ix.map(i=>A[s+1+i])];out.push({v,g:v[m-1]-v[0],win:ix.every((t,k)=>t===k)})}return out};
  const draw=()=>{view.innerHTML='';
    view.append(h('div',{class:'cells lab'},A.map((v,i)=>{const inB=fin&&i>=bi&&i<bi+m;return h('div',{class:'cell'+(!inB&&(i<start||fin)?' dim':'')+(!fin&&i===start?' sel':'')+(inB?' ba':'')},v,h('small',{},i<start&&!inB?'out':''))})));
    chips.innerHTML='';
    if(!fin){const T=trips();T.forEach(t=>{const shown=phase==='drop'||tried.has(t.v.join());const b=h('button',{class:'chip'+(phase==='drop'?(t.win?' win':' out'):'') ,onclick:()=>pick(t)},`${t.v.join(', ')}`,shown?h('b',{},` · gap ${t.g}`):null);if(phase!=='pick')b.disabled=true;chips.append(b)})}
    prompt.innerHTML=fin?`Every triplet is settled.`:`Every triplet that uses <b>${A[start]}</b>${start?' (and not the packets already out)':''}. `+(phase==='pick'?`The gaps are hidden. Without working them all out, tap the one you think is fairest.`:'');
    info.innerHTML=`Triplets settled: <b>${settled}</b> of ${TOT} · checks made: <b>${start+(phase==='drop'||fin?1:0)}</b>`+(best===null?'':` · best gap: <b>${best}</b>`);
    drop.style.display=phase==='drop'&&!fin?'inline-block':'none';drop.textContent=start<W-1?`Drop ${A[start]}`:'Finish'};
  const pick=t=>{const T=trips(),lo=Math.min(...T.map(x=>x.g));
    if(!t.win){tried.add(t.v.join());draw();say(`${t.v.join(', ')} has gap ${t.g}. Every triplet here starts at ${A[start]}, so the gap is just its biggest minus ${A[start]}. The smallest biggest you can get is ${A[start+m-1]}, from the neighbours ${A.slice(start,start+m).join(', ')}: gap ${lo}.`,'bad');return}
    const k=T.length;settled+=k;if(best===null||t.g<best){best=t.g;bi=start}phase='drop';
    say(k===1?`Only one triplet still uses ${A[start]}: ${t.v.join(', ')}, gap <b>${t.g}</b>. It is settled.`:`Right: ${t.v.join(', ')}, gap <b>${t.g}</b>. Its neighbours give ${A[start]} the smallest possible biggest, so the other ${k-1} triplet${k-1===1?'':'s'} with ${A[start]} can only be worse. <b>All ${k} are settled with one check</b>, and ${A[start]} can be dropped.`,'good');draw()};
  drop.onclick=()=>{if(start>=W-1){fin=true;say(`${TOT} triplets settled with only ${W} checks: ${trips_count()}. The fairest is <b>${A.slice(bi,bi+m).join(', ')}</b>, gap ${best}.`,'good');ctx&&ctx.done&&ctx.done();draw();return}
    start++;phase='pick';tried=new Set();say(`${A[start-1]} is out. Every triplet that used it is settled. Now ${A[start]} is the smallest left.`);draw()};
  const trips_count=()=>{const p=[];for(let s=0;s<W;s++)p.push(nCr(n-s-1,m-1));return p.join(' + ')+' = '+TOT};
  box.append(prompt,view,chips,info,coach,h('div',{class:'row',style:'margin-top:8px'},drop,h('button',{class:'btn ghost small',onclick:()=>{start=0;phase='pick';settled=0;best=null;fin=false;tried=new Set();say('Tap the fairest triplet.');draw()}},'Start over')));
  say(`The sorted packets are ${A.join(', ')}. Start with the smallest, ${A[0]}.`);draw()};
B.choc=(el,cfg,ctx)=>{
  const SC=cfg.scen,box=h('div',{class:'board'},h('div',{class:'cap'},cfg.title||'Challenge'),...(cfg.intro||[]).map(t=>h('p',{html:t})));el.append(box);
  const tabs=h('div',{class:'tabs'}),main=h('div'),passed={};
  const play=k=>{const C=SC[k],m=C.m,n=C.arr.length,W=n-m+1,S=C.arr.slice().sort((x,y)=>x-y),gap=i=>S[i+m-1]-S[i];
    const opt=Math.min(...S.slice(0,W).map((_,i)=>gap(i)));let srt=false,seen=new Set(),best=null,bi=null,cur=null,over=false,hintOn=false;
    tabs.querySelectorAll('button').forEach((b,i)=>b.classList.toggle('on',i===k));main.innerHTML='';
    const view=h('div'),info=h('p',{class:'small muted'}),coach=h('div',{class:'coach'}),tl=h('ul',{class:'tests'});
    const say=(t,c)=>{coach.className='coach '+(c||'');coach.innerHTML=t};
    const sortB=h('button',{class:'btn'},'Sort the packets'),giveB=h('button',{class:'btn pri'},'Give out the best window');
    const next=()=>{for(let i=0;i<W;i++)if(!seen.has(i))return i;return -1};
    const draw=()=>{const A=srt?S:C.arr,nx=hintOn&&srt&&!over?next():-1;view.innerHTML='';
      view.append(h('div',{class:'cells'},A.map((v,i)=>{const inC=!over&&cur!==null&&i>=cur&&i<cur+m,inB=over&&bi!==null&&i>=bi&&i<bi+m;const b=h('button',{class:'cell'+(inB?' ba':inC?' hi':'')+(nx===i?' rng':''),onclick:()=>tap(i)},v);if(over)b.disabled=true;return b})));
      info.innerHTML=`${m} students · windows checked: <b>${seen.size}</b> of ${W} · best gap so far: <b>${best===null?'none':best}</b>`;
      sortB.disabled=srt||over;giveB.disabled=over||best===null;
      testList(tl,['Give out the window with the smallest gap, once you know it is',`Check every window (${W} in all), so you know nothing beats it`],over?[best===opt&&seen.size===W?'pass':'fail',seen.size===W?'pass':'fail']:['wait',seen.size===W?'pass':'wait'])};
    const tap=i=>{if(over)return;if(!srt){say(`Sort first. Unsorted, the packets next to ${C.arr[i]} are not the ones closest to it in size.`,'bad');return}
      if(i>W-1){say(`A window of ${m} cannot start at ${S[i]}: there ${n-i===1?"is only 1 packet":"are only "+(n-i)+" packets"} from there to the end. Tap the first packet of a window.`,'bad');return}
      cur=i;if(seen.has(i)){say(`Window ${S.slice(i,i+m).join(', ')} is already checked: gap ${gap(i)}.`);draw();return}
      seen.add(i);const g=gap(i),nb=best===null||g<best;if(nb){best=g;bi=i}
      say(`Window ${S.slice(i,i+m).join(', ')}: last minus first = ${S[i+m-1]} − ${S[i]} = <b>${g}</b>. ${nb?'New best.':'Best so far: '+best+'.'} `+(seen.size===W?`All ${W} windows checked.`:`${W-seen.size} window${W-seen.size>1?'s':''} left.`),nb?'good':'');draw()};
    sortB.onclick=()=>{srt=true;say(`Sorted. Now tap the <b>first packet</b> of a window: the board takes the ${m} packets from there.`);draw()};
    giveB.onclick=()=>{over=true;const ok=[best===opt&&seen.size===W,seen.size===W];let t;
      if(ok.every(Boolean)){t=`<b>All tests pass.</b> One sort, then ${W} windows instead of ${nCr(n,m)} groups. `+(C.doneNote||'');passed[k]=true;if(SC.every((_,j)=>passed[j])&&ctx&&ctx.done)ctx.done()}
      else{const p=[];if(best!==opt){const b=S.slice(0,W).findIndex((_,i)=>gap(i)===opt);p.push(`The window ${S.slice(b,b+m).join(', ')} has gap ${opt}, smaller than your ${best}.`)}
        if(!ok[1])p.push(`You did not check the window starting at ${S[next()]}, so you could not know that nothing beat ${best}.`);t=p.join(' ')+' Press Start over and try again.'}
      say(t,ok.every(Boolean)?'good':'bad');draw()};
    const hint=h('button',{class:'btn ghost small',onclick:()=>{hintOn=true;say(srt?`Tap the first packet of each window, left to right. The outlined packet starts the next window you have not checked.`:`Press Sort first. Once sorted, the fairest group is always a run of ${m} neighbours.`);draw()}},'Hint');
    main.append(h('p',{html:C.goal}),view,info,h('div',{class:'row'},sortB,giveB),h('p',{class:'small muted',style:'margin-top:10px'},'Tests'),tl,coach,h('div',{class:'row',style:'margin-top:8px'},hint,h('button',{class:'btn ghost small',onclick:()=>play(k)},'Start over')));
    say('Sort the packets, then check windows.');draw()};
  SC.forEach((c,i)=>tabs.append(h('button',{onclick:()=>play(i)},c.name)));box.append(tabs,main);play(0);
};

/* 3.1 Compare: the number line. cfg.rem (removed numbers, as given), cfg.k, cfg.N (line length), cfg.mode 'hand' | 'sorted' */
B.numline=(el,cfg,ctx)=>{
  const R=cfg.rem,K=cfg.k,N=cfg.N,S=R.slice().sort((a,b)=>a-b),hand=cfg.mode==='hand';
  const ord=n=>n+(n%10===1&&n!==11?'st':n%10===2&&n!==12?'nd':n%10===3&&n!==13?'rd':'th');
  let crossed=new Set(),phase=hand?'cross':'ask',idx=0,ans=K,done=false,counted=[];
  const box=h('div',{class:'board'},h('div',{class:'cap'},cfg.title||'Try it'));el.append(box);
  const chips=h('div',{class:'chips'}),prompt=h('p'),line=h('div'),acts=h('div',{class:'row'}),info=h('p',{class:'small muted'}),coach=h('div',{class:'coach'});
  const say=(t,c)=>{coach.className='coach '+(c||'');coach.innerHTML=t};
  const rank=x=>{let r=0;for(let v=1;v<=x;v++)if(!crossed.has(v))r++;return r};
  const kth=()=>{let r=0;for(let v=1;v<=N;v++)if(!crossed.has(v)&&++r===K)return v;return null};
  const draw=()=>{chips.innerHTML='';(hand?R:S).forEach((x,i)=>chips.append(h('span',{class:'chip'+(crossed.has(x)?' out':'')+(!hand&&i===idx&&!done?' win':'')},String(x))));
    line.innerHTML='';const showRank=!hand;
    line.append(h('div',{class:'cells lab'},Array.from({length:N},(_,i)=>i+1).map(v=>{const x=crossed.has(v),isA=!hand&&v===ans;
      const b=h('button',{class:'cell'+(x?' dim strike':'')+(isA?' hi':'')+(done&&v===kth()?' ba':''),onclick:()=>tap(v)},v,h('small',{},x?'✗':showRank||counted.includes(v)?ord(rank(v)):''));if(done||!hand)b.disabled=true;return b})));
    acts.innerHTML='';
    if(!hand&&!done){const x=S[idx];
      acts.append(h('button',{class:'btn',onclick:()=>decide(true)},'Yes, it moves'),h('button',{class:'btn',onclick:()=>decide(false)},'No, it stays'))}
    prompt.innerHTML=hand?(phase==='cross'?`Cross out the numbers in the array: tap each one on the line.`:done?'':`Now count along the line: tap the numbers still standing, in order, until you reach the <b>${ord(K)}</b>.`)
      :done?'':`The <b>${ord(K)}</b> number standing is marked: <b>${ans}</b>. Next removed number: <b>${S[idx]}</b>. If you cross it out, does the ${ord(K)} number move?`;
    info.innerHTML=hand?`Crossed out: ${crossed.size} of ${R.length}`:`Removed numbers looked at: ${Math.min(idx,S.length)} of ${S.length}`};
  const tap=v=>{if(done)return;
    if(phase==='cross'){if(!R.includes(v)){say(`${v} is not in the array, so it stays.`,'bad');return}if(crossed.has(v)){say(`${v} is already crossed out.`);return}
      crossed.add(v);if(crossed.size===R.length){phase='count';say(`All ${R.length} crossed out. Now count the numbers still standing, from 1.`,'good')}else say(`${v} is gone. ${R.length-crossed.size} more.`);draw();return}
    if(crossed.has(v)){say(`${v} was crossed out, so it does not count.`,'bad');return}
    if(counted.includes(v)){say(`${v} is already counted.`);return}
    let nx=1;while(crossed.has(nx)||counted.includes(nx))nx++;
    if(v!==nx){say(`Count in order. The next number still standing is ${nx}.`,'bad');return}
    counted.push(v);if(counted.length<K){say(`${v} is the ${ord(counted.length)}. Keep counting.`);draw();return}
    done=true;say(`<b>${v}</b> is the ${ord(K)} number still standing. To find it you walked 1, 2, 3, … up to ${v}, and for each number asked: was it crossed out? That is about k + n numbers, and k can be a billion.`,'good');ctx&&ctx.done&&ctx.done();draw()};
  const decide=yes=>{const x=S[idx],moves=x<=ans;
    if(yes!==moves){say(moves?`${x} is at or before ${ans}. Crossing it out removes one of the numbers counted up to ${ans}, so the ${ord(K)} number is one further on.`:`${x} is after ${ans}. Crossing it out removes nothing at or before ${ans}, so the ${ord(K)} number stays at ${ans}.`,'bad');return}
    crossed.add(x);idx++;
    if(moves){ans++;while(crossed.has(ans))ans++;
      say(`Crossed out ${x}. One fewer number at or before the old answer, so the ${ord(K)} number moves one right: <b>${ans}</b>.`+(idx===S.length?` No removed numbers left.`:''),'good');if(idx===S.length){done=true;finish()}}
    else{done=true;say(`Right. ${x} is after ${ans}, and the array is sorted, so every later removed number (${S.slice(idx).join(', ')||'none'}) is after it too. <b>Stop.</b>`,'good');finish()}
    draw()};
  const finish=()=>{coach.innerHTML+=` The answer is <b>${ans}</b>, found after looking at ${idx} removed number${idx===1?'':'s'}, not by walking the whole line. The work depends on n, not on k.`;ctx&&ctx.done&&ctx.done()};
  if(!hand)crossed=new Set();
  box.append(h('p',{class:'small muted'},hand?'Array (numbers to remove):':'Removed numbers, sorted:'),chips,prompt,line,info,acts,coach,h('div',{class:'row',style:'margin-top:8px'},h('button',{class:'btn ghost small',onclick:()=>{crossed=new Set();phase=hand?'cross':'ask';idx=0;ans=K;done=false;say(hand?'Tap each array number on the line.':'Answer for the first removed number.');draw()}},'Start over')));
  say(hand?'Tap each array number on the line.':`If nothing were removed, the ${ord(K)} number would be ${K} itself. Start there.`);draw()};

/* 3.2 You are the comparator. The sort (insertion sort, adjacent pairs) asks which of two items goes first.
   cfg.runs=[{name,rule,ruleText,items,keys,order?,tags?,hint?,doneMsg,next?}], cfg.chal: tabs + tests; wrong answers are applied (the sort trusts you).
   Learn mode: runs one after another; a wrong answer is explained and not applied. */
B.cmpsort=(el,cfg,ctx)=>{
  const RS=cfg.runs,chal=!!cfg.chal,box=h('div',{class:'board'},h('div',{class:'cap'},cfg.title||'Try it'),...(cfg.intro?[h('p',{html:cfg.intro})]:[]));el.append(box);
  const tabs=h('div',{class:'tabs'}),main=h('div'),passed={};
  const cmpK=(x,y)=>{for(let i=0;i<x.length;i++){if(x[i]<y[i])return -1;if(x[i]>y[i])return 1}return 0};
  const lab=(R,it)=>R.rule==='marks'?`${it[0]} ${it[1]}`:String(it);
  const why=(R,x,y)=>{ // x goes first, y after
    const L=R.order||[];
    if(R.rule==='asc')return `${x} is smaller than ${y}, and the rule is small to big.`;
    if(R.rule==='desc')return `${x} is bigger than ${y}, and the rule is big to small.`;
    if(R.rule==='lenalpha')return x.length!==y.length?`${x} has ${x.length} letters and ${y} has ${y.length}: shorter first.`:`${x} and ${y} both have ${x.length} letters, so the tie-break decides: A to Z puts ${x} first.`;
    if(R.rule==='marks')return x[1]!==y[1]?`${x[0]} has ${x[1]} and ${y[0]} has ${y[1]}: higher marks first.`:`${x[0]} and ${y[0]} both have ${x[1]}, so the tie-break decides: names A to Z puts ${x[0]} first.`;
    const px=L.indexOf(x),py=L.indexOf(y);
    if(px>=0&&py>=0)return `${x} comes earlier than ${y} in the order list (${L.join(', ')}).`;
    if(px>=0)return `${x} is in the order list and ${y} is not. Listed numbers come first.`;
    return `Neither ${x} nor ${y} is in the order list. Unlisted numbers go at the end, smallest first.`};
  const play=k=>{const R=RS[k],n=R.items.length,ix=R.items.map((_,i)=>i);let a=ix.slice(),i=1,j=1,q=0,bad=0,fin=false,hintOn=false;
    if(chal)tabs.querySelectorAll('button').forEach((b,t)=>b.classList.toggle('on',t===k));main.innerHTML='';
    const want=ix.slice().sort((p,r)=>cmpK(R.keys[p],R.keys[r]));
    const view=h('div'),prompt=h('p'),info=h('p',{class:'small muted'}),coach=h('div',{class:'coach'}),tl=h('ul',{class:'tests'}),nextB=h('button',{class:'btn pri'},R.next||'Next');
    const say=(t,c)=>{coach.className='coach '+(c||'');coach.innerHTML=t};
    const tall=R.rule==='marks';
    const draw=()=>{view.innerHTML='';
      view.append(h('div',{class:'cells'+(hintOn&&R.tags?' lab':'')},a.map((t,p)=>{const act=!fin&&(p===j-1||p===j);
        const b=h('button',{class:'cell'+(tall?' tall':' wide')+(act?' hi':'')+(fin?(chal&&a.join()!==want.join()?'':' ok'):''),onclick:()=>tap(p)},tall?h('span',{class:'two'},R.items[t][0],h('br'),R.items[t][1]):lab(R,R.items[t]),hintOn&&R.tags?h('small',{},R.tags[t]):null);if(fin)b.disabled=true;return b})));
      prompt.innerHTML=fin?'':`Which goes first? Tap it: <b>${lab(R,R.items[a[j-1]])}</b> or <b>${lab(R,R.items[a[j]])}</b>.`;
      info.innerHTML=`Questions the sort asked: <b>${q}</b>`+(chal?` · answers that broke the rule: <b>${bad}</b>`:'');
      nextB.style.display=!chal&&fin&&k<RS.length-1?'inline-block':'none';
      if(chal){const ok1=a.join()===want.join();testList(tl,['The list ends in the order the rule asks for','Every answer follows the rule'],fin?[ok1?'pass':'fail',bad?'fail':'pass']:['wait',bad?'fail':'wait'])}};
    const finish=pre=>{fin=true;pre=pre?pre+'<br>':'';
      if(!chal){say(pre+R.doneMsg,'good');if(k===RS.length-1&&ctx&&ctx.done)ctx.done();return}
      const ok=a.join()===want.join()&&!bad;
      if(ok){passed[k]=true;say(pre+`<b>All tests pass.</b> ${q} questions, every one answered by the rule. `+(R.doneMsg||''),'good');if(RS.every((_,t)=>passed[t])&&ctx&&ctx.done)ctx.done()}
      else say((a.join()===want.join()?`The list came out right, but ${bad} answer${bad===1?'':'s'} broke the rule; with other input that comparator would give a wrong order.`:`The rule's order is <b>${want.map(t=>lab(R,R.items[t])).join(', ')}</b>. The sort trusted your answers, so ${bad===1?'one wrong answer':'the wrong answers'} left the list out of order.`)+' Press Start over and try again.','bad')};
    const tap=p=>{if(fin)return;if(p!==j-1&&p!==j){say('Tap one of the two highlighted items: those are the two the sort is asking about.','bad');return}
      const L=a[j-1],Rt=a[j],c=cmpK(R.keys[L],R.keys[Rt]),pickRight=p===j,right=c>0;
      const first=right?Rt:L,second=right?L:Rt,okAns=pickRight===right;
      if(!okAns&&!chal){say(`Not that one. ${why(R,R.items[first],R.items[second])}`,'bad');return}
      q++;if(!okAns)bad++;
      if(pickRight){[a[j-1],a[j]]=[a[j],a[j-1]];j--;if(j===0){i++;j=i}}else{i++;j=i}
      const msg=okAns?`Yes. ${why(R,R.items[first],R.items[second])} ${pickRight?'The sort swaps them.':'They stay as they are.'}`:`Careful: ${why(R,R.items[first],R.items[second])} The sort trusts your answer and ${pickRight?'swapped them':'left them'} anyway.`;
      if(i>=n){finish(msg);draw();return}
      say(msg,okAns?'good':'bad');draw()};
    nextB.onclick=()=>play(k+1);
    const hint=h('button',{class:'btn ghost small',onclick:()=>{hintOn=true;say(R.hint||'Read the rule again and apply it to the two highlighted items only.');draw()}},'Hint');
    main.append(h('p',{html:`<b>Rule:</b> ${R.ruleText}`}),prompt,view,info);
    if(chal)main.append(h('p',{class:'small muted',style:'margin-top:10px'},'Tests'),tl);
    main.append(coach,h('div',{class:'row',style:'margin-top:8px'},nextB,chal?hint:null,h('button',{class:'btn ghost small',onclick:()=>play(k)},'Start over')));
    say(R.start||'The sort starts with the first two items.');draw()};
  if(chal){RS.forEach((c,t)=>tabs.append(h('button',{onclick:()=>play(t)},c.name)));box.append(tabs)}
  box.append(main);play(0)};

/* 3.2 bridge: build the comparator. Fill each blank of the code, run it on the items, compare with the rule's order.
   cfg.items, cfg.target (rule order, from Python), cfg.order (for place features), cfg.tpl {py,java,cpp} with {0},{1}, cfg.slots=[{label,right,opts:[{id,py,java,cpp,msg}]}] */
B.cmpbuild=(el,cfg,ctx)=>{
  const L=cfg.order||[],pos=x=>L.indexOf(x);
  const FE={lenA:[w=>w.length,1],lenD:[w=>w.length,-1],wordA:[w=>w,1],wordD:[w=>w,-1],first:[w=>w[0],1],
    placeLast:[x=>pos(x)<0?L.length:pos(x),1],placeZero:[x=>pos(x)<0?0:pos(x),1],placeNeg:[x=>pos(x)<0?-1:pos(x),1],valA:[x=>x,1],valD:[x=>x,-1],none:[x=>0,1]};
  const box=h('div',{class:'board'},h('div',{class:'cap'},cfg.title||'Build it'),cfg.intro?h('p',{html:cfg.intro}):null);el.append(box);
  const pick=cfg.slots.map(()=>null);let ran=false,won=false;
  const pre=h('pre',{class:'buildcode'}),rows=h('div'),runB=h('button',{class:'btn pri'},cfg.runLabel||'Run it on the items'),out=h('div'),tl=h('ul',{class:'tests'}),coach=h('div',{class:'coach'});
  const say=(t,c)=>{coach.className='coach '+(c||'');coach.innerHTML=t};
  const esc=s=>String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
  const fmtI=x=>typeof x==='string'?x:String(x);
  const result=()=>{if(cfg.results)return cfg.results[pick.join('|')];const lv=pick.map(i=>FE[i]);return cfg.items.slice().sort((a,b)=>{for(const [f,d] of lv){const p=f(a),q=f(b);if(p<q)return -d;if(p>q)return d}return 0})};
  const draw=()=>{const l=curLang(),t=cfg.tpl[l]||cfg.tpl.py;
    pre.innerHTML=esc(t).replace(/\{(\d)\}/g,(_,i)=>{const o=pick[i]===null?null:cfg.slots[i].opts.find(o=>o.id===pick[i]);return `<span class="blank${o?' on':''}">${o?esc(o[l]):' blank '+'①②③④'[i]+' '}</span>`});
    rows.innerHTML='';cfg.slots.forEach((s,i)=>{rows.append(h('p',{class:'small muted',style:'margin:10px 0 4px'},`Blank ${i+1}: ${s.label}`),h('div',{class:'chips'},s.opts.filter(o=>o[l]).map(o=>{const b=h('button',{class:'chip code'+(pick[i]===o.id?' win':''),onclick:()=>{pick[i]=o.id;ran=false;out.innerHTML='';say('Run it to see the order this code gives.');draw()}},o[l]||o.py);return b})))});
    runB.disabled=pick.some(x=>x===null);
    testList(tl,['Every blank is filled',cfg.testLabel||"The code’s order matches the rule"],[pick.every(x=>x!==null)?'pass':'wait',ran?(won?'pass':'fail'):'wait'])};
  runB.onclick=()=>{const r=result(),ok=r.map(fmtI).join()===cfg.target.map(fmtI).join();ran=true;
    out.innerHTML='';out.append(h('p',{class:'small muted',style:'margin:8px 0 0'},cfg.outLabel||'Your code gives:'),h('div',{class:'cells'},r.map((v,i)=>h('div',{class:'cell wide'+(fmtI(v)===fmtI(cfg.target[i])?' ok':' bad')},fmtI(v)))));
    const RW=cfg.results?['That is the right answer','Not the right answer']:['It matches the rule','Not what the rule gives'];
    if(ok){won=true;say(`${RW[0]}: <b>${cfg.target.map(fmtI).join(', ')}</b>. ${cfg.doneMsg||''}`,'good');ctx&&ctx.done&&ctx.done()}
    else{const wr=pick.map((p,k)=>p!==cfg.slots[k].right?k:-1).filter(k=>k>=0),i=wr[0],o=cfg.slots[i].opts.find(o=>o.id===pick[i]);
      say(wr.length>1?`${RW[1]} (that is ${cfg.target.map(fmtI).join(', ')}). Blanks ${wr.map(k=>k+1).join(' and ')} are both off. Change one at a time and run again to see what each one does.`:`${RW[1]} (that is ${cfg.target.map(fmtI).join(', ')}). Blank ${i+1}: ${o.msg}`,'bad')}
    draw()};
  onLang(box,()=>{const l=curLang();if(pick.some((p,i)=>p!==null&&!cfg.slots[i].opts.find(o=>o.id===p)[l])){pick.fill(null);ran=false;won=false;out.innerHTML='';say('New language: fill the blanks again.')}draw()});
  box.append(h('p',{class:'small muted',html:cfg.itemsText||('Items: '+cfg.items.map(fmtI).join(', '))}),pre,rows,h('div',{class:'row',style:'margin-top:10px'},runB),out,h('p',{class:'small muted',style:'margin-top:10px'},'Tests'),tl,coach);
  say('Tap a choice for each blank, then run the code.');draw()};

/* ===== Topic 4: intervals ===== */
/* shared timeline: rows of bars on an axis lo..hi. I=[{n,s,e}], o={lo,hi,t,hl:Set,ticks:fn(row)->bool, conv} */
const ivAxis=(lo,hi)=>{const st=hi-lo>10?2:1;return h('div',{class:'ivrow ivaxis'},h('span',{class:'ivn'},''),h('div',{class:'ivtrack'},Array.from({length:hi-lo+1},(_,k)=>k%st?null:h('b',{style:`left:${k/(hi-lo)*100}%`},lo+k))))};
const ivBar=(x,lo,hi,cls,conv)=>h('i',{class:'ivbar '+(cls||'')+(conv==='incl'?' incl':''),style:`left:${(x.s-lo)/(hi-lo)*100}%;width:${(x.e-x.s)/(hi-lo)*100}%`});
const ivConvTxt=c=>c==='incl'?'[s, e]: inside from s to e, both included':'[s, e): inside from s up to, but not including, e';
const ivIn=(x,t,c)=>c==='incl'?x.s<=t&&t<=x.e:x.s<=t&&t<x.e;
/* event order: by time; at a tie, [s,e) puts ends first, [s,e] puts starts first */
const ivEvents=(I,c)=>{const ev=[];I.forEach(x=>{ev.push({t:x.s,d:1,n:x.n});ev.push({t:x.e,d:-1,n:x.n})});return ev.sort((a,b)=>a.t-b.t||(c==='incl'?b.d-a.d:a.d-b.d)||(a.n<b.n?-1:1))};
const evLab=e=>`${e.t} · ${e.n} ${e.d>0?'in':'out'}`;

B.ivlab=(el,cfg,ctx)=>{
  const TK=cfg.tasks,chal=!!cfg.chal,box=h('div',{class:'board'},h('div',{class:'cap'},cfg.title||'Try it'),cfg.intro?h('p',{html:cfg.intro}):null);el.append(box);
  const tabs=h('div',{class:'tabs'}),main=h('div'),passed={};
  const play=k=>{const T=TK[k],I=T.iv,c=T.conv||'excl',lo=T.lo??0,hi=T.hi??10;let slips=0,fin=false,hintOn=false;
    if(chal)tabs.querySelectorAll('button').forEach((b,i)=>b.classList.toggle('on',i===k));main.innerHTML='';
    const view=h('div'),acts=h('div',{class:'row'}),coach=h('div',{class:'coach'}),tl=h('ul',{class:'tests'}),info=h('p',{class:'small muted'});
    const say=(t,cl)=>{coach.className='coach '+(cl||'');coach.innerHTML=t};
    const fmt=h('pre',{class:'ivfmt'},T.fmt||'');
    // state per mode
    let row=0,tapS=null,drawn=I.map(()=>null);            // draw
    let sel=new Set();                                     // inside
    const EV=ivEvents(I,c);let done=[];const pool=(T.shuffle||EV.map((_,i)=>i)).map(i=>EV[i]); // events
    let peakPick=null;
    const finish=(msg)=>{fin=true;say(msg,'good');if(!chal){ctx&&ctx.done&&ctx.done();return}
      if(!slips){passed[k]=true;if(TK.every((_,i)=>passed[i])&&ctx&&ctx.done)ctx.done()}else coach.innerHTML+=' <br>One test needs a clean run: press Start over and do it with no slips.'};
    const slip=(t)=>{slips++;say(t,'bad');draw()};
    const draw=()=>{view.innerHTML='';
      const showBars=T.mode==='events'||T.mode==='draw'||T.bars||hintOn;
      const tr=h('div',{class:'ivtl'});tr.append(ivAxis(lo,hi));
      I.forEach((x,i)=>{const track=h('div',{class:'ivtrack'});
        if(T.mode==='draw'){const d=drawn[i];if(d)track.append(ivBar(d,lo,hi,'',c));else if(i===row&&tapS!==null)track.append(h('i',{class:'ivdot',style:`left:${(tapS-lo)/(hi-lo)*100}%`}));
          if(i===row&&!fin)for(let t=lo;t<=hi;t++)track.append(h('button',{class:'ivtick',style:`left:${(t-lo)/(hi-lo)*100}%`,'aria-label':'time '+t,onclick:()=>tapT(t)}))}
        else if(showBars)track.append(ivBar(x,lo,hi,(T.mode==='inside'&&fin&&ivIn(x,T.t,c))?'in':'',c));
        if(T.mode==='inside'&&(showBars))track.append(h('div',{class:'ivline',style:`left:${(T.t-lo)/(hi-lo)*100}%`}));
        const lab=T.mode==='inside'?h('button',{class:'ivn btn sm'+(sel.has(i)?' pri':''),onclick:()=>tog(i)},x.n):h('span',{class:'ivn'+(T.mode==='draw'&&i===row&&!fin?' cur':'')},x.n);
        if(T.mode==='inside'&&fin)lab.disabled=true;
        tr.append(h('div',{class:'ivrow'},lab,track))});
      if(showBars)view.append(tr);
      else if(T.mode==='inside')view.append(h('div',{class:'row'},I.map((x,i)=>{const b=h('button',{class:'btn sm'+(sel.has(i)?' pri':''),onclick:()=>tog(i)},`${x.n} (index ${i})`);if(fin)b.disabled=true;return b})));
      if(T.mode==='events'||T.mode==='peak'){const ord=T.mode==='peak'?EV:done;let cnt=0;
        view.append(h('p',{class:'small muted',style:'margin:8px 0 2px'},T.mode==='peak'?'Events in order, with the count after each:':'Your order so far, with the count inside after each event:'));
        view.append(h('div',{class:'chips evs'},ord.map((e,j)=>{cnt+=e.d;const show=T.mode==='events'||fin||peakPick===j;const b=h(T.mode==='peak'?'button':'span',{class:'chip'+(T.mode==='peak'&&fin&&j===T.peak?' win':''),onclick:T.mode==='peak'?()=>peak(j):null},evLab(e),show?h('b',{},' → '+cnt):null);if(T.mode==='peak'&&fin)b.disabled=true;return b})));
        if(T.mode==='events'&&!fin){view.append(h('p',{class:'small muted',style:'margin:8px 0 2px'},'Tap the next event:'),h('div',{class:'chips'},pool.filter(e=>!done.includes(e)).map(e=>h('button',{class:'chip',onclick:()=>pickE(e)},evLab(e)))))}}
      if(T.mode==='inside'&&!fin){acts.innerHTML='';acts.append(h('button',{class:'btn pri',onclick:check},`Check who is inside at t = ${T.t}`))}else acts.innerHTML='';
      info.innerHTML=T.mode==='draw'?(fin?'':`Draw <b>${I[row].n}</b>: tap its start, then its end.`):T.mode==='inside'?`Tap everyone inside at <b>t = ${T.t}</b>, then Check.`:T.mode==='events'?(fin?'':`Process the events in time order.`):(fin?'':'Tap the event right after which the most people are inside.');
      if(chal)testList(tl,[T.goal,'Done with no slips'],fin?['pass',slips?'fail':'pass']:['wait',slips?'fail':'wait'])};
    const tapT=t=>{const x=I[row];
      if(tapS===null){if(t!==x.s){slip(T.src==='arrays'?`${x.n} is index ${row}: its start is starts[${row}] = ${x.s}, not ${t}.`+(I.some((y,j)=>j!==row&&y.s===t)?` ${t} is someone else’s start.`:''):`${x.n} is the pair [${x.s}, ${x.e}]: it starts at ${x.s}, not ${t}.`);return}tapS=t;say(`Start ${t}. Now tap where ${x.n} ends.`);draw();return}
      if(t!==x.e){slip(T.src==='arrays'?`${x.n} ends at ends[${row}] = ${x.e}, not ${t}. Index ${row} pairs starts[${row}] with ends[${row}].`+(I.some((y,j)=>j!==row&&y.e===t)?` ${t} is the end of someone else.`:''):`${x.n} ends at ${x.e}, not ${t}.`);return}
      drawn[row]={s:x.s,e:x.e};tapS=null;row++;
      if(row===I.length){finish(T.doneMsg||'All drawn.');draw();return}
      say(`${x.n} is drawn: ${x.s} to ${x.e}. Next: ${I[row].n}.`,'good');draw()};
    const tog=i=>{if(fin)return;sel.has(i)?sel.delete(i):sel.add(i);draw()};
    const check=()=>{const want=new Set(I.map((x,i)=>ivIn(x,T.t,c)?i:-1).filter(i=>i>=0));
      const miss=[...want].filter(i=>!sel.has(i)),extra=[...sel].filter(i=>!want.has(i));
      if(!miss.length&&!extra.length){draw();finish(`Right: ${want.size?[...want].map(i=>I[i].n).join(' and '):'nobody'} ${want.size===1?'is':'are'} inside at t = ${T.t}. `+(T.doneMsg||''));draw();return}
      const p=[];const why=(x,inside)=>{if(x.e===T.t)return c==='incl'?`${x.n} leaves at ${x.e}, and with [s, e] the end counts, so ${x.n} is still inside.`:`${x.n} leaves at ${x.e}, and with [s, e) the end is not included, so ${x.n} is already gone.`;
        if(x.s===T.t)return `${x.n} arrives at ${x.s}, and the start always counts, so ${x.n} is inside.`;return inside?`${x.n} is there from ${x.s} to ${x.e}, which covers ${T.t}.`:`${x.n} is there from ${x.s} to ${x.e}, which does not cover ${T.t}.`};
      miss.forEach(i=>p.push(why(I[i],true)));extra.forEach(i=>p.push(why(I[i],false)));slip(p.join(' '))};
    const pickE=e=>{const nx=EV[done.length];if(e===nx){done.push(e);
        if(done.length===EV.length){draw();finish(T.doneMsg||'All events in order.');draw();return}
        const tie=EV.filter(z=>z.t===e.t).length>1;say(tie?`Yes. Two events at ${e.t}: `+(c==='incl'?`with [s, e] someone leaving at ${e.t} is still inside at ${e.t}, so the arrival comes first.`:`with [s, e) someone leaving at ${e.t} is gone at ${e.t}, so the departure comes first.`):`Yes: ${evLab(e)} is next.`,'good');draw();return}
      if(e.t>nx.t){slip(`${evLab(nx)} happens earlier, at ${nx.t}.`);return}
      slip(c==='incl'?`At ${e.t} two things happen. With [s, e], ${nx.n} is inside at ${e.t} too, so process the arrival before the departure. Otherwise the count drops too early.`:`At ${e.t} two things happen. With [s, e), whoever leaves at ${e.t} is already gone at ${e.t}, so process the departure first. Otherwise the count is one too high at ${e.t}.`)};
    const peak=j=>{if(fin)return;peakPick=j;const cs=[];let q=0;EV.forEach(e=>{q+=e.d;cs.push(q)});const mx=Math.max(...cs);
      if(cs[j]===mx){draw();finish(`Yes: ${cs[j]} inside right after ${evLab(EV[j])}. `+(T.doneMsg||''));draw();return}
      slip(`After ${evLab(EV[j])} the count is ${cs[j]}. `+(EV[j].d<0?'A departure can only lower the count, so a peak always comes right after an arrival. ':'')+`Look for a higher one.`)};
    const hint=h('button',{class:'btn ghost small',onclick:()=>{hintOn=true;say(T.hint||'Draw the intervals on the timeline and look at the edges.');draw()}},'Hint');
    main.append(...[h('p',{html:T.q||''}),T.fmt?fmt:null,h('p',{class:'small muted'},'Rule: '+ivConvTxt(c)),view,info,acts].filter(Boolean));
    if(chal)main.append(h('p',{class:'small muted',style:'margin-top:10px'},'Tests'),tl);
    main.append(coach,h('div',{class:'row',style:'margin-top:8px'},T.hint?hint:null,h('button',{class:'btn ghost small',onclick:()=>play(k)},'Start over')));
    say(T.start||'Go.');draw()};
  if(chal){TK.forEach((t,i)=>tabs.append(h('button',{onclick:()=>play(i)},t.name)));box.append(tabs)}
  box.append(main);play(0)};

/* merge by hand (unsorted, tap two overlapping bars) or walk (sorted, Merge / New per interval). cfg.iv=[[s,e]], cfg.mode, touching intervals merge */
B.ivmerge=(el,cfg,ctx)=>{
  const hand=cfg.mode==='hand',lo=cfg.lo??0,hi=cfg.hi??20;
  const box=h('div',{class:'board'},h('div',{class:'cap'},cfg.title||'Merge'),cfg.intro?h('p',{html:cfg.intro}):null);el.append(box);
  const view=h('div'),acts=h('div',{class:'row'}),info=h('p',{class:'small muted'}),coach=h('div',{class:'coach'});
  const say=(t,c)=>{coach.className='coach '+(c||'');coach.innerHTML=t};
  const ov=(a,b)=>a[0]<=b[1]&&b[0]<=a[1];
  let L,sel,checks,res,cur,k,fin;
  const reset=()=>{L=cfg.iv.map(x=>x.slice());sel=null;checks=0;res=[];k=1;fin=false;if(!hand){L.sort((a,b)=>a[0]-b[0]);cur=L[0].slice()}};
  const lab=x=>`[${x[0]}, ${x[1]}]`;
  const draw=()=>{view.innerHTML='';const tr=h('div',{class:'ivtl'});tr.append(ivAxis(lo,hi));
    if(hand)L.forEach((x,i)=>tr.append(h('div',{class:'ivrow'},h('button',{class:'ivn btn sm'+(sel===i?' pri':''),'data-iv':x.join(','),onclick:()=>tap(i)},lab(x)),h('div',{class:'ivtrack'},ivBar({s:x[0],e:x[1]},lo,hi,sel===i?'in':'')))));
    else{L.forEach((x,i)=>tr.append(h('div',{class:'ivrow'},h('span',{class:'ivn'+(i===k&&!fin?' cur':'')},lab(x)),h('div',{class:'ivtrack'},ivBar({s:x[0],e:x[1]},lo,hi,i<k?'dim':i===k&&!fin?'in':'')))));
      tr.append(h('div',{class:'ivrow res'},h('span',{class:'ivn'},'merged'),h('div',{class:'ivtrack'},res.concat(fin?[]:[cur]).map((x,j)=>ivBar({s:x[0],e:x[1]},lo,hi,j===res.length?'cur':'done')))))}
    view.append(tr);
    if(hand)info.innerHTML=`Intervals left: <b>${L.length}</b> · pairs you compared: <b>${checks}</b>`;
    else info.innerHTML=fin?`Result: <b>${res.map(lab).join(' ')}</b>`:`Merged so far: <b>${res.concat([cur]).map(lab).join(' ')}</b> · next: <b>${lab(L[k])}</b>`;
    acts.innerHTML='';
    if(hand&&!fin)acts.append(h('button',{class:'btn',onclick:noneLeft},'No two overlap now'));
    if(!hand&&!fin)acts.append(h('button',{class:'btn',onclick:()=>dec(true)},'Merge into it'),h('button',{class:'btn',onclick:()=>dec(false)},'Start a new one'))};
  const tap=i=>{if(fin)return;if(sel===null){sel=i;say(`${lab(L[i])} picked. Tap another interval to compare.`);draw();return}
    if(sel===i){sel=null;say('Unpicked.');draw();return}
    checks++;const a=L[sel],b=L[i];
    if(!ov(a,b)){say(`${lab(a)} and ${lab(b)} do not overlap: one ends before the other starts.`,'bad');sel=null;draw();return}
    const m=[Math.min(a[0],b[0]),Math.max(a[1],b[1])];L=L.filter((_,j)=>j!==sel&&j!==i);L.push(m);sel=null;
    say(`They overlap${a[1]===b[0]||b[1]===a[0]?' (they touch, and touching counts)':''}: merged into ${lab(m)}.`,'good');draw()};
  const noneLeft=()=>{for(let i=0;i<L.length;i++)for(let j=i+1;j<L.length;j++)if(ov(L[i],L[j])){say(`Not yet: ${lab(L[i])} and ${lab(L[j])} still overlap.`,'bad');return}
    fin=true;const n=cfg.iv.length;say(`Done: ${L.slice().sort((a,b)=>a[0]-b[0]).map(lab).join(' ')}. You compared ${checks} pairs. To be sure nothing overlaps you have to look across every pair: ${n} intervals have ${n*(n-1)/2} pairs, and 10⁵ intervals have 5×10⁹.`,'good');ctx&&ctx.done&&ctx.done();draw()};
  const dec=m=>{const x=L[k],truth=x[0]<=cur[1];
    if(m!==truth){say(truth?`${lab(x)} starts at ${x[0]}, which is not after the merged end ${cur[1]}, so it overlaps${x[0]===cur[1]?' (it touches, and touching merges)':''}.`:`${lab(x)} starts at ${x[0]}, after the merged end ${cur[1]}. Nothing later can reach back to ${lab(cur)}: every later interval starts even later.`,'bad');return}
    if(truth){const old=cur[1];cur[1]=Math.max(cur[1],x[1]);say(x[1]<=old?`Merged. ${lab(x)} sits inside ${lab([cur[0],old])}, so the end stays ${old}: take the bigger end, not the newer one.`:`Merged: the end grows to ${cur[1]}.`,'good')}
    else{res.push(cur);cur=x.slice();say(`New one. ${lab(res[res.length-1])} is finished: sorted by start, no later interval can overlap it.`,'good')}
    k++;if(k===L.length){res.push(cur);fin=true;say(coach.innerHTML+` That was ${L.length-1} decisions, one per interval after the first.`,'good');ctx&&ctx.done&&ctx.done()}draw()};
  box.append(view,info,acts,coach,h('div',{class:'row',style:'margin-top:8px'},h('button',{class:'btn ghost small',onclick:()=>{reset();say('Start again.');draw()}},'Start over')));
  reset();say(hand?'Tap two intervals that overlap to merge them. Keep going until no two overlap.':`Sorted by start. The first interval, ${lab(L[0])}, is the merged one so far. Decide for each next interval.`);draw()};

/* 4.2 challenge, a program's view: no picture, only the list. The learner can sort and compare neighbours in the list.
   "Clash found" needs a checked clashing pair; "No clash" needs every neighbour checked after a sort by start or end. Budget n-1 checks. The timeline shows only at the end. */
B.clash=(el,cfg,ctx)=>{
  const SC=cfg.scen,box=h('div',{class:'board'},h('div',{class:'cap'},cfg.title||'Challenge'),cfg.intro?h('p',{html:cfg.intro}):null);el.append(box);
  const tabs=h('div',{class:'tabs'}),main=h('div'),passed={};
  const play=k=>{const C=SC[k],lo=C.lo??0,hi=C.hi??20,n=C.iv.length;let L=C.iv.map(x=>x.slice()),key=null,seen=new Set(),checks=0,found=null,fin=false,res=null,hintOn=false;
    tabs.querySelectorAll('button').forEach((b,i)=>b.classList.toggle('on',i===k));main.innerHTML='';
    const view=h('div'),keys=h('div',{class:'row'}),acts=h('div',{class:'row'}),info=h('p',{class:'small muted'}),tl=h('ul',{class:'tests'}),coach=h('div',{class:'coach'});
    const say=(t,c)=>{coach.className='coach '+(c||'');coach.innerHTML=t};
    const lab=x=>`[${x[0]}, ${x[1]})`,cl=(a,b)=>a[0]<b[1]&&b[0]<a[1];
    const pairs=[];L.forEach((a,i)=>L.forEach((b,j)=>{if(i<j&&cl(a,b))pairs.push([a,b])}));const has=pairs.length>0;
    const proof=()=>(key==='start'||key==='end')&&seen.size===n-1;
    const draw=()=>{view.innerHTML='';
      view.append(h('p',{class:'small muted',style:'margin:4px 0 2px'},key?`The list, sorted by ${key}:`:'The list, as it arrives:'),h('div',{class:'chips'},L.map(x=>h('span',{class:'chip'+(fin&&found&&(x===found[0]||x===found[1])?' win':'')},lab(x)))));
      if(!fin){const pr=h('div',{class:'chips'});for(let i=1;i<n;i++){const s=seen.has(i),nxt=hintOn&&key&&key!=='length'&&!s&&[...Array(i).keys()].every(j=>j===0||seen.has(j));
          pr.append(h('button',{class:'chip'+(s?' out':'')+(nxt?' win':''),onclick:()=>chk(i)},`${lab(L[i-1])} vs ${lab(L[i])}`))}
        view.append(h('p',{class:'small muted',style:'margin:8px 0 2px'},'Compare two neighbours in the list:'),pr)}
      else{const tr=h('div',{class:'ivtl'});tr.append(ivAxis(lo,hi));
        L.forEach(x=>tr.append(h('div',{class:'ivrow'},h('span',{class:'ivn'},lab(x)),h('div',{class:'ivtrack'},ivBar({s:x[0],e:x[1]},lo,hi,pairs.some(p=>p.includes(x))?'in':'')))));
        view.append(h('p',{class:'small muted',style:'margin:10px 0 2px'},'Now the picture a person would see:'),tr)}
      keys.innerHTML='';if(!fin)keys.append(h('span',{class:'small muted'},'Sort by:'),...['start','end','length'].map(kk=>h('button',{class:'btn sm'+(key===kk?' pri':''),onclick:()=>sortBy(kk)},kk)));
      acts.innerHTML='';if(!fin)acts.append(h('button',{class:'btn',onclick:()=>verdict(true)},'Clash found'),h('button',{class:'btn',onclick:()=>verdict(false)},'No clash'));
      info.innerHTML=`Checks so far: <b>${checks}</b> (budget ${n-1}). Checking every pair would take ${n*(n-1)/2}.`;
      testList(tl,['Give the right answer, backed by your checks',`Use at most ${n-1} checks`],fin?[res?'pass':'fail',checks<=n-1?'pass':'fail']:['wait',checks>n-1?'fail':'wait'])};
    const sortBy=kk=>{if(key===kk)return;key=kk;seen=new Set();const f={start:x=>x[0],end:x=>x[1],length:x=>x[1]-x[0]}[kk];L.sort((a,b)=>f(a)-f(b)||a[0]-b[0]);
      say(kk==='length'?`Sorted by length. A short and a long meeting can sit far apart in this list and still overlap in time, so neighbours here prove nothing.`:`Sorted by ${kk}. Now the list runs in time order: if any two clash, some pair of neighbours clashes. ${n-1} checks settle it.`,kk==='length'?'bad':'good');draw()};
    const chk=i=>{if(seen.has(i))return;seen.add(i);checks++;const a=L[i-1],b=L[i];
      if(cl(a,b)&&!found)found=[a,b];
      say(cl(a,b)?`${lab(a)} and ${lab(b)} clash: one starts before the other ends.`:`${lab(a)} and ${lab(b)} do not clash${b[0]===a[1]||a[0]===b[1]?' (one ends exactly when the other starts, which is fine)':''}.`+(!key&&checks===2?' These are neighbours only in the order the list arrived, which is not time order.':''),cl(a,b)?'good':'');draw()};
    const verdict=v=>{fin=true;let t='';
      if(v){res=has&&!!found;t=!has?'No pair clashes. ':!found?`There is a clash, but your checks have not found it yet. A program can only report what it has compared. `:`Right: ${lab(found[0])} and ${lab(found[1])} clash. `}
      else{res=!has&&proof();t=has?`There is a clash: ${lab(pairs[0][0])} and ${lab(pairs[0][1])}. `+(key==='length'?'Sorting by length kept them apart in the list. ':!key?'In the unsorted list they are not neighbours. ':'You stopped before checking that pair of neighbours. '):
        key==='length'?'The answer is right, but the checks do not prove it: after a sort by length, clean neighbours say nothing about time. ':!key?'The answer is right, but the checks do not prove it: neighbours in the unsorted list are not neighbours in time. ':seen.size<n-1?`The answer is right, but you checked ${seen.size} of ${n-1} neighbour pairs; an unchecked pair could clash. `:'Right: after a sort by '+key+', all neighbours are clean, so no two meetings clash. '}
      const ok=res&&checks<=n-1;if(res&&checks>n-1)t+=`It took ${checks} checks; one sort by start and ${n-1} neighbour checks is enough. `;
      if(ok){t=`<b>All tests pass.</b> `+t+`One sort, then at most ${n-1} checks instead of ${n*(n-1)/2}.`;passed[k]=true;if(SC.every((_,j)=>passed[j])&&ctx&&ctx.done)ctx.done()}else t+='Press Start over.';
      say(t,ok?'good':'bad');draw()};
    const hint=h('button',{class:'btn ghost small',onclick:()=>{hintOn=true;say(key&&key!=='length'?'Check the neighbours left to right; the outlined pair is next.':'Sort by start first: then a clash, if any, sits between two neighbours.');draw()}},'Hint');
    main.append(h('p',{html:C.goal}),keys,view,info,acts,h('p',{class:'small muted',style:'margin-top:10px'},'Tests'),tl,coach,h('div',{class:'row',style:'margin-top:8px'},hint,h('button',{class:'btn ghost small',onclick:()=>play(k)},'Start over')));
    say('You are the program: no picture, just the list. You may sort it and compare neighbours, one check at a time.');draw()};
  SC.forEach((c,i)=>tabs.append(h('button',{onclick:()=>play(i)},c.name)));box.append(tabs,main);play(0)};
