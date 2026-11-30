#!/usr/bin/env python3
"""Page-level story extraction. usage: extract.py MODEL OUTDIR "srcprefix|pdf p.N;..."  (key from ../.env)
Reads page text from index/search.db, returns one JSON record per page."""
import sys,os,re,json,sqlite3
D=os.path.dirname(os.path.abspath(__file__))
for l in open(D+'/../../.env'):
    if l.startswith('ANTHROPIC_API_KEY='): os.environ['ANTHROPIC_API_KEY']=l.split('=',1)[1].strip()
import anthropic
C=anthropic.Anthropic()
PRICE={'claude-haiku-5-5':(0.10,0.50),'claude-sonnet-5-5':(2,10)}
names='; '.join(sorted({l.split('\t')[0] for l in open(D+'/../glossary/entities.tsv') if l.strip() and not l.startswith('#')}))
SYS="""You extract STORY UNITS from one page of a source on Sikh history (Banda Singh Bahadur 1708 to Maharaja Ranjit Singh 1801 and the misls). The goal is to help build a kids' anime, so keep the plot, people, places, images and feelings, not just facts.
Rules: use only what the page says; never add outside knowledge; if the text is garbled or OCR-damaged say so in uncertain. Canonical names when they match: """+names+""". Keep dates as the page gives them (mark Bikrami 'Bk.').
Return ONLY a JSON object:
{"page_type":"narrative|genealogy|list|commentary|front_matter|index|other",
 "continues_from_previous":bool,"continues_on_next":bool,
 "units":[{
  "title":"short story title",
  "kind":"battle|anecdote|legend|miracle|political_deal|betrayal|atrocity|martyrdom|rescue|custom|diplomacy|character_sketch|court_intrigue|other",
  "date_as_written":"", "year_ce_estimate":null or int, "place":"",
  "people":[{"name":"","role":"","side":"sikh|mughal|afghan|hindu|british|maratha|other|unclear"}],
  "summary":"2-3 sentences, what happens",
  "beats":["3-6 ordered plot beats"],
  "conflict":"", "outcome":"", "tone":"comic|heroic|tragic|tense|solemn|neutral",
  "quote":"one short verbatim line from the page, or null",
  "source_voice":"documented|traditional|legend_or_rumour|hostile_source|commentary",
  "hedges":["phrases like 'it is said' that mark it as a told story"],
  "visual_hooks":["objects, clothing, scenery, animals an artist could draw"],
  "themes":["unity|rivalry|betrayal|courage|humor|justice|mercy|faith|survival|women|other"],
  "kid_flags":{"violence":0-3,"mature":["..."]},
  "uncertain":"OCR/translation doubts or null"}]}
Include every distinct story or event, however small, but do not split one event into pieces. If the page has no story, return units: []. Do not wrap in markdown."""
def run(model,out,spec):
    pre,loc=spec.split('|'); c=sqlite3.connect(D+'/search.db')
    r=c.execute("select src,text from docs where src like ? and loc=?",(pre+'%',loc)).fetchone()
    resp=C.messages.create(model=model,max_tokens=4000,system=SYS,output_config={'effort':'low'},messages=[{'role':'user','content':f"SOURCE: {r[0]}\nLOCATION: {loc}\n\nPAGE TEXT:\n{r[1]}"}])
    t=''.join(b.text for b in resp.content if b.type=='text').strip()
    t=re.sub(r'^```(?:json)?|```$','',t,flags=re.M).strip()
    try: j=json.loads(t)
    except Exception as e: j={'parse_error':str(e),'raw':t}
    j['_src']=r[0]; j['_loc']=loc; u=resp.usage; p=PRICE[model]
    j['_cost_usd']=round((u.input_tokens*p[0]+u.output_tokens*p[1])/1e6,5); j['_tokens']=[u.input_tokens,u.output_tokens]
    os.makedirs(out,exist_ok=True); json.dump(j,open(f"{out}/{r[0][:20]}_{loc.replace(' ','')}.json",'w'),indent=1,ensure_ascii=False)
    return j
if __name__=='__main__':
    m,o,specs=sys.argv[1:4]
    for s in specs.split(';'):
        j=run(m,o,s); print(m,s,'units',len(j.get('units',[])),'cost',j['_cost_usd'],j['_tokens'])
