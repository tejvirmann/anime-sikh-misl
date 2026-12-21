#!/usr/bin/env python3
"""Write cards for all stories without one, via the Batch API.
usage: card_batch.py pilot | submit main|late | status main|late | collect main|late | reindex"""
import sys,os,re,json,csv,glob,random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); A=sys.argv[:]; sys.argv=['x','x']
import build_cards as B; E=B.E; X=B.X; R=B.R
def have(): return {os.path.basename(f)[:-3] for f in glob.glob(R+'/findings/cards/S-*.md')}
def groups():
    rest=[s for s in B.S if s['id'] not in have()]
    late=[s for s in rest if s['year'] and s['year']>1830]; lid={s['id'] for s in late}
    return {'main':[s for s in rest if s['id'] not in lid],'late':late}
def reindex():
    sm={s['id']:{'year':s['year'] or '','kind':s['kind'],'pages':len(s['pages']),'books':len(s['books']),'traditions':len(s['tr'])} for s in B.S}; rows=[]
    for f in sorted(glob.glob(R+'/findings/cards/S-*.md')):
        t=open(f).read(); i=os.path.basename(f)[:-3]; r=sm[i]
        title=re.search(r'^# S-\d+ · (.+)$',t,re.M).group(1); tl=re.search(r'\*\*TL;DR:\*\* (.+)',t).group(1)
        tags=re.search(r'\*\*Tags:\*\* (.*)',t); v=re.search(r'violence (\d)/3',t)
        rows.append([i,title,tl,r['year'],r['kind'],r['pages'],r['books'],r['traditions'],v.group(1) if v else '','NOT verified' not in t,tags.group(1) if tags else ''])
    w=csv.writer(open(R+'/findings/cards/INDEX.csv','w',newline='')); w.writerow(['id','title','tldr','year','kind','pages','books','traditions','violence','quote_ok','tags']); w.writerows(rows)
    print('INDEX rows',len(rows),'quote verified',sum(r[9] for r in rows))
def req(s):
    prompt,idx=B.prep(s)
    return {"custom_id":s['id'],"params":{"model":E.MODEL,"max_tokens":3500,"system":[{"type":"text","text":B.SYS,"cache_control":{"type":"ephemeral"}}],
      "thinking":{"type":"between_tools"},"output_config":{"effort":"low"},"messages":[{"role":"user","content":prompt}]}},prompt
cmd=A[1]
if cmd=='pilot':
    random.seed(7); g=groups()['main']; one=[s for s in g if len(s['pages'])==1]; many=[s for s in g if len(s['pages'])>=2]
    pick=random.sample(one,12)+random.sample(many,8); ti=to=0
    for s in pick:
        s2,j,idx,a,b=B.build(s); ti+=a; to+=b
        if j: md,q=B.render(s,j,idx); open(f"{R}/findings/cards/{s['id']}.md",'w').write(md); print(s['id'],len(s['pages']),'p',a,b,'quote ok' if q else 'quote NOT ok')
    print('pilot cost $',round((ti*2+to*10)/1e6,3))
elif cmd=='submit':
    g=groups()[A[2]]; reqs=[];tin=0
    for s in g: r,p=req(s); reqs.append(r); tin+=len(p)/3.6+1100
    est=(tin*2+len(g)*1000*10)/2e6; print(A[2],'stories',len(g),'est cost $',round(est,1))
    if est>45: sys.exit('over cap')
    ids=[]
    for k in range(0,len(reqs),1500): b=E.C.messages.batches.create(requests=reqs[k:k+1500]); ids.append(b.id); print('batch',b.id)
    open(f"{X}/card_batch_{A[2]}.txt",'w').write('\n'.join(ids))
elif cmd=='status':
    for b in open(f"{X}/card_batch_{A[2]}.txt").read().split(): r=E.C.messages.batches.retrieve(b); print(b[-8:],r.processing_status,r.request_counts)
elif cmd=='collect':
    byid={s['id']:s for s in B.S}; ok=bad=q=ti=to=0; fails=[]
    for b in open(f"{X}/card_batch_{A[2]}.txt").read().split():
        for r in E.C.messages.batches.results(b):
            s=byid[r.custom_id]
            if r.result.type!='succeeded': bad+=1; fails.append(s['id']); continue
            m=r.result.message; j=E.parse(''.join(x.text for x in m.content if x.type=='text'))
            ti+=m.usage.input_tokens+getattr(m.usage,'cache_creation_input_tokens',0)*0; to+=m.usage.output_tokens
            if 'tldr' not in j: bad+=1; fails.append(s['id']); continue
            _,idx=B.prep(s); md,qok=B.render(s,j,idx); open(f"{R}/findings/cards/{s['id']}.md",'w').write(md); ok+=1; q+=qok
    open(X+'/card_failed.txt','a').write('\n'.join(fails)+'\n'); print('cards',ok,'failed',bad,'quote ok',q,'cost ~$',round((ti*2+to*10)/2e6,2)); reindex()
elif cmd=='reindex': reindex()
