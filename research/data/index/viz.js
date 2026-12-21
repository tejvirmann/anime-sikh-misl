/* Visual views: timeline lanes, people network, story chains. Uses d3 v7. Globals from the explorer: DATA,BYID,cnt,chips,cur,RK,$,esc,openS,setP,setView,VIEW */
const VZ={all:false,K:22,order:'first',hubs:false,links:false,N:50,minw:3,color:'side',hidK:new Set(),sel:null};
const ERAS=[[1708,1716,'Banda',"#d9a76a"],[1716,1748,'Survival',"#8fb08a"],[1748,1765,'Dal Khalsa',"#7f9bd0"],[1765,1799,'The misls',"#b48ac4"],[1799,1830,'Ranjit Singh',"#d68a8a"]];
const SIDEC={sikh:'#2a9d5c',mughal:'#d4532f',afghan:'#b0782a',hindu:'#e0a100',british:'#4a82c8',persian:'#b0782a',maratha:'#e0a100',muslim:'#d4532f',other:'#8a8a8a'};
const KINDS=[...new Set(DATA.map(d=>d.k))].filter(Boolean).sort();
const KP=[...d3.schemeTableau10,...d3.schemeSet3];const kcol=k=>KP[KINDS.indexOf(k)%KP.length]||'#888';
const tip=(()=>{const t=document.createElement('div');t.style.cssText='position:fixed;z-index:9;background:var(--c);color:var(--fg);border:1px solid var(--l);border-radius:6px;padding:6px 9px;font-size:12.5px;max-width:320px;pointer-events:none;display:none;box-shadow:0 2px 8px #0003';document.body.appendChild(t);return t})();
const showTip=(ev,h)=>{tip.innerHTML=h;tip.style.display='block';const w=tip.offsetWidth;tip.style.left=Math.min(innerWidth-w-8,ev.clientX+14)+'px';tip.style.top=(ev.clientY+14)+'px'};const hideTip=()=>tip.style.display='none';
const yr=d=>(d.e?'~':'')+d.y;
const GRP=/^(Singhs?|Sikhs?|Dal Khalsa|Khalsa|Mughals?|Marathas?|Afghans?|Sikh chiefs|Sikh sardars|Misls?)$/i;
function pool(r,n){const c={};r.forEach(d=>d.pe.forEach(p=>{if(GRP.test(p)&&!chips.includes(p))return;if(VZ.hubs||cnt[p]<=600||chips.includes(p))c[p]=(c[p]||0)+1}));return Object.entries(c).sort((a,b)=>b[1]-a[1]).slice(0,n)}
function vsize(){const bar=$('vizbar').offsetHeight;return [$('mid').clientWidth-20,Math.max(360,innerHeight-bar-110)]}
function ctl(html){return `<div class=vc>${html}</div>`}
function bindCtl(){document.querySelectorAll('#vizbar [data-z]').forEach(e=>e.oninput=()=>{const k=e.dataset.z;VZ[k]=e.type=='checkbox'?e.checked:(e.type=='range'?+e.value:e.value);if(k!='sel')drawViz(filt())})}
function legendKinds(){return `<div class=lg>${KINDS.map(k=>`<span data-hk="${k}" style="${VZ.hidK.has(k)?'opacity:.3':''}"><i style="background:${kcol(k)}"></i>${k}</span>`).join('')}</div>`}
document.addEventListener('click',e=>{const t=e.target.closest('[data-hk]');if(t){const k=t.dataset.hk;VZ.hidK.has(k)?VZ.hidK.delete(k):VZ.hidK.add(k);drawViz(filt())}});
function drawViz(r){if(VIEW=='list')return;
 const chp=chips.map(c=>`<span class=chip data-x="${esc(c)}">${esc(c)} ×</span>`).join('');
 let h=chp+`<span class=m>${r.length} stories match the filters on the left.</span>`;
 if(VIEW=='time')h+=ctl(`<b>Timeline lanes.</b> Each row is a person, each dot a story, placed by year. <label>People <input type=range data-z=K min=6 max=50 value=${VZ.K}> ${VZ.K}</label> <label>Order <select data-z=order><option value=first ${VZ.order=='first'?'selected':''}>first appearance</option><option value=count ${VZ.order=='count'?'selected':''}>most stories</option></select></label> <label><input type=checkbox data-z=hubs ${VZ.hubs?'checked':''}> include very common people</label> <label><input type=checkbox data-z=links ${VZ.links?'checked':''}> reading links</label><label><input type=checkbox data-z=all ${VZ.all?'checked':''}> include years before 1705 / after 1830</label><details><summary class=m>How to read this</summary><span class=m>Scroll to zoom the years, drag to pan, double-click to reset. Hover a dot to see where else that story appears. Bars on top = stories per year. Coloured bands = eras. A vertical line joins people who share one story.</span></details>`)+legendKinds();
 if(VIEW=='net')h+=ctl(`<b>People network.</b> A line = two people share stories (thicker = more). <label>People <input type=range data-z=N min=20 max=150 value=${VZ.N}> ${VZ.N}</label> <label>Min shared stories <input type=range data-z=minw min=1 max=10 value=${VZ.minw}> ${VZ.minw}</label> <label>Colour <select data-z=color><option value=side ${VZ.color=='side'?'selected':''}>side</option><option value=era ${VZ.color=='era'?'selected':''}>era they appear in</option></select></label> <label><input type=checkbox data-z=hubs ${VZ.hubs?'checked':''}> include very common people</label><details><summary class=m>How to read this</summary><span class=m>Hover to isolate someone's circle, click to select, drag to move, scroll to zoom. Click a line to list the stories two people share.</span></details>`)+`<div id=netlg class=lg></div><div id=selp></div>`;
 if(VIEW=='chain')h+=ctl(`<b>Story chains.</b> Each dot is a story (left to right = time, row = its main person); an arrow means "read this next" (suggested, not verified). <label>People rows <input type=range data-z=K min=6 max=40 value=${VZ.K}> ${VZ.K}</label> <label><input type=checkbox data-z=hubs ${VZ.hubs?'checked':''}> include very common people</label><label><input type=checkbox data-z=all ${VZ.all?'checked':''}> include years before 1705 / after 1830</label><details><summary class=m>How to read this</summary><span class=m>Click a story to light up everything before and after it in its chain. Up to 450 stories are drawn (most widely told first); narrow the filters to see others.</span></details>`)+legendKinds();
 $('vizbar').innerHTML=h;bindCtl();
 const [W,H]=vsize();$('viz').style.height=H+'px';
 if(VIEW=='time')timeline(r,W,H);else if(VIEW=='net')network(r,W,H);else chain(r,W,H)}
function bands(g,x,L,top,bot,W){const b=g.append('g');ERAS.forEach(([a,z,n,c])=>{b.append('rect').attr('class','era').attr('fill',c).attr('opacity',.16).attr('y',top).attr('height',bot-top).datum([a,z]);b.append('text').attr('class','eral').attr('fill',c).attr('y',top+11).attr('font-size',11).attr('font-weight',700).text(n).datum([a,z])});
 return ()=>{b.selectAll('rect.era').attr('x',d=>Math.max(L,x(d[0]))).attr('width',d=>Math.max(0,Math.min(W,x(d[1]))-Math.max(L,x(d[0]))));b.selectAll('text.eral').attr('x',d=>Math.max(L,x(d[0]))+4).attr('display',d=>x(d[1])-Math.max(L,x(d[0]))>60?null:'none')}}
function laneSetup(r,K){const D=r.filter(d=>d.y!=null&&!VZ.hidK.has(d.k)&&(VZ.all||(d.y>=1705&&d.y<=1830)));let P=pool(D,K);
 const first={};D.forEach(d=>d.pe.forEach(p=>{first[p]=Math.min(first[p]??1e9,d.y)}));
 if(VZ.order=='first')P.sort((a,b)=>first[a[0]]-first[b[0]]||b[1]-a[1]);
 const row={};P.forEach((p,i)=>row[p[0]]=i);return{D,P,row}}
function timeline(r,W,H){const host=d3.select('#viz').html('');const {D,P,row}=laneSetup(r,VZ.K);
 if(!D.length||!P.length){host.html('<p class=m>No dated stories match.</p>');return}
 const L=150,T=70,LH=26,y0=d3.min(D,d=>d.y)-1,y1=d3.max(D,d=>d.y)+1,HH=Math.max(H,T+P.length*LH+30);
 const x0=d3.scaleLinear([y0,y1],[L,W-12]);let x=x0;
 const svg=host.append('div').style('height',H+'px').style('overflow-y','auto').append('svg').attr('width',W).attr('height',HH).attr('font-size',11).style('color','var(--fg)');
 svg.append('clipPath').attr('id','clp').append('rect').attr('x',L).attr('y',0).attr('width',W-L).attr('height',HH);
 const plot=svg.append('g').attr('clip-path','url(#clp)');const upB=bands(plot,x,L,0,HH,W);
 const hist=d3.rollup(D,v=>v.length,d=>d.y);const hmax=d3.max(hist.values());const hs=d3.scaleLinear([0,hmax],[0,26]);
 const hg=plot.append('g');const hb=hg.selectAll('rect').data([...hist]).join('rect').attr('fill','var(--a)').attr('opacity',.55);
 const axis=plot.append('g');const gl=plot.append('g');
 P.forEach((p,i)=>{plot.append('line').attr('class','lane').attr('x1',L).attr('x2',W).attr('y1',T+i*LH).attr('y2',T+i*LH).attr('stroke','var(--l)').attr('stroke-dasharray','2 4');
  const ys=D.filter(d=>d.pe.includes(p[0])).map(d=>d.y);gl.append('rect').datum([d3.min(ys),d3.max(ys)]).attr('y',T+i*LH-9).attr('height',18).attr('rx',9).attr('fill','var(--a)').attr('opacity',.09)});
 const lab=svg.append('g');P.forEach((p,i)=>lab.append('text').attr('x',L-8).attr('y',T+i*LH+4).attr('text-anchor','end').style('cursor','pointer').attr('fill','currentColor').text(p[0].slice(0,22)+' '+p[1]).on('click',()=>{setP(p[0],false);setView('list')}));
 const pts=[];D.forEach(d=>{const rs=d.pe.filter(p=>p in row);rs.forEach(p=>pts.push({d,i:row[p],cy:T+row[p]*LH+(((+d.id.slice(2)*7)%9)-4)}))});
 const multi=D.map(d=>({d,rs:d.pe.filter(p=>p in row).map(p=>row[p])})).filter(o=>o.rs.length>1);
 const cl=plot.append('g').selectAll('line').data(multi).join('line').attr('stroke',o=>kcol(o.d.k)).attr('opacity',.3).attr('y1',o=>T+Math.min(...o.rs)*LH).attr('y2',o=>T+Math.max(...o.rs)*LH);
 const byId=new Map();pts.forEach(p=>{if(!byId.has(p.d.id))byId.set(p.d.id,p)});
 let lk=null;if(VZ.links){const ed=[];D.forEach(d=>{if(d.nx&&byId.has(d.id)&&byId.has(d.nx))ed.push([byId.get(d.id),byId.get(d.nx)])});lk=plot.append('g').selectAll('path').data(ed).join('path').attr('fill','none').attr('stroke','var(--m)').attr('opacity',.4).attr('stroke-width',1)}
 const dots=plot.append('g').selectAll('circle').data(pts).join('circle').attr('r',p=>3+Math.min(p.d.tr,8)*.45).attr('fill',p=>kcol(p.d.k)).attr('stroke','var(--bg)').attr('stroke-width',.7).attr('cy',p=>p.cy).style('cursor','pointer')
  .on('mouseenter',(ev,p)=>{dots.attr('opacity',q=>q.d.id==p.d.id?1:.25).attr('stroke',q=>q.d.id==p.d.id?'#000':'var(--bg)');showTip(ev,`<b>${esc(p.d.t)}</b><br>${yr(p.d)} · ${p.d.k} · ${p.d.tr} traditions · ${p.d.p} pages<br><span class=m>${esc(p.d.pe.slice(0,6).join(', '))}</span>`)})
  .on('mousemove',(ev)=>showTip(ev,tip.innerHTML)).on('mouseleave',()=>{dots.attr('opacity',1).attr('stroke','var(--bg)');hideTip()}).on('click',(ev,p)=>openS(p.d.id));
 function upd(){hb.attr('x',d=>x(d[0])-Math.max(1,(x(1)-x(0))/2)+.5).attr('width',d=>Math.max(1,(x(1)-x(0))-1)).attr('y',d=>T-26-hs(d[1])).attr('height',d=>hs(d[1]));
  const step=(x.domain()[1]-x.domain()[0])>60?10:(x.domain()[1]-x.domain()[0])>25?5:1;axis.selectAll('*').remove();
  for(let y=Math.ceil(x.domain()[0]/step)*step;y<=x.domain()[1];y+=step){axis.append('line').attr('x1',x(y)).attr('x2',x(y)).attr('y1',T-20).attr('y2',HH).attr('stroke','var(--l)');axis.append('text').attr('x',x(y)).attr('y',T-10).attr('text-anchor','middle').attr('fill','var(--m)').text(y)}
  gl.selectAll('rect').attr('x',d=>x(d[0])-6).attr('width',d=>x(d[1])-x(d[0])+12);cl.attr('x1',o=>x(o.d.y)).attr('x2',o=>x(o.d.y));dots.attr('cx',p=>x(p.d.y));upB();
  if(lk)lk.attr('d',([a,b])=>{const x1=x(a.d.y),x2=x(b.d.y),y1=a.cy,y2=b.cy;return `M${x1},${y1}Q${(x1+x2)/2},${Math.min(y1,y2)-14} ${x2},${y2}`})}
 svg.append('text').attr('x',L-8).attr('y',20).attr('text-anchor','end').attr('fill','var(--m)').text('stories per year');
 const z=d3.zoom().scaleExtent([1,40]).translateExtent([[L,0],[W,HH]]).extent([[L,0],[W,HH]]).on('zoom',ev=>{x=ev.transform.rescaleX(x0);upd()});
 svg.call(z).on('dblclick.zoom',null).on('dblclick',()=>svg.transition().call(z.transform,d3.zoomIdentity));upd()}
function network(r,W,H){const host=d3.select('#viz').html('');const D=r;const P=pool(D,VZ.N);const idx=new Map(P.map((p,i)=>[p[0],i]));
 const E=new Map(),sh=new Map();D.forEach(d=>{const q=d.pe.filter(p=>idx.has(p));for(let i=0;i<q.length;i++)for(let j=i+1;j<q.length;j++){const k=q[i]<q[j]?q[i]+'\u0001'+q[j]:q[j]+'\u0001'+q[i];E.set(k,(E.get(k)||0)+1);(sh.get(k)||sh.set(k,[]).get(k)).push(d)}});
 let links=[...E].filter(e=>e[1]>=VZ.minw).map(e=>{const [a,b]=e[0].split('\u0001');return{source:a,target:b,w:e[1],k:e[0]}});
 const deg=new Map();links.forEach(l=>{deg.set(l.source,(deg.get(l.source)||0)+1);deg.set(l.target,(deg.get(l.target)||0)+1)});
 const ys={};D.forEach(d=>{if(d.y!=null)d.pe.forEach(p=>{(ys[p]=ys[p]||[]).push(d.y)})});
 const nodes=P.filter(p=>deg.has(p[0])||chips.includes(p[0])).map(p=>({id:p[0],c:p[1],r:5+Math.sqrt(p[1])*1.9,side:SIDES[p[0]]||'other',ay:ys[p[0]]?d3.mean(ys[p[0]]):null}));
 if(nodes.length<2){host.html('<p class=m>Too few connections. Lower "min shared stories" or loosen the filters.</p>');return}
 const era=d3.scaleSequential(d3.interpolateTurbo).domain([1712,1815]).clamp(true);
 const col=n=>VZ.color=='side'?(SIDEC[n.side]||SIDEC.other):(n.ay==null?'#888':era(n.ay));
 $('netlg').innerHTML=VZ.color=='side'?Object.entries({sikh:'Sikh',mughal:'Mughal/Muslim',afghan:'Afghan/Persian',hindu:'Hindu/Maratha',british:'British/European',other:'other / unknown'}).map(([k,v])=>`<span><i style="background:${SIDEC[k]}"></i>${v}</span>`).join(''):`<span><i style="background:${era(1712)}"></i>earlier 1710s</span><span><i style="background:${era(1760)}"></i>1760s</span><span><i style="background:${era(1810)}"></i>1810s</span> <span class=m>(average year of the stories each person is in)</span>`;
 const svg=host.append('svg').attr('width',W).attr('height',H).attr('font-size',11).style('color','var(--fg)');const g=svg.append('g');
 const sim=d3.forceSimulation(nodes).force('link',d3.forceLink(links).id(d=>d.id).distance(l=>30+110/Math.sqrt(l.w)).strength(l=>Math.min(.8,.05+l.w/30))).force('charge',d3.forceManyBody().strength(-170)).force('center',d3.forceCenter(W/2,H/2)).force('collide',d3.forceCollide(d=>d.r+7)).force('x',d3.forceX(W/2).strength(.04)).force('y',d3.forceY(H/2).strength(.05)).stop();
 for(let i=0;i<320;i++)sim.tick();
 const le=g.append('g').selectAll('line').data(links).join('line').attr('stroke','var(--m)').attr('stroke-opacity',.28).attr('stroke-width',l=>Math.min(7,.6+l.w*.45));
 const lh=g.append('g').selectAll('line').data(links).join('line').attr('stroke','transparent').attr('stroke-width',10).style('cursor','pointer')
  .on('mouseenter',(ev,l)=>showTip(ev,`<b>${esc(l.source.id)} + ${esc(l.target.id)}</b><br>${l.w} shared stories (click to list them)<br><span class=m>${esc(sh.get(l.k).slice(0,3).map(d=>d.t).join('; '))}</span>`)).on('mouseleave',hideTip).on('click',(ev,l)=>{chips=[l.source.id,l.target.id];lim=100;setView('list')});
 const nd=g.append('g').selectAll('g').data(nodes).join('g').style('cursor','pointer');
 nd.append('circle').attr('r',n=>n.r).attr('fill',col).attr('stroke','var(--bg)').attr('stroke-width',1.5);
 const bigL=new Set([...nodes].sort((a,b)=>b.c-a.c).slice(0,Math.max(8,nodes.length*.22|0)).map(n=>n.id));
 const tx=nd.append('text').attr('text-anchor','middle').attr('dy',n=>-n.r-3).attr('fill','currentColor').attr('paint-order','stroke').attr('stroke','var(--bg)').attr('stroke-width',3).attr('font-size',n=>9+Math.min(5,Math.sqrt(n.c)/2.5)).text(n=>n.id).attr('opacity',n=>bigL.has(n.id)||chips.includes(n.id)?1:0);
 function pos(){le.attr('x1',l=>l.source.x).attr('y1',l=>l.source.y).attr('x2',l=>l.target.x).attr('y2',l=>l.target.y);lh.attr('x1',l=>l.source.x).attr('y1',l=>l.source.y).attr('x2',l=>l.target.x).attr('y2',l=>l.target.y);nd.attr('transform',n=>`translate(${n.x},${n.y})`)}
 pos();const nb=new Map();nodes.forEach(n=>nb.set(n.id,new Set([n.id])));links.forEach(l=>{nb.get(l.source.id).add(l.target.id);nb.get(l.target.id).add(l.source.id)});
 function focus(id){if(!id){nd.attr('opacity',1);le.attr('stroke-opacity',.28);tx.attr('opacity',n=>bigL.has(n.id)||chips.includes(n.id)||n.id==VZ.sel?1:0);return}
  const s=nb.get(id);nd.attr('opacity',n=>s.has(n.id)?1:.12);le.attr('stroke-opacity',l=>l.source.id==id||l.target.id==id?.8:.04);tx.attr('opacity',n=>s.has(n.id)?1:0)}
 nd.on('mouseenter',(ev,n)=>{focus(n.id);showTip(ev,`<b>${esc(n.id)}</b><br>${n.c} stories${n.ay?' · avg year '+Math.round(n.ay):''}`)}).on('mouseleave',()=>{focus(VZ.sel);hideTip()})
  .on('click',(ev,n)=>{VZ.sel=n.id;focus(n.id);sel(n)});
 nd.call(d3.drag().on('start',(ev,n)=>{n.fx=n.x;n.fy=n.y}).on('drag',(ev,n)=>{n.fx=ev.x;n.fy=ev.y;n.x=ev.x;n.y=ev.y;pos()}).on('end',(ev,n)=>{n.fx=null;n.fy=null}));
 const nz=d3.zoom().scaleExtent([.3,8]).on('zoom',ev=>g.attr('transform',ev.transform));svg.call(nz).on('dblclick.zoom',null);
 {const x0=d3.min(nodes,n=>n.x-n.r),x1=d3.max(nodes,n=>n.x+n.r),y0=d3.min(nodes,n=>n.y-n.r-12),y1=d3.max(nodes,n=>n.y+n.r),k=Math.min(2,.94*Math.min(W/(x1-x0),H/(y1-y0)));svg.call(nz.transform,d3.zoomIdentity.translate(W/2-k*(x0+x1)/2,H/2-k*(y0+y1)/2).scale(k))}
 function sel(n){const co=links.filter(l=>l.source.id==n.id||l.target.id==n.id).map(l=>[l.source.id==n.id?l.target.id:l.source.id,l.w]).sort((a,b)=>b[1]-a[1]).slice(0,10);
  const st=D.filter(d=>d.pe.includes(n.id));const ya=st.filter(d=>d.y!=null).map(d=>d.y);
  $('selp').innerHTML=`<div class=selbox><b>${esc(n.id)}</b> · ${n.c} stories${ya.length?` · ${d3.min(ya)}–${d3.max(ya)}`:''}<br><span class=m>Most often with:</span> ${co.map(c=>`<span class=chip data-vp2="${esc(c[0])}">${esc(c[0])} (${c[1]})</span>`).join('')}<br><button data-showp="${esc(n.id)}">List ${esc(n.id)}'s stories</button></div>`}
 if(VZ.sel&&nodes.find(n=>n.id==VZ.sel)){const n=nodes.find(n=>n.id==VZ.sel);focus(n.id);sel(n)}}
document.addEventListener('click',e=>{let t=e.target.closest('[data-showp]');if(t){setP(t.dataset.showp,false);setView('list');return}t=e.target.closest('[data-vp2]');if(t){VZ.sel=t.dataset.vp2;drawViz(filt())}});
function chain(r,W,H){const host=d3.select('#viz').html('');
 let D0=r.filter(d=>d.y!=null&&!VZ.hidK.has(d.k)&&d.c&&(VZ.all||(d.y>=1705&&d.y<=1830)));const total=D0.length;D0=D0.sort((a,b)=>b.tr-a.tr||b.b-a.b||b.p-a.p).slice(0,450);
 const P=pool(D0,VZ.K).sort((a,b)=>b[1]-a[1]);const rank=new Map(P.map((p,i)=>[p[0],i]));
 const D=D0.filter(d=>d.pe.some(p=>rank.has(p)));if(!D.length){host.html('<p class=m>No stories to draw.</p>');return}
 D.forEach(d=>{d.__l=d3.min(d.pe.filter(p=>rank.has(p)),p=>rank.get(p))});
 const inSet=new Set(D.map(d=>d.id));const L=150,T=36,LH=Math.max(22,Math.min(34,(H-70)/P.length));const HH=Math.max(H,T+P.length*LH+20);
 const y0=d3.min(D,d=>d.y)-1,y1=d3.max(D,d=>d.y)+1,x0=d3.scaleLinear([y0,y1],[L,W-12]);let x=x0;
 const wrap=host.append('div').style('height',H+'px').style('overflow-y','auto');const svg=wrap.append('svg').attr('width',W).attr('height',HH).attr('font-size',11).style('color','var(--fg)');
 svg.append('clipPath').attr('id','clc').append('rect').attr('x',L).attr('width',W-L).attr('height',HH);
 svg.append('defs').append('marker').attr('id','ar').attr('viewBox','0 0 10 10').attr('refX',9).attr('refY',5).attr('markerWidth',6).attr('markerHeight',6).attr('orient','auto').append('path').attr('d','M0,0L10,5L0,10z').attr('fill','var(--m)');
 const plot=svg.append('g').attr('clip-path','url(#clc)');const upB=bands(plot,x,L,0,HH,W);const axis=plot.append('g');
 P.forEach((p,i)=>{plot.append('line').attr('x1',L).attr('x2',W).attr('y1',T+i*LH).attr('y2',T+i*LH).attr('stroke','var(--l)').attr('stroke-dasharray','2 4');svg.append('text').attr('x',L-8).attr('y',T+i*LH+4).attr('text-anchor','end').attr('fill','currentColor').text(p[0].slice(0,22))});
 const pos=d=>({y:T+d.__l*LH+(((+d.id.slice(2)*5)%7)-3)*1.4});D.forEach(d=>d.__y=pos(d).y);
 const ed=D.filter(d=>d.nx&&inSet.has(d.nx)).map(d=>({a:d,b:BYID[d.nx]}));
 const ep=plot.append('g').selectAll('path').data(ed).join('path').attr('fill','none').attr('stroke','var(--m)').attr('stroke-width',1.1).attr('opacity',.45).attr('marker-end','url(#ar)');
 const dots=plot.append('g').selectAll('circle').data(D).join('circle').attr('r',d=>3.5+Math.min(d.tr,8)*.5).attr('cy',d=>d.__y).attr('fill',d=>kcol(d.k)).attr('stroke','var(--bg)').attr('stroke-width',.8).style('cursor','pointer');
 function chainOf(id){const s=new Set([id]);let a=id;while(BYID[a]&&BYID[a].pv&&inSet.has(BYID[a].pv)&&!s.has(BYID[a].pv)){a=BYID[a].pv;s.add(a)}a=id;while(BYID[a]&&BYID[a].nx&&inSet.has(BYID[a].nx)&&!s.has(BYID[a].nx)){a=BYID[a].nx;s.add(a)}return s}
 function lite(id){if(!id){dots.attr('opacity',1);ep.attr('opacity',.45).attr('stroke','var(--m)');return}const s=chainOf(id);dots.attr('opacity',d=>s.has(d.id)?1:.12);ep.attr('opacity',e=>s.has(e.a.id)&&s.has(e.b.id)?1:.05).attr('stroke',e=>s.has(e.a.id)&&s.has(e.b.id)?'var(--a)':'var(--m)')}
 dots.on('mouseenter',(ev,d)=>showTip(ev,`<b>${esc(d.t)}</b><br>${yr(d)} · ${d.k} · ${d.tr} traditions<br>${d.pv?'Before: '+esc(BYID[d.pv].t)+'<br>':''}${d.nx?'Next: '+esc(BYID[d.nx].t):'<span class=m>no suggested next story</span>'}`)).on('mouseleave',hideTip).on('click',(ev,d)=>{lite(d.id);openS(d.id)});
 function upd(){axis.selectAll('*').remove();const span=x.domain()[1]-x.domain()[0],st=span>60?10:span>25?5:1;for(let y=Math.ceil(x.domain()[0]/st)*st;y<=x.domain()[1];y+=st){axis.append('line').attr('x1',x(y)).attr('x2',x(y)).attr('y1',T-10).attr('y2',HH).attr('stroke','var(--l)');axis.append('text').attr('x',x(y)).attr('y',T-14).attr('text-anchor','middle').attr('fill','var(--m)').text(y)}
  dots.attr('cx',d=>x(d.y));ep.attr('d',e=>{const x1=x(e.a.y),x2=x(e.b.y),y1=e.a.__y,y2=e.b.__y,dx=Math.max(4,x2-x1);return `M${x1+4},${y1}C${x1+dx/2},${y1} ${x2-dx/2},${y2} ${x2-4},${y2}`});upB()}
 svg.append('text').attr('x',L-8).attr('y',16).attr('text-anchor','end').attr('fill','var(--m)').text(total>450?`top 450 of ${total}`:`${total} stories`);
 const z=d3.zoom().scaleExtent([1,40]).translateExtent([[L,0],[W,HH]]).extent([[L,0],[W,HH]]).on('zoom',ev=>{x=ev.transform.rescaleX(x0);upd()});svg.call(z).on('dblclick.zoom',null).on('dblclick',()=>svg.transition().call(z.transform,d3.zoomIdentity));upd();if(cur)lite(cur)}
