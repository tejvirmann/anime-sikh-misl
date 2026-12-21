"""Free sweeps that build lead lists. Outputs: index/leads_headings.csv, leads_names.csv, leads_markers.csv"""
import sqlite3,re,csv,glob,os,collections
D=os.path.dirname(os.path.abspath(__file__)); c=sqlite3.connect(D+'/search.db')
OUT=[p for p in ('anglo','khushwant-singh-volume-2','a-history-of-the-sikhs-volume-2','the-sikh-army','martyrs-shaheeds-part-ii')]
def inscope(s): return not any(o in s for o in OUT)
# 1 headings
rows=[]
for f in sorted(glob.glob(D+'/books/*/TOC.md')):
    b=os.path.basename(os.path.dirname(f))
    for l in open(f):
        m=re.match(r'^\|\s*(\d+)\s*\|\s*([^|]+?)\s*\|\s*([\d–-]+)',l)
        if m: rows.append((b,m.group(1),m.group(2),'pdf p.'+m.group(3))); continue
        m=re.match(r'^- \*\*(\d+)\.\*\* (.+?) — (pdf p\.\d+)',l)
        if m: rows.append((b,m.group(1),m.group(2),m.group(3)))
# Bhangu has no generated TOC: take episode titles from its printed contents (pdf p.6-8)
for loc in ('pdf p.6','pdf p.7','pdf p.8'):
    t=c.execute("select text from docs where src like 'sri-gur-panth%' and loc=?",(loc,)).fetchone()[0]
    t=re.sub(r'[ .…]{2,}',' ',t)
    for n,ti in re.findall(r'(\d{2,3}) Episode ([^0-9]{3,90})',t): rows.append(('sri-gur-panth-prakash-volume-2',n,ti.replace('About ','').strip(),'contents '+loc))
w=csv.writer(open(D+'/leads_headings.csv','w',newline='')); w.writerow(['src','n','title','loc','in_scope']); 
for r in rows: w.writerow(list(r)+[inscope(r[0])])
print('headings',len(rows))
# 3 story markers
MK=['"it is said"','legend','"tradition says"','"according to tradition"','miracle*','"it is related"','anecdote','"the story goes"','prophecy','prophesied','boon','curse','"in a dream"','"folk tale"','"popular belief"','"is said to have"','"a story"','"tradition has it"']
mk=csv.writer(open(D+'/leads_markers.csv','w',newline='')); mk.writerow(['src','loc','marker','snippet'])
n=0; per=collections.Counter()
seen=set()
for m in MK:
    for src,loc,sn in c.execute("select src,loc,snippet(docs,3,'[',']','…',28) from docs where kind='book' and docs match ?",(m,)):
        if not inscope(src) or (src,loc) in seen: continue
        seen.add((src,loc)); mk.writerow([src,loc,m.strip('"'),sn.replace('\n',' ')]); n+=1; per[src[:30]]+=1
print('markers',n); print(per.most_common(12))

# 2 names (in-scope books): person-like names recurring in 3+ books
cat=''
for f in ('findings/CATALOG.md','findings/CHARACTERS.md'):
    try: cat+=open(D+'/../../'+f).read().lower()
    except: pass
rx=re.compile(r"\b([A-Z][a-z]+(?:\s[A-Z][a-z]+){0,2}\s(?:Singh|Khan|Shah|Kaur|Rai|Beg|Mal|Das|Chand|Ram))\b")
cnt=collections.Counter(); bk=collections.defaultdict(set)
for src,t in c.execute("select src,text from docs where kind='book'"):
    if not inscope(src): continue
    for m in rx.findall(t): cnt[m]+=1; bk[m].add(src[:30])
nw=csv.writer(open(D+'/leads_names.csv','w',newline='')); nw.writerow(['name','books','mentions','in_catalog'])
k=0
for n,v in sorted(cnt.items(),key=lambda x:-len(bk[x[0]])*1000-x[1]):
    if len(bk[n])>=3 and v>=10: nw.writerow([n,len(bk[n]),v,n.lower() in cat]); k+=1
print('names',k)
