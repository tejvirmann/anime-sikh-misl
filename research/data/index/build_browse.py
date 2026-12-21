#!/usr/bin/env python3
"""Build findings/explore.html: one self-contained page to filter all stories. Run again after new cards/years."""
import os,re,json,csv,glob,gzip,base64,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import cardfmt
D=os.path.dirname(os.path.abspath(__file__)); X=D+'/../extract'; R=os.path.abspath(D+'/../..')
rows=list(csv.DictReader(open(R+'/findings/ALL-STORIES.csv')))
nm=json.load(open(X+'/name_map.json')) if os.path.exists(X+'/name_map.json') else {}
ye=json.load(open(X+'/year_est.json')) if os.path.exists(X+'/year_est.json') else {}
cards={};CH={}
for f in glob.glob(R+'/findings/cards/S-*.md'):
    t=open(f).read(); i=os.path.basename(f)[:-3]; CH[i]=cardfmt.render(t)[1]
    tl=re.search(r'\*\*TL;DR:\*\* (.+)',t); par=re.search(r'\*\*Context:\*\*.*?\n\n(.+?)\n\n\*\*How it is told',t,re.S)
    cards[i]=[tl.group(1) if tl else '', par.group(1).strip() if par else '']
LK=json.load(open(X+'/links.json'))
out=[]
for r in rows:
    ppl=[]; 
    for p in r['people'].split(', '):
        p=nm.get(p.strip(),p.strip())
        if p and p not in ppl: ppl.append(p)
    y=int(r['year']) if r['year'] else None; est=False
    if y is None and isinstance(ye.get(r['id']),dict) and ye[r['id']].get('y'): y=int(ye[r['id']]['y']); est=True
    out.append(dict(id=r['id'],t=r['title'],y=y,e=est,k=r['kind'],p=int(r['pages']),b=int(r['books']),tr=int(r['traditions']),v=int(r['violence_max'] or 0),
      th=[x for x in r['themes'].split(',') if x],vo=r['voice'],s=r['summary'],pe=ppl,w=r['where (book pages)'],c=r['id'] in cards,cd=cards.get(r['id'],[''])[:1],nx=LK['nx'].get(r['id']),pv=LK['pv'].get(r['id']),rl=LK['rl'].get(r['id'],[])))
SIDES={}
import collections as _c
_v=_c.defaultdict(_c.Counter)
for _f in glob.glob(R+'/findings/cards/S-*.md'):
    for _m in re.finditer(r'^- (.+?): .*?\(([a-z]+)\)\s*$',open(_f).read(),re.M):
        _v[nm.get(_m.group(1).strip(),_m.group(1).strip())][_m.group(2)]+=1
SIDES={k:c.most_common(1)[0][0] for k,c in _v.items()}
blob=base64.b64encode(gzip.compress(json.dumps(CH,ensure_ascii=False).encode(),9)).decode()
HTML=open(D+'/explore_template.html').read().replace('/*DATA*/[]',json.dumps(out,ensure_ascii=False)).replace('/*CARDCSS*/',cardfmt.CSS).replace('/*SIDES*/{}',json.dumps(SIDES)).replace('/*D3*/',open(D+'/d3.min.js').read()).replace('/*VIZ*/',open(D+'/viz.js').read()).replace('/*CARDS*/""','"'+blob+'"')
open(R+'/findings/explore.html','w').write(HTML); print('stories',len(out),'with cards',len(cards),'dated',sum(o['y'] is not None for o in out),'(estimated',sum(o['e'] for o in out),')')
