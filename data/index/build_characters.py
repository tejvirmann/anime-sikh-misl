import csv,json,collections,os
R='story/';X='data/extract/'
nm=json.load(open(X+'name_map.json'));ye=json.load(open(X+'year_est.json'))
rows=list(csv.DictReader(open(R+'ALL-STORIES.csv')))
P=collections.defaultdict(list);co=collections.defaultdict(collections.Counter)
for r in rows:
    y=r['year'] or (str((ye.get(r['id']) or {}).get('y') or ''))
    est=not r['year'] and bool(y)
    ppl=[]
    for n in r['people'].split(','):
        n=nm.get(n.strip(),n.strip())
        if n and n not in ppl: ppl.append(n)
    s=dict(id=r['id'],t=r['title'],y=int(y) if y.isdigit() else 0,e=est,tr=int(r['traditions'] or 0),pg=int(r['pages'] or 0),k=r['kind'],c=r['card']=='yes',s=r['summary'][:260])
    for n in ppl:
        P[n].append(s)
        for m in ppl:
            if m!=n: co[n][m]+=1
out=[]
for n,L in P.items():
    if len(L)<3: continue
    L.sort(key=lambda s:(s['y'] or 9999,s['id']))
    ys=[s['y'] for s in L if s['y']]
    top=sorted(L,key=lambda s:(-s['tr'],-s['pg']))[:1][0]
    out.append(dict(n=n,c=len(L),y0=min(ys) if ys else 0,y1=max(ys) if ys else 0,w=[[m,k] for m,k in co[n].most_common(8)],L=L))
out.sort(key=lambda o:-o['c'])
H='''<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>Misl Characters</title>
<style>:root{--bg:#fafaf7;--fg:#1d1d1b;--m:#6b6b66;--c:#fff;--l:#dedcd3;--a:#a8501c}@media(prefers-color-scheme:dark){:root{--bg:#161614;--fg:#ecebe5;--m:#9a998f;--c:#1f1f1c;--l:#34332e;--a:#e08a52}}
*{box-sizing:border-box}body{margin:0;font:15px/1.45 system-ui;background:var(--bg);color:var(--fg);display:grid;grid-template-columns:300px 1fr;height:100vh}
#side{border-right:1px solid var(--l);overflow:auto;padding:10px}#main{overflow:auto;padding:16px 22px}input{width:100%;padding:7px;border:1px solid var(--l);border-radius:6px;background:var(--c);color:var(--fg);margin-bottom:8px}
.p{padding:6px 8px;border-radius:6px;cursor:pointer;display:flex;justify-content:space-between}.p:hover,.p.on{background:var(--c);outline:1px solid var(--l)}small,.m{color:var(--m)}
.s{background:var(--c);border:1px solid var(--l);border-radius:8px;padding:9px 12px;margin:8px 0}a{color:var(--a)}.chip{display:inline-block;border:1px solid var(--l);border-radius:12px;padding:1px 9px;margin:2px;cursor:pointer;background:var(--c)}
h1{margin:.2em 0}@media(max-width:700px){body{display:block;height:auto}#side{height:40vh}}</style>
<div id=side><input id=q placeholder="Search characters"><div id=list></div></div><div id=main><h1>Characters</h1><p class=m>Pick someone to see every story they appear in, in time order, and who they meet most. Years marked ~ are estimates. Cards are machine-written and unchecked. <a href="browse.html">Story filters</a></p></div>
<script>const D=__DATA__;const $=i=>document.getElementById(i);
function esc(s){return s.replace(/[&<>]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;'}[c]))}
function list(){const q=$('q').value.toLowerCase();$('list').innerHTML=D.filter(d=>d.n.toLowerCase().includes(q)).map(d=>`<div class=p data-n="${esc(d.n)}"><span>${esc(d.n)}</span><small>${d.c}</small></div>`).join('')}
function show(n){const d=D.find(x=>x.n==n);if(!d)return;location.hash=encodeURIComponent(n);
$('main').innerHTML=`<h1>${esc(d.n)}</h1><p class=m>${d.c} stories${d.y0?`, ${d.y0}–${d.y1}`:''}</p><p><b>Crosses paths with:</b> ${d.w.map(w=>`<span class=chip data-n="${esc(w[0])}">${esc(w[0])} (${w[1]})</span>`).join('')}</p>`+d.L.map(s=>`<div class=s><b>${s.y?(s.e?'~':'')+s.y:'undated'}</b> · ${s.c?`<a href="cards/${s.id}.md">${esc(s.t)}</a>`:esc(s.t)} <small>${s.id} · ${s.k} · ${s.pg} pages · ${s.tr} traditions</small><div class=m>${esc(s.s)}</div></div>`).join('')}
document.addEventListener('click',e=>{const t=e.target.closest('[data-n]');if(t)show(t.dataset.n)});$('q').oninput=list;list();if(location.hash)show(decodeURIComponent(location.hash.slice(1)));</script>'''
open(R+'characters.html','w').write(H.replace('__DATA__',json.dumps(out,ensure_ascii=False,separators=(',',':'))))
print(len(out),os.path.getsize(R+'characters.html')//1024,'KB')
