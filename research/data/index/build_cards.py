#!/usr/bin/env python3
"""Stage 3: write story cards. usage: build_cards.py [N=300]
Reads extract/merged.json + clusters; Sonnet writes each card from ONLY the pages of that story; code adds counts and locations."""
import sys,os,re,json,csv,sqlite3,collections,statistics,concurrent.futures as cf
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import extract_batch as E
X=E.X; R=os.path.abspath(X+'/../..')
try: N=int(sys.argv[1])
except Exception: N=300
M=[('shamsher-khalsa-part1','SK1','Shamsher Khalsa Part 1 (English machine translation of Twarikh Guru Khalsa)','Giani Gian Singh, 1892','traditional','shamsher-1-banda'),
('shamsher-khalsa-part2','SK2','Shamsher Khalsa Part 2 (English machine translation)','Giani Gian Singh, 1892','traditional','shamsher'),
('raj-khalsa-part1','RK1','Raj Khalsa Part 1 (English machine translation)','Giani Gian Singh, 1892','traditional','raj-khalsa'),
('raj-khalsa-part2','RK2','Raj Khalsa Part 2 (English machine translation)','Giani Gian Singh, 1892','traditional','raj-khalsa-2-states'),
('sri-gur-panth','Bhangu','Sri Gur Panth Prakash, vol. 2 (tr. Kulwant Singh)','Rattan Singh Bhangu, 1841','traditional',None),
('life-of-banda','GS-Banda','Life of Banda Singh Bahadur','Ganda Singh','documented',None),
('a-short-history','TS-GS','A Short History of the Sikhs, vol. 1','Teja Singh and Ganda Singh','documented',None),
('sardar-jassa','JassaAhl','Sardar Jassa Singh Ahluwalia','Ganda Singh','documented',None),
('a-history-of-the-sikhs-volume-1','KS1','A History of the Sikhs, vol. 1','Khushwant Singh','documented',None),
('history-of-the-sikhs-evolution','HRG2','History of the Sikhs vol. 2: Evolution of Sikh Confederacies','Hari Ram Gupta','documented',None),
('history-of-the-sikhs-sikh-domination','HRG3','History of the Sikhs vol. 3: Sikh Domination of the Mughal Empire','Hari Ram Gupta','documented',None),
('history-of-the-sikhs-the-sikh-commonwealth','HRG4','History of the Sikhs vol. 4: The Sikh Commonwealth','Hari Ram Gupta','documented',None),
('history-of-the-sikhs-the-sikh-lion','HRG5','History of the Sikhs vol. 5: The Sikh Lion of Lahore','Hari Ram Gupta','documented',None),
('history-of-punjab','Narang','History of Punjab 1500-1858','Kirpal Singh Narang','documented',None),
('the-sikhs-of','Grewal','The Sikhs of the Punjab','J. S. Grewal','documented',None),
('sikh-history-from-persian','Persian','Sikh History from Persian Sources','Grewal and Habib (eds)','hostile/outside',None),
('cunning',"Cunn","History of the Sikhs",'J. D. Cunningham, 1849','outside',None),
('origin-of','Prinsep','Origin of the Sikh Power in the Punjab','H. T. Prinsep, 1834','outside',None),
('the-sikh-empire','Seetal','The Sikh Empire and Maharaja Ranjeet Singh','Sohan Singh Seetal','documented',None),
('brief-history','BriefMisl','Brief History of the Sikh Misls','Sikh Missionary College','tertiary',None),
('the-sikh-martyrs-shaheeds-part-i','Shaheeds1','The Sikh Martyrs, Part I','Sawan Singh','traditional',None),
('the-khalsa-generals','Generals','The Khalsa Generals','Gurbaksh Singh','tertiary',None),
('general-hari','HSN-Sandhu','General Hari Singh Nalwa','Autar Singh Sandhu','documented',None),
('life-and-acc','HSN-Nayyar','Life and Accomplishments of Sardar Hari Singh Nalwa','Gurbachan Singh Nayyar','documented',None),
('part','Video','Lecture video (transcript)','','tertiary',None),('missionsikhism','MS','missionsikhism.org','','tertiary',None)]
def meta(src):
    for m in M:
        if src.startswith(m[0]): return m
    return (src,src[:12],src,'','?',None)
def tradkey(src):
    ab=meta(src)[1]; return {'SK1':'GianBhangu','SK2':'GianBhangu','RK1':'GianBhangu','RK2':'GianBhangu','Bhangu':'GianBhangu','HRG2':'Gupta','HRG3':'Gupta','HRG4':'Gupta','HRG5':'Gupta','GS-Banda':'GS','TS-GS':'GS','JassaAhl':'GS'}.get(ab,ab)
rows={r['id']:r for r in csv.DictReader(open(X+'/stories.csv'))}; cl={}
for l in open(X+'/clusters.jsonl'): j=json.loads(l); cl[j['id']]=j['members']
pc={}
def unit(m):
    f,i=m.rsplit('.',1)
    if f not in pc: pc[f]=json.load(open(f'{X}/pages/{f}.json'))
    j=pc[f]; u=j['units'][int(i)]; u['_src']=j['src']; u['_loc']=j['loc']; return u
db=sqlite3.connect(E.D+'/search.db',check_same_thread=False)
def pagetext(src,loc):
    c=sqlite3.connect(E.D+'/search.db'); r=c.execute("select text from docs where src=? and loc=?",(src,loc)).fetchone(); c.close(); return r[0] if r else ''
sets=json.load(open(X+'/merged.json'))['sets']; S=[]
for s in sets:
    ids=[i for i in s['ids'] if i in cl]
    if not ids: continue
    us=[unit(m) for i in ids for m in cl[i]]
    pages={(u['_src'],u['_loc']) for u in us}; books={u['_src'] for u in us if meta(u['_src'])[1] not in ('Video','MS')}
    tr={tradkey(b) for b in books}; yrs=[u['year'] for u in us if isinstance(u.get('year'),int)]
    S.append(dict(title=s['title'],ids=ids,us=us,pages=pages,books=books,tr=tr,year=int(statistics.median(yrs)) if yrs else None,
      kind=collections.Counter(u.get('kind') for u in us).most_common(1)[0][0],viol=max((u.get('violence') or 0) for u in us),
      voices=collections.Counter(u.get('voice') for u in us)))
S.sort(key=lambda s:(-len(s['tr']),-len(s['books']),-len(s['pages'])))
for n,s in enumerate(S,1): s['id']=f"S-{n:04d}"
w=csv.writer(open(X+'/stories_merged.csv','w',newline='')); w.writerow(['id','title','year','kind','mentions','pages','books','traditions','violence_max','voices','member_groups'])
for s in S: w.writerow([s['id'],s['title'],s['year'] or '',s['kind'],len(s['us']),len(s['pages']),len(s['books']),len(s['tr']),s['viol'],dict(s['voices']),' '.join(s['ids'])])
print('merged stories',len(S),'| in 2+ traditions',sum(len(s['tr'])>=2 for s in S))
SYS="""You write one STORY CARD for a kids' anime research library on the Sikh misl period (1708 to the early 1800s). You get the pages from the books that tell this story. Use ONLY those pages. Never add outside knowledge. Where books differ, say how. Mark what is legend or 'it is said'. Be accurate, plain and concrete.
Return ONLY JSON: {"title":"","tldr":"one sentence","time":{"as_written":"","year_ce":int|null,"period":"e.g. 'Ranjit Singh's rise'"},"place":"",
"characters":[{"name":"","role":"in this story","side":"sikh|mughal|afghan|hindu|british|maratha|other"}],
"context":"2-3 sentences of what led up to it and why it matters","paragraph":"one accurate paragraph, 80-140 words, a retelling from the pages only",
"how_told":"documented|traditional|legend|mixed","agreement":"where the books agree or differ, 1-3 sentences, or 'only one source'",
"quote":{"text":"verbatim from one page, max 25 words","page":"the id of that page"},
"kid_notes":{"violence":0-3,"adaptable":true|false,"notes":""},"tags":[],"visual_hooks":[],"best_page":"id of the page with the fullest telling","doubts":"OCR/translation doubts or null"}"""
def prep(s):
    per=collections.defaultdict(collections.Counter)
    for u in s['us']: per[u['_src']][u['_loc']]+=1
    srcs=sorted(per,key=lambda b:-sum(per[b].values()))[:6]; chosen=[]
    for b in srcs:
        for loc,_ in per[b].most_common(2): chosen.append((b,loc))
    chosen=chosen[:10]; txt=[];idx={}
    for k,(b,loc) in enumerate(chosen,1):
        t=pagetext(b,loc)[:5500]; pid=f"P{k}"; idx[pid]=(b,loc,t); txt.append(f"[{pid}] {meta(b)[1]} {loc}\n{t}")
    prompt=f"Story (working title): {s['title']}\n\nPAGES:\n\n"+"\n\n".join(txt)
    return prompt,idx
def build(s):
    prompt,idx=prep(s)
    for att in range(3):
        try:
            r=E.C.with_options(timeout=150,max_retries=2).messages.create(model=E.MODEL,max_tokens=3500,system=SYS,thinking={"type":"between_tools"},output_config={"effort":"low"},messages=[{"role":"user","content":prompt}])
            j=E.parse(''.join(b.text for b in r.content if b.type=='text'))
            if 'tldr' in j: return s,j,idx,r.usage.input_tokens,r.usage.output_tokens
        except Exception as e: pass
    return s,None,idx,0,0
def norm(t): return re.sub(r'[\s\W]+',' ',t.lower()).strip()
os.makedirs(R+'/findings/cards',exist_ok=True); ti=to=0; fail=0; idxrows=[]
def render(s,j,idx):
    q=j.get('quote') or {}; qt=q.get('text',''); qp=idx.get(q.get('page'),(0,0,''))[2]; qok=bool(qt) and norm(qt) in norm(qp)
    L=[f"# {s['id']} · {j['title']}",'',f"**TL;DR:** {j['tldr']}",'']
    T=j.get('time',{}); L+=[f"**Time:** {T.get('as_written') or 'not dated'} · about {T.get('year_ce') or s['year'] or '?'} CE · {T.get('period','')}",f"**Place:** {j.get('place','')}",'','**Characters**']
    L+=[f"- {c['name']}: {c.get('role','')} ({c.get('side','')})" for c in j.get('characters',[])]
    L+=['',f"**Context:** {j.get('context','')}",'',j.get('paragraph',''),'',f"**How it is told:** {j.get('how_told','')} · {dict(s['voices'])}",f"**Agreement:** {j.get('agreement','')}",'']
    L+=[f"**Counts (by code):** {len(s['pages'])} pages · {len(s['books'])} books · {len(s['tr'])} independent traditions · {len(s['us'])} mentions",'','## Where to read it']
    best=idx.get(j.get('best_page'),None)
    byb=collections.defaultdict(list)
    for b,loc in sorted(s['pages']): byb[b].append(loc)
    for b in sorted(byb,key=lambda b:(-(best is not None and best[0]==b),-len(byb[b]))):
        m=meta(b); pg=', '.join(l.replace('pdf p.','p.') for l in sorted(byb[b],key=lambda x:int(re.sub(r'\D','',x) or 0))[:8])
        tag=' (**full telling**)' if best and best[0]==b else ''
        op=f"data/translation/{m[5]}/pNNNN.md · " if m[5] else ''
        L.append(f"- **{m[2]}**, {m[3]} · {m[4]}{tag}: {pg}  \n  open: {op}`python index/cite.py` → `get_page('{b}', '{sorted(byb[b])[0]}')`")
    L+=['',f"**Quote:** \"{qt}\" ({'verified on page' if qok else 'NOT verified, check'})" if qt else '', f"**Kid notes:** violence {j.get('kid_notes',{}).get('violence')}/3 · {j.get('kid_notes',{}).get('notes','')}",f"**Tags:** {', '.join(j.get('tags',[]))}",f"**Visual hooks:** {', '.join(j.get('visual_hooks',[]))}"]
    if j.get('doubts'): L.append(f"**Doubts:** {j['doubts']}")
    L+=['',f"_Status: unchecked (machine-written from the pages above; human review pending)._"]
    return '\n'.join(L),qok
if __name__=='__main__':
    pick=[s for s in S if s['year'] is None or s['year']<=1830][:N]
    done={f[:-3] for f in os.listdir(R+'/findings/cards') if f.endswith('.md')} if os.path.isdir(R+'/findings/cards') else set()
    pick=[s for s in pick if s['id'] not in done]; print('to write',len(pick),'(skipping',len(done),'already done)')
    with cf.ThreadPoolExecutor(8) as ex:
        for fut in cf.as_completed([ex.submit(build,s) for s in pick]):
            s,j,idx,a,b=fut.result()
            ti+=a; to+=b
            if not j: fail+=1; continue
            md,qok=render(s,j,idx); open(f"{R}/findings/cards/{s['id']}.md",'w').write(md)
            idxrows.append([s['id'],j['title'],j['tldr'],s['year'] or '',s['kind'],len(s['pages']),len(s['books']),len(s['tr']),s['viol'],qok,','.join(j.get('tags',[]))])
    import glob
    w=csv.writer(open(R+'/findings/cards/INDEX.csv','w',newline='')); w.writerow(['id','title','tldr','year','kind','pages','books','traditions','violence','quote_ok','tags']); w.writerows(sorted(idxrows))
    print('cards',len(idxrows),'failed',fail,'quote verified',sum(r[9] for r in idxrows),'cost $',round((ti*2+to*10)/1e6,2))
    
