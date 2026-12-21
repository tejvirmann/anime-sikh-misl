import os,re,json,glob,sqlite3,collections
os.chdir('/Users/tejvirmann/Documents/anime/sikh-misl/data')
db='index/search.db'
if os.path.exists(db): os.remove(db)
c=sqlite3.connect(db)
c.execute("create virtual table docs using fts5(src,loc,kind,text,tokenize='porter unicode61')")
rows=[]
for b in sorted(os.listdir('text-clean')):
    for p in sorted(glob.glob(f'text-clean/{b}/p*.md')):
        n=int(re.search(r'p(\d+)',os.path.basename(p)).group(1))
        rows.append((b,f'pdf p.{n}','book',re.sub(r'<!--.*?-->','',open(p).read())))

TR={'shamsher':'shamsher-khalsa-part2-after-banda-gian-singh-en','shamsher-1-banda':'shamsher-khalsa-part1-banda-gian-singh-en','raj-khalsa':'raj-khalsa-part1-misls-ranjit-singh-gian-singh-en','raj-khalsa-2-states':'raj-khalsa-part2-phulkian-states-gian-singh-en'}
for d,name in TR.items():
    for p in sorted(glob.glob(f'translation/{d}/p*.md')):
        n=int(re.search(r'p(\d+)',os.path.basename(p)).group(1)); rows.append((name,f'pdf p.{n}','book',open(p).read()))
for f in sorted(glob.glob('text-web/missionsikhism/*.md')):
    rows.append(('missionsikhism',os.path.basename(f)[:-3],'web',open(f).read()))
for f in sorted(glob.glob('text-web/daarji/*.md')):
    rows.append(('daarji',os.path.basename(f)[:-3],'web',open(f).read()))
for f in sorted(glob.glob('video/chunks/*.jsonl')):
    v=os.path.basename(f)[:-6]
    for l in open(f):
        j=json.loads(l); s=j['start_ms']//1000
        rows.append((v,f'{s//3600:02d}:{s//60%60:02d}:{s%60:02d}','video',j['text']))
c.executemany("insert into docs values(?,?,?,?)",rows); c.commit()
# entity & year maps
ents=[(l.split('\t')[0],re.compile(l.split('\t')[1],re.I)) for l in open('glossary/entities.tsv') if l.strip() and not l.startswith('#')]
M=collections.defaultdict(lambda:collections.defaultdict(list)); Y=collections.defaultdict(lambda:collections.defaultdict(list))
for s,loc,k,t in rows:
    for n,r in ents:
        if r.search(t): M[s][n].append(loc)
    for y in set(re.findall(r'\b(17[0-9]{2}|18[0-4][0-9])\b',t)): Y[s][y].append(loc)
os.makedirs('index/maps',exist_ok=True)
def comp(L):
    return ', '.join(l.replace('pdf p.','') for l in L[:40])+(f' … (+{len(L)-40})' if len(L)>40 else '')
for s in M:
    o=f'# Name map: {s}\nName → locations (PDF page or timestamp). Count in brackets.\n\n'
    for n,L in sorted(M[s].items(),key=lambda x:-len(x[1])): o+=f'- **{n}** [{len(L)}]: {comp(L)}\n'
    o+='\n# Year map\n'
    for y,L in sorted(Y[s].items()): o+=f'- {y} [{len(L)}]: {comp(L)}\n'
    open(f'index/maps/{s}.md','w').write(o)
print(len(rows),len(M))
