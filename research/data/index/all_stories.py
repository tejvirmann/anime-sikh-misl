#!/usr/bin/env python3
"""Write findings/ALL-STORIES.csv: every merged story with a one-line summary, people and book+page locations."""
import sys,os,re,json,csv,glob,collections,statistics
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import extract_batch as E
X=E.X; R=os.path.abspath(X+'/../..')
src=open(os.path.dirname(os.path.abspath(__file__))+'/build_cards.py').read()
M=eval(re.search(r"^M=(\[.*?\])\ndef meta",src,re.S|re.M).group(1))
def ab(s):
    for m in M:
        if s.startswith(m[0]): return m[1]
    return s[:10]
cl={}
for l in open(X+'/clusters.jsonl'): j=json.loads(l); cl[j['id']]=j['members']
pc={}
def unit(m):
    f,i=m.rsplit('.',1)
    if f not in pc: pc[f]=json.load(open(f'{X}/pages/{f}.json'))
    j=pc[f]; u=j['units'][int(i)]; u['_src']=j['src']; u['_loc']=j['loc']; return u
sets=json.load(open(X+'/merged.json'))['sets']; sm={r['title']:r for r in []}
mer=list(csv.DictReader(open(X+'/stories_merged.csv')))
cards={os.path.basename(f)[:-3] for f in glob.glob(R+'/findings/cards/S-*.md')}
w=csv.writer(open(R+'/findings/ALL-STORIES.csv','w',newline=''))
w.writerow(['id','title','year','kind','pages','books','traditions','violence_max','themes','voice','summary','people','where (book pages)','card'])
for r in mer:
    us=[unit(m) for g in r['member_groups'].split() if g in cl for m in cl[g]]
    if not us: continue
    th=','.join(t for t,_ in collections.Counter(t for u in us for t in u.get('themes',[])).most_common(3)); vo=collections.Counter(u.get('voice') for u in us).most_common(1)[0][0]
    best=max(us,key=lambda u:len(u.get('summary','')))
    ppl=collections.Counter(p.get('n','') for u in us for p in u.get('people',[]) if isinstance(p,dict)).most_common(5)
    per=collections.defaultdict(set)
    for u in us:
        n=re.sub(r'\D','',u['_loc']); per[ab(u['_src'])].add(int(n) if n and u['_loc'].startswith('pdf') else u['_loc'])
    where='; '.join(f"{a} p.{','.join(map(str,sorted(v,key=str)[:6]))}" for a,v in sorted(per.items(),key=lambda x:-len(x[1])))
    w.writerow([r['id'],r['title'],r['year'],r['kind'],r['pages'],r['books'],r['traditions'],r['violence_max'],th,vo,best.get('summary',''),', '.join(p for p,_ in ppl),where,'yes' if r['id'] in cards else ''])
print('rows',len(mer))
