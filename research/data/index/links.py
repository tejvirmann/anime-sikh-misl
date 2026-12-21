#!/usr/bin/env python3
"""Compute reading-path links between stories (free, no API): previous, next, related.
Based on shared characters (rarer people count more), shared title words and dates. These are SUGGESTIONS, not verified continuations."""
import csv,json,math,re,collections,glob,os
R=os.path.abspath(os.path.dirname(__file__)+'/../..');X=R+'/data/extract/'
nm=json.load(open(X+'name_map.json'));ye=json.load(open(X+'year_est.json'))
rows=list(csv.DictReader(open(R+'/findings/ALL-STORIES.csv')))
STOP=set('the and of in to for on at by with from after before battle siege first second his her their against into over under that this near death campaign'.split())
S={}
for r in rows:
    y=int(r['year']) if r['year'] else ((ye.get(r['id']) or {}).get('y'))
    ppl={nm.get(p.strip(),p.strip()) for p in r['people'].split(',') if p.strip()}
    S[r['id']]=dict(t=r['title'],y=int(y) if y else None,p=ppl,w={w for w in re.findall(r'[a-z]{4,}',r['title'].lower()) if w not in STOP},tr=int(r['traditions'] or 0),pg=int(r['pages'] or 0))
cnt=collections.Counter(p for s in S.values() for p in s['p']);N=len(S)
W={p:math.log(N/c) for p,c in cnt.items() if c<=350}
by=collections.defaultdict(list)
for i,s in S.items():
    for p in s['p']:
        if p in W:by[p].append(i)
def key(i):return (S[i]['y'] if S[i]['y'] is not None else 9999,i)
nxt={};prv={};rel={}
for a,A in S.items():
    cand=collections.defaultdict(float)
    sh=collections.Counter()
    for p in A['p']:
        if p in W:
            for b in by[p]:
                if b!=a:cand[b]+=W[p];sh[b]+=1
    sc={}
    for b,v in cand.items():
        B=S[b];tw=len(A['w']&B['w'])
        if sh[b]<2 and tw<1:continue
        v+=min(tw,3)*1.5
        if A['y'] is not None and B['y'] is not None:v-=0.25*abs(A['y']-B['y'])
        v+=0.15*min(B['tr'],6)
        sc[b]=v
    top=sorted(sc,key=lambda b:-sc[b])
    rel[a]=top[:6]
    if A['y'] is None:continue
    later=[b for b in top if S[b]['y'] is not None and key(b)>key(a) and S[b]['y']-A['y']<=8]
    earlier=[b for b in top if S[b]['y'] is not None and key(b)<key(a) and A['y']-S[b]['y']<=8]
    if later:nxt[a]=later[0]
    if earlier:prv[a]=earlier[0]
json.dump(dict(nx=nxt,pv=prv,rl=rel),open(X+'links.json','w'))
M='\n\n## Reading path\n'
n=0
for f in glob.glob(R+'/findings/cards/S-*.md'):
    i=os.path.basename(f)[:-3];t=open(f).read().split(M)[0].rstrip('\n')
    def ln(j):return f"[{j} · {S[j]['t']}{' ('+str(S[j]['y'])+')' if S[j]['y'] else ''}]({j}.md)"
    L=[]
    if i in prv:L.append(f"- **Read before:** {ln(prv[i])}")
    if i in nxt:L.append(f"- **Read next:** {ln(nxt[i])}")
    r=[j for j in rel.get(i,[]) if j not in (prv.get(i),nxt.get(i))][:4]
    if r:L.append("- **Related:** "+'; '.join(ln(j) for j in r))
    L.append("- _Suggested from shared characters, title words and dates. Not a verified continuation._")
    open(f,'w').write(t+M+'\n'.join(L)+'\n');n+=1
print(n,'cards updated;',len(nxt),'with next',len(prv),'with previous')
