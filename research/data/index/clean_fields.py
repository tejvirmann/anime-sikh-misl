#!/usr/bin/env python3
"""Fill missing years (from characters + summary) and merge character-name variants.
Writes extract/year_est.json and extract/name_map.json. usage: clean_fields.py years|names"""
import sys,os,re,json,csv,collections,concurrent.futures as cf
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import extract_batch as E
X=E.X; R=os.path.abspath(X+'/../..')
rows=list(csv.DictReader(open(R+'/findings/ALL-STORIES.csv')))
def call(sys_,user,mt=8000):
    for _ in range(3):
        try:
            r=E.C.with_options(timeout=180,max_retries=2).messages.create(model=E.MODEL,max_tokens=mt,system=sys_,thinking={"type":"between_tools"},output_config={"effort":"low"},messages=[{"role":"user","content":user}])
            j=E.parse(''.join(b.text for b in r.content if b.type=='text'))
            if 'parse_error' not in j: return j,r.usage.input_tokens,r.usage.output_tokens
        except Exception as e: pass
    return {},0,0
if sys.argv[1]=='years':
    todo=[r for r in rows if not r['year']]
    SYS="""You date undated episodes from Sikh history (1708-1849). For each line give the most likely year (CE) from the characters, events and context in the summary, using general historical knowledge of who was active when (e.g. Banda 1709-16, Zakariya Khan governor 1726-45, Abdali's invasions 1748-67, Ranjit Singh Maharaja 1801-39). Return ONLY JSON: {"id":{"y":year or null,"lo":year,"hi":year,"conf":"high|med|low"}}. Use null if it cannot be dated even roughly. Never guess beyond what the characters and events support."""
    chunks=[todo[i:i+80] for i in range(0,len(todo),80)]; out={}; ti=to=0
    def go(ch): return call(SYS,'\n'.join(f"{r['id']}|{r['title']}|{r['summary'][:230]}|{r['people'][:90]}|{r['where (book pages)'].split(';')[0]}" for r in ch))
    with cf.ThreadPoolExecutor(6) as ex:
        for j,a,b in ex.map(go,chunks): out.update(j); ti+=a; to+=b
    json.dump(out,open(X+'/year_est.json','w')); print('dated',sum(1 for v in out.values() if isinstance(v,dict) and v.get('y')),'of',len(todo),'cost $',round((ti*2+to*10)/1e6,2))
else:
    c=collections.Counter(p.strip() for r in rows for p in r['people'].split(',') if p.strip())
    names=[n for n,v in c.most_common() if v>=2]
    SYS="""You normalise character names from a database about Sikh history. Given names (with counts), group spelling variants and obvious aliases of the SAME person into one canonical name (the most standard English form, e.g. 'Ranjit Singh', 'Jassa Singh Ahluwalia'). Do NOT merge different people who share a first name (e.g. Jassa Singh Ahluwalia vs Jassa Singh Ramgarhia), and do not merge a person with a group or title. Return ONLY JSON: {"variant":"canonical", ...} listing only names whose canonical form differs from themselves."""
    chunks=[names[i:i+350] for i in range(0,len(names),350)]
    # give the top names to every chunk so variants map to the same canonical
    top=[n for n,_ in c.most_common(120)]; out={}; ti=to=0
    def go(ch): return call(SYS,'KNOWN COMMON NAMES: '+'; '.join(top)+'\n\nNAMES TO NORMALISE:\n'+'\n'.join(f"{n} ({c[n]})" for n in ch))
    with cf.ThreadPoolExecutor(4) as ex:
        for j,a,b in ex.map(go,chunks): out.update(j); ti+=a; to+=b
    json.dump(out,open(X+'/name_map.json','w'),ensure_ascii=False,indent=0); print('names considered',len(names),'mapped',len(out),'cost $',round((ti*2+to*10)/1e6,2))
