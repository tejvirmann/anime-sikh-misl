from urllib.parse import quote
import re,glob,json,os,html
E_=html.escape
D=json.load(open('/dev/stdin')) if False else None
import re as _r
import csv,collections
nm=json.load(open('data/extract/name_map.json'));_c=collections.Counter()
for r in csv.DictReader(open('story/ALL-STORIES.csv')):
    for n in set(nm.get(x.strip(),x.strip()) for x in r['people'].split(',')):_c[n]+=1
names={n for n,c in _c.items() if c>=3}
CSS='''<base target=_top><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><style>:root{--bg:#fafaf7;--fg:#1d1d1b;--m:#6b6b66;--c:#fff;--l:#dedcd3;--a:#a8501c}@media(prefers-color-scheme:dark){:root{--bg:#161614;--fg:#ecebe5;--m:#9a998f;--c:#1f1f1c;--l:#34332e;--a:#e08a52}}
body{margin:0;background:var(--bg);color:var(--fg);font:16px/1.55 system-ui}main{max-width:760px;margin:0 auto;padding:18px 20px 60px}h1{font-size:1.4em;line-height:1.25}h2{font-size:1.1em;margin-top:1.6em;border-bottom:1px solid var(--l)}a{color:var(--a)}
.tl{background:var(--c);border-left:4px solid var(--a);padding:10px 14px;border-radius:6px;margin:12px 0}.m,small{color:var(--m)}li{margin:3px 0}code{font-size:.8em;word-break:break-all}details{margin:2px 0 8px}
.bar{font-size:.9em;margin-bottom:6px}.q{border-left:3px solid var(--l);padding-left:12px;color:var(--m)}</style>'''
def inl(s):
    s=E_(s)
    s=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',s)
    s=re.sub(r'\[(.+?)\]\((S-\d+)\.md\)',r'<a href="\2.html" target=_self>\1</a>',s)
    s=re.sub(r'`(.+?)`',r'<code>\1</code>',s)
    s=re.sub(r'(?<![\w])_(.+?)_(?![\w])',r'<i>\1</i>',s)
    return s
def link_names(s):
    return re.sub(r'^(- )(.+?)(:)',lambda m:m.group(1)+(f'<a href="../explore.html#who={quote(m.group(2).strip())}">{m.group(2)}</a>' if m.group(2).strip() in names else m.group(2))+m.group(3),s,count=1)
n=0
for p in sorted(glob.glob('story/cards/S-*.md')):
    L=open(p).read().split('\n');o=[];ul=False;i=0;sec=''
    while i<len(L):
        l=L[i]
        if l.startswith('# '): o.append(f'<h1>{inl(l[2:])}</h1>')
        elif l.startswith('## '): sec=l[3:];o.append(f'<h2>{inl(sec)}</h2>')
        elif l.startswith('- '):
            if not ul:o.append('<ul>');ul=True
            t=inl(l[2:])
            nm=l[2:].split(':')[0].strip()
            if nm in names and sec=='' : t=f'<a href="../explore.html#who={quote(nm)}">{E_(nm)}</a>'+t[len(E_(nm)):]
            if i+1<len(L) and L[i+1].strip().startswith('open:'):
                op=inl(L[i+1].strip()[5:].strip());i+=1
                t+=f'<details><summary class=m>how to open this page</summary>{op}</details>'
            o.append(f'<li>{t}</li>')
        else:
            if ul:o.append('</ul>');ul=False
            if l.strip():
                c=''
                if l.startswith('**TL;DR'):c=' class=tl'
                elif l.startswith('**Quote'):c=' class=q'
                o.append(f'<p{c}>{inl(l)}</p>')
        i+=1
    if ul:o.append('</ul>')
    id_=os.path.basename(p)[:-3]
    open(p[:-3]+'.html','w').write(f'<!doctype html><title>{id_}</title>{CSS}<main><div class=bar><a href="../explore.html">Back to the explorer</a></div>'+'\n'.join(o)+'</main><script>if(parent!==window)document.querySelector(".bar").style.display="none"</script>')
    n+=1
print(n)
