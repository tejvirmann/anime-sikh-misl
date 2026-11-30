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
*{box-sizing:border-box}body{margin:0;font:14px/1.4 system-ui;background:var(--bg);color:var(--fg);display:grid;grid-template-columns:230px 360px 1fr;height:100vh}
.col{overflow:auto;border-right:1px solid var(--l);padding:10px}input,select{width:100%;padding:6px;border:1px solid var(--l);border-radius:6px;background:var(--c);color:var(--fg);margin-bottom:6px;font:inherit}
.p{padding:5px 8px;border-radius:6px;cursor:pointer;display:flex;justify-content:space-between}.p:hover,.p.on{background:var(--c);outline:1px solid var(--l)}.p.on{outline-color:var(--a)}small,.m{color:var(--m)}
.s{background:var(--c);border:1px solid var(--l);border-radius:8px;padding:8px 10px;margin:6px 0;cursor:pointer}.s.on{outline:2px solid var(--a)}.s:hover{border-color:var(--a)}a{color:var(--a)}.chip{display:inline-block;border:1px solid var(--l);border-radius:12px;padding:1px 8px;margin:2px;cursor:pointer;background:var(--c);font-size:12px}
iframe{border:0;width:100%;height:100%;background:var(--bg)}#rd{padding:0;overflow:hidden}h2{margin:.1em 0}.bar{position:sticky;top:0;background:var(--bg);padding-bottom:6px}
@media(max-width:900px){body{display:block;height:auto}.col{height:45vh;border-right:0}#rd{height:90vh}}</style>
<div class=col><input id=q placeholder="Search characters"><select id=srt><option value=c>Most stories</option><option value=n>A to Z</option><option value=y>By first year</option></select><div id=list></div></div>
<div class=col id=mid><h2>Characters</h2><p class=m>Pick a person on the left. Their stories appear here in time order. Click a story to read its full card on the right. <a href="browse.html">Filter all stories</a></p></div>
<div class=col id=rd><iframe id=fr name=fr></iframe></div>
<script>const D=__DATA__;const $=i=>document.getElementById(i);let cur=null;
function esc(s){return s.replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]))}
function list(){const q=$('q').value.toLowerCase(),o=$('srt').value;let L=D.filter(d=>d.n.toLowerCase().includes(q));if(o=='n')L.sort((a,b)=>a.n.localeCompare(b.n));if(o=='y')L.sort((a,b)=>(a.y0||9999)-(b.y0||9999));if(o=='c')L.sort((a,b)=>b.c-a.c);
$('list').innerHTML=L.map(d=>`<div class="p${cur==d.n?' on':''}" data-n="${esc(d.n)}"><span>${esc(d.n)}</span><small>${d.c}</small></div>`).join('')}
function show(n,sid){const d=D.find(x=>x.n==n);if(!d)return;cur=n;history.replaceState(null,'','#'+encodeURIComponent(n));
$('mid').innerHTML=`<div class=bar><h2>${esc(d.n)}</h2><span class=m>${d.c} stories${d.y0?`, ${d.y0}–${d.y1}`:''}. Often with:</span><br>${d.w.map(w=>`<span class=chip data-n="${esc(w[0])}">${esc(w[0])} (${w[1]})</span>`).join('')}</div>`+d.L.map(s=>`<div class="s" data-s="${s.id}" data-c="${s.c?1:0}"><b>${s.y?(s.e?'~':'')+s.y:'undated'}</b> ${esc(s.t)}<br><small>${s.k} · ${s.pg} pages · ${s.tr} traditions${s.c?'':' · no card'}</small><div class=m>${esc(s.s)}</div></div>`).join('');
list();if(sid)open_(sid)}
function open_(id){document.querySelectorAll('.s').forEach(e=>e.classList.toggle('on',e.dataset.s==id));$('fr').src='cards/'+id+'.html'}
document.addEventListener('click',e=>{const s=e.target.closest('[data-s]');if(s&&s.dataset.c=='1'){open_(s.dataset.s);return}const t=e.target.closest('[data-n]');if(t)show(t.dataset.n)});$('q').oninput=list;$('srt').onchange=list;list();if(location.hash)show(decodeURIComponent(location.hash.slice(1)));</script>'''
open(R+'characters.html','w').write(H.replace('__DATA__',json.dumps(out,ensure_ascii=False,separators=(',',':'))))
print(len(out),os.path.getsize(R+'characters.html')//1024,'KB')
