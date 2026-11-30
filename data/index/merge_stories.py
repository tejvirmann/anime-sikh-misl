#!/usr/bin/env python3
"""Stage 2b: Sonnet reads one-line summaries of grouped mentions and merges fragments of the same story.
Writes extract/merged.json ({sets:[{ids,title,story}]}) and extract/stories_merged.csv"""
import sys,os,re,json,csv,glob,collections,concurrent.futures as cf
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import extract_batch as E
X=E.X
rows={r['id']:r for r in csv.DictReader(open(X+'/stories.csv'))}
cl={}
for l in open(X+'/clusters.jsonl'):
    j=json.loads(l); cl[j['id']]=j['members']
pc={}
def unit(m):
    f,i=m.rsplit('.',1)
    if f not in pc: pc[f]=json.load(open(f'{X}/pages/{f}.json'))
    return pc[f]['units'][int(i)]
def line(sid):
    r=rows[sid]; us=[unit(m) for m in cl[sid]]
    s=max((u.get('summary','') for u in us),key=len)
    return f"{sid}|{r['year']}|{r['kind']}|{r['pages']}p/{r['books']}b|{r['title'][:70]}|{s[:170]}|{r['people'].split(',')[0]}"
# chunk by lead person, else decade
def key(r):
    p=r['people'].split(',')[0]; return (p or 'zz_'+str((int(r['year'])//10) if r['year'] else 0), r['year'] or '0')
ids=sorted(rows,key=lambda s:key(rows[s])); chunks=[ids[i:i+200] for i in range(0,len(ids),200)]
SYS="""You are cleaning a catalogue of story mentions extracted from books on Sikh history (1708 to the early 1800s). Each line: id|year|kind|pages/books|title|summary|lead person.
Task: (1) find lines that describe the SAME story or event (fragments from different books or pages) and group them; (2) judge whether each group is a STORY (a narrative event or anecdote with people and stakes that could become an episode scene) or BACKGROUND (administration, tribute, genealogy, general description, comment).
Be careful: different battles, different years, or different people are different stories. A long campaign may be one story only if the lines are clearly about the same episode.
Return ONLY JSON: {"sets":[{"ids":["S-0001","S-0007"],"title":"canonical title","story":true}]}
Include a set for every line that is a STORY, even if it is alone (ids has one entry); omit lines that are BACKGROUND."""
def go(ch):
    for att in range(3):
        try:
            r=E.C.messages.create(model=E.MODEL,max_tokens=12000,system=SYS,thinking={"type":"between_tools"},output_config={"effort":"low"},
              messages=[{"role":"user","content":"\n".join(line(s) for s in ch)}])
            j=E.parse(''.join(b.text for b in r.content if b.type=='text'))
            if 'sets' in j: return j['sets'],r.usage.input_tokens,r.usage.output_tokens
        except Exception as e: err=str(e)
    return [],0,0
sets=[];ti=to=0
with cf.ThreadPoolExecutor(6) as ex:
    for s,a,b in ex.map(go,chunks): sets+=s; ti+=a; to+=b
print('chunks',len(chunks),'sets',len(sets),'cost $',round((ti*2+to*10)/1e6,2))
json.dump({'sets':sets},open(X+'/merged.json','w'),ensure_ascii=False)
