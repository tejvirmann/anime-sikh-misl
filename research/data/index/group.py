#!/usr/bin/env python3
"""Stage 2 (code part): group page-level story mentions into stories and count them.
Reads extract/pages/*.json; writes extract/stories.csv and extract/clusters.jsonl"""
import os,re,json,glob,csv,collections,statistics
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.neighbors import NearestNeighbors
D=os.path.dirname(os.path.abspath(__file__)); X=D+'/../extract'
# glossary: canonical person names
G=[]
for l in open(D+'/../glossary/entities.tsv'):
    if l.startswith('#') or not l.strip(): continue
    n,rx,t=(l.rstrip('\n').split('\t')+['',''])[:3]
    try: G.append((n,re.compile(rx,re.I),t))
    except: pass
def canon(s): return {n for n,rx,t in G if rx.search(s)}
TRAD=[('shamsher','Gian Singh / Bhangu'),('raj-khalsa','Gian Singh / Bhangu'),('sri-gur-panth','Gian Singh / Bhangu'),
 ('history-of-the-sikhs-','Gupta'),('life-of-banda','Ganda Singh'),('sardar-jassa','Ganda Singh'),('a-short-history','Ganda Singh'),
 ('the-sikhs-of','Grewal'),('sikh-history-from-persian','Persian chronicles'),('cunning','Cunningham'),('origin-of','Prinsep'),
 ('a-history-of-the-sikhs','Khushwant Singh'),('history-of-punjab','Narang'),('general-hari','Sandhu'),('life-and-acc','Nayyar'),
 ('the-sikh-empire','Seetal'),('the-sikh-martyrs','Sawan Singh'),('the-khalsa-gen','Gurbaksh Singh'),('brief-history','Missionary College'),
 ('part','Video lectures'),('missionsikhism','Web')]
def trad(src):
    for k,v in TRAD:
        if src.startswith(k): return v
    return src[:20]
U=[]
for f in sorted(glob.glob(X+'/pages/*.json')):
    j=json.load(open(f))
    if 'units' not in j: continue
    for i,u in enumerate(j['units']):
        u['_src']=j['src']; u['_loc']=j['loc']; u['_ptype']=j.get('page_type'); u['_f']=os.path.basename(f)[:-5]+f'.{i}'; U.append(u)
print('mentions',len(U))
core=[u for u in U if u.get('voice')!='commentary' and u['_ptype'] not in ('index','front_matter','list','genealogy') and u.get('summary')]
print('story-like mentions',len(core))
for u in core:
    ppl=' '.join(p.get('n','') for p in u.get('people',[]) if isinstance(p,dict))
    u['_people']=sorted(canon(ppl+' '+u.get('title','')+' '+u.get('summary','')))
txt=[f"{u.get('title','')} . {u.get('title','')} . {u.get('summary','')} . {' '.join(u['_people'])*2} {u.get('place','')}" for u in core]
V=TfidfVectorizer(stop_words='english',sublinear_tf=True,ngram_range=(1,2),min_df=2,max_df=0.3).fit_transform(txt)
nn=NearestNeighbors(n_neighbors=16,metric='cosine',algorithm='brute').fit(V); dist,idx=nn.kneighbors(V)
par=list(range(len(core)))
def find(a):
    while par[a]!=a: par[a]=par[par[a]]; a=par[a]
    return a
def ok(a,b,sim):
    ya,yb=core[a].get('year'),core[b].get('year')
    if isinstance(ya,int) and isinstance(yb,int) and abs(ya-yb)>3: return False
    shared=set(core[a]['_people'])&set(core[b]['_people'])
    return (sim>=0.30 and shared) or sim>=0.55
def link(T,members=None):
    for a in (members if members is not None else range(len(core))):
        for d,b in zip(dist[a][1:],idx[a][1:]):
            sim=1-d
            if sim>=T and ok(a,b,sim) and (members is None or b in mset): par[find(a)]=find(b)
link(0.0)
def comps():
    c=collections.defaultdict(list)
    for i in range(len(core)): c[find(i)].append(i)
    return c
for rnd in range(3):   # split giant clusters by raising the bar
    big=[m for m in comps().values() if len(m)>60]
    if not big: break
    for m in big:
        for i in m: par[i]=i
        mset=set(m)
        for T in (0.35+0.1*rnd,): 
            for a in m:
                for d,b in zip(dist[a][1:],idx[a][1:]):
                    sim=1-d
                    if b in mset and sim>=T+0.15 and ok(a,b,sim): par[find(a)]=find(b)
C=sorted(comps().values(),key=len,reverse=True)
print('clusters',len(C),'singletons',sum(len(m)==1 for m in C),'max size',len(C[0]))
rows=[];out=open(X+'/clusters.jsonl','w')
for n,m in enumerate(C,1):
    us=[core[i] for i in m]; pages={(u['_src'],u['_loc']) for u in us}; books={u['_src'] for u in us if not u['_src'].startswith(('part','missionsikhism'))}
    tr={trad(u['_src']) for u in us if not u['_src'].startswith(('part','missionsikhism'))}
    yrs=[u['year'] for u in us if isinstance(u.get('year'),int)]
    ttl=collections.Counter(u.get('title','') for u in us).most_common(1)[0][0]
    ppl=collections.Counter(p for u in us for p in u['_people']).most_common(6)
    voices=collections.Counter(u.get('voice') for u in us)
    kinds=collections.Counter(u.get('kind') for u in us).most_common(1)[0][0]
    themes=collections.Counter(t for u in us for t in u.get('themes',[])).most_common(3)
    per=collections.defaultdict(list)
    for u in us: per[u['_src']].append(int(re.sub(r'\D','',u['_loc']) or 0) if u['_loc'].startswith('pdf') else u['_loc'])
    locs='; '.join(f"{trad(s)[:12]}|{s[:22]} p.{','.join(map(str,sorted(set(v))[:6]))}" for s,v in sorted(per.items(),key=lambda x:-len(x[1])))
    sid=f"S-{n:04d}"
    rows.append([sid,ttl,int(statistics.median(yrs)) if yrs else '',kinds,len(us),len(pages),len(books),len(tr),dict(voices).__repr__(),','.join(t for t,_ in themes),max((u.get('violence') or 0) for u in us),','.join(p for p,_ in ppl),locs])
    out.write(json.dumps({'id':sid,'title':ttl,'members':[u['_f'] for u in us]})+'\n')
w=csv.writer(open(X+'/stories.csv','w',newline='')); w.writerow(['id','title','year','kind','mentions','pages','books','traditions','voices','themes','violence_max','people','locations']); w.writerows(rows)
cnt=collections.Counter(min(r[7],8) for r in rows); print('clusters by number of independent traditions:',sorted(cnt.items()))
