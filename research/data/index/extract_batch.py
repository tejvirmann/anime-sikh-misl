#!/usr/bin/env python3
"""Stage 1: read every in-scope page with Sonnet (slim schema) via the Message Batches API.
usage: extract_batch.py test | submit | status | collect      (key from ../../.env; never printed)"""
import sys,os,re,json,sqlite3
D=os.path.dirname(os.path.abspath(__file__)); X=D+'/../extract'; os.makedirs(X+'/pages',exist_ok=True)
for l in open(D+'/../../.env'):
    if l.startswith('ANTHROPIC_API_KEY='): os.environ['ANTHROPIC_API_KEY']=l.split('=',1)[1].strip()
import anthropic
C=anthropic.Anthropic(); MODEL='claude-sonnet-5-5'; PI,PO=2.0,10.0   # $/M; batch is 50% of this
OUT=('anglo','khushwant-singh-volume-2','a-history-of-the-sikhs-volume-2','the-sikh-army','martyrs-shaheeds-part-ii')
names='; '.join(sorted({l.split('\t')[0] for l in open(D+'/../glossary/entities.tsv') if l.strip() and not l.startswith('#')}))
SYS="""You extract STORY UNITS from one page of a source on Sikh history (Banda Singh Bahadur 1708 to Maharaja Ranjit Singh and the misls). Purpose: build a catalogue of stories for a kids' anime. Use only what the page says; add no outside knowledge. If text is garbled/OCR-damaged, say so in "uncertain". Use these canonical names when they match: """+names+""". Keep dates as written (Bikrami = 'Bk.').
Return ONLY one JSON object, no markdown:
{"page_type":"narrative|genealogy|list|commentary|front_matter|index|other","cont_prev":bool,"cont_next":bool,
"units":[{"title":"<=8 words","kind":"battle|anecdote|legend|miracle|political_deal|betrayal|atrocity|martyrdom|rescue|custom|diplomacy|character_sketch|court_intrigue|other",
"date":"as written or ''","year":int|null,"place":"","people":[{"n":"name","role":"<=6 words","side":"sikh|mughal|afghan|hindu|british|maratha|other|unclear"}],
"summary":"1-2 sentences, <=40 words","voice":"documented|traditional|legend|hostile|commentary","hedges":["e.g. it is said"],
"themes":["unity|rivalry|betrayal|courage|humor|justice|mercy|faith|survival|women|other"],"violence":0-3,"quote":"short verbatim line or null","uncertain":"or null"}]}
List every distinct story or event, however small, but do not split one event in pieces. Max 10 units per page. No story on the page: "units":[]."""
def pages():
    c=sqlite3.connect(D+'/search.db'); rows=[]
    for src,loc,kind,t in c.execute("select src,loc,kind,text from docs order by src,rowid"):
        if kind=='book' and (any(o in src for o in OUT) or len(t)<600): continue
        rows.append((src,loc,t))
    return rows
def req(i,src,loc,t):
    return {"custom_id":f"p{i:05d}","params":{"model":MODEL,"max_tokens":3000,"system":[{"type":"text","text":SYS,"cache_control":{"type":"ephemeral"}}],"thinking":{"type":"between_tools"},
      "output_config":{"effort":"low"},"messages":[{"role":"user","content":f"SOURCE: {src}\nLOCATION: {loc}\n\nPAGE TEXT:\n{t}"}]}}
def parse(t):
    t=re.sub(r'^```(?:json)?|```$','',t.strip(),flags=re.M).strip()
    try: return json.loads(t)
    except Exception as e: return {'parse_error':str(e),'raw':t[-300:]}
if __name__=='__main__':
    cmd=sys.argv[1]; P=pages()
    if cmd=='test':
        src,loc,t=[p for p in P if p[0].startswith('raj-khalsa-part1') and p[1]=='pdf p.109'][0]
        r=C.messages.create(**req(0,src,loc,t)['params']); u=r.usage
        j=parse(''.join(b.text for b in r.content if b.type=='text'))
        print('parse ok' if 'parse_error' not in j else 'PARSE FAIL','units',len(j.get('units',[])),'tokens',u.input_tokens,u.output_tokens,'cost@batch $',round((u.input_tokens*PI+u.output_tokens*PO)/2e6,4))
        print([x['title'] for x in j.get('units',[])])
    elif cmd=='submit':
        man={f"p{i:05d}":[s,l] for i,(s,l,t) in enumerate(P)}
        est_in=sum(len(t)/4+1500 for s,l,t in P); est=(est_in*PI+len(P)*800*PO)/2e6
        print('pages',len(P),'est cost $',round(est,1))
        if est>70: sys.exit('estimate above cap, abort')
        json.dump(man,open(X+'/manifest.json','w'))
        ids=[]
        for k in range(0,len(P),3000):   # keep each batch well under size limits
            b=C.messages.batches.create(requests=[req(i,*P[i]) for i in range(k,min(k+3000,len(P)))]); ids.append(b.id); print('batch',b.id)
        open(X+'/batch_ids.txt','w').write('\n'.join(ids))
    elif cmd=='status':
        for b in open(X+'/batch_ids.txt').read().split():
            r=C.messages.batches.retrieve(b); print(b[-8:],r.processing_status,r.request_counts)
    elif cmd=='collect':
        man=json.load(open(X+'/manifest.json')); tot_in=tot_out=ok=bad=0
        for b in open(X+'/batch_ids.txt').read().split():
            for r in C.messages.batches.results(b):
                cid=r.custom_id; s,l=man[cid]
                if r.result.type!='succeeded': bad+=1; json.dump({'src':s,'loc':l,'error':r.result.type},open(f'{X}/pages/{cid}.json','w')); continue
                m=r.result.message; j=parse(''.join(x.text for x in m.content if x.type=='text'))
                if m.stop_reason=='max_tokens': j['truncated']=True
                j.update(src=s,loc=l,tokens=[m.usage.input_tokens,m.usage.output_tokens]); tot_in+=m.usage.input_tokens; tot_out+=m.usage.output_tokens
                json.dump(j,open(f'{X}/pages/{cid}.json','w'),ensure_ascii=False); ok+=1
        print('ok',ok,'failed',bad,'in',tot_in,'out',tot_out,'cost $',round((tot_in*PI+tot_out*PO)/2e6,2))
