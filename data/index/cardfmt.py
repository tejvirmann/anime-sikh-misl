"""Format a story card (markdown) as compact, fast-to-read HTML. Used by the explorer (embedded) and the standalone card pages."""
import re,html
from urllib.parse import quote
e=html.escape
SIDE={'sikh':'#2a7','mughal':'#c52','afghan':'#a63','hindu':'#d90','british':'#58c','other':'#888','persian':'#a63','maratha':'#d90','muslim':'#c52'}
def inl(s):
    s=e(s)
    s=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',s)
    s=re.sub(r'\[(.+?)\]\((S-\d+)\.md\)',r'<a href="#" data-go="\2">\1</a>',s)
    s=re.sub(r'(?<![\w])_(.+?)_(?![\w])',r'<i>\1</i>',s)
    return s
def render(md):
    L=md.split('\n');F={};chars=[];src=[];path=[];body=[];title=''
    sec='';i=0
    while i<len(L):
        l=L[i]
        if l.startswith('# '):title=l[2:]
        elif l.startswith('## '):sec=l[3:]
        elif sec.startswith('Where to read') and l.startswith('- '):src.append(l[2:])
        elif sec.startswith('Reading path') and l.startswith('- '):path.append(l[2:])
        elif l=='**Characters**':
            i+=1
            while i<len(L) and L[i].startswith('- '):chars.append(L[i][2:]);i+=1
            continue
        elif re.match(r'\*\*[^*]+:\*\*',l):
            k,v=re.match(r'\*\*([^*]+):\*\*\s*(.*)',l).groups();F[k]=v
        elif l.strip() and not sec and not l.startswith('_Status') and not l.startswith('  open'):
            body.append(l)
        i+=1
    o=[]
    glance=[]
    for k in ('Time','Place'):
        if k in F:glance.append(f'<div><span class=k>{k}</span> {inl(F[k])}</div>')
    if 'Counts (by code)' in F:glance.append(f'<div><span class=k>Told by</span> {inl(F["Counts (by code)"])}</div>')
    kn=F.get('Kid notes','')
    kv=re.match(r'violence (\d)/3',kn)
    if kv:glance.append(f'<div><span class=k>Intensity guide (rough)</span> {kv.group(1)} of 3</div>')
    o.append(f'<div class=tl>{inl(F.get("TL;DR",""))}</div>')
    o.append('<div class=glance>'+''.join(glance)+'</div>')
    # story text: body paragraphs; context first as short
    if 'Context' in F:o.append(f'<h3>Context</h3><p>{inl(F["Context"])}</p>')
    if body:o.append('<h3>The story</h3>'+''.join(f'<p>{inl(b)}</p>' for b in body))
    if chars:
        o.append('<h3>Characters</h3><div class=chars>')
        for c in chars:
            m=re.match(r'(.+?):\s*(.*?)(?:\s*\(([a-z]+)\))?$',c)
            n,d,s=(m.groups() if m else (c,'',None))
            col=SIDE.get((s or '').lower(),'#888')
            o.append(f'<div class=ch><a href="#" data-vp="{e(n.strip(),quote=True)}"><b>{e(n)}</b></a> <span class=side style="background:{col}">{e(s or "")}</span><div class=d>{inl(d)}</div></div>')
        o.append('</div>')
    if src:
        o.append('<h3>Where to read it</h3><ul class=src>')
        for s in src:
            s=re.sub(r'\s+open:.*$','',s)
            o.append(f'<li>{inl(s)}</li>')
        o.append('</ul>')
    if 'Quote' in F:o.append(f'<div class=q>{inl(F["Quote"])}</div>')
    for k in ('How it is told','Agreement','Doubts'):
        if k in F:o.append(f'<details><summary>{k}</summary><p>{inl(F[k])}</p></details>')
    if kn:o.append(f'<details><summary>Notes for adapting to kids</summary><p>{inl(re.sub(r"^violence \\d/3 · ","",kn))}</p></details>')
    for k in ('Tags','Visual hooks'):
        if k in F:o.append(f'<details><summary>{k}</summary><p>{inl(F[k])}</p></details>')
    if path:o.append('<h3>Reading path</h3><ul>'+''.join(f'<li>{inl(p)}</li>' for p in path)+'</ul>')
    return title,'\n'.join(o)
CSS='''.tl{font-size:1.15em;line-height:1.45;font-weight:600;background:var(--c);border-left:5px solid var(--a);padding:12px 14px;border-radius:6px;margin:10px 0}
.glance{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:8px 16px;margin:12px 0;font-size:.92em}.glance>div{background:var(--c);border:1px solid var(--l);border-radius:6px;padding:7px 10px}.k{display:block;font-size:.72em;text-transform:uppercase;letter-spacing:.05em;color:var(--m)}
.cardbody h3{font-size:.8em;text-transform:uppercase;letter-spacing:.06em;color:var(--m);margin:22px 0 6px;border-bottom:1px solid var(--l);padding-bottom:3px}.cardbody p{margin:8px 0;max-width:68ch}
.chars{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:8px}.ch{background:var(--c);border:1px solid var(--l);border-radius:6px;padding:7px 10px;font-size:.9em}.ch .d{color:var(--m);font-size:.9em;margin-top:2px}.side{color:#fff;font-size:.7em;border-radius:9px;padding:0 7px;margin-left:4px}
.src{padding-left:18px;font-size:.92em}.q{border-left:3px solid var(--a);padding:6px 12px;margin:16px 0;color:var(--m);font-style:italic}.cardbody details{margin:4px 0}.cardbody summary{cursor:pointer;color:var(--m)}'''
