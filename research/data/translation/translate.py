#!/usr/bin/env python3
# usage: translate.py MODEL OUTDIR book:page,page,...   (reads ../.env for ANTHROPIC_API_KEY)
import sys,os,glob,re,concurrent.futures as cf
for l in open(os.path.join(os.path.dirname(__file__),'../../.env')):
    if l.startswith('ANTHROPIC_API_KEY='): os.environ['ANTHROPIC_API_KEY']=l.split('=',1)[1].strip()
import anthropic
C=anthropic.Anthropic()
R=os.path.join(os.path.dirname(__file__),'..')
PRICE={'claude-sonnet-5-5':(2,10),'claude-opus-5-5':(4,20)}
names=sorted({l.split('\t')[0] for l in open(f'{R}/glossary/entities.tsv') if l.strip() and not l.startswith('#')})
SYS=("You translate 19th-century Punjabi (Gurmukhi) Sikh history by Giani Gian Singh into clear, faithful English. "
"The input is OCR text and contains errors. Rules: translate everything, omit nothing, add nothing; keep the order; "
"keep section numbers/headings; render proper names with these canonical spellings when they match: "+"; ".join(names)+". "
"For other names use standard Sikh-history English spellings. If a word or passage is too garbled to read with confidence, "
"write [unclear: best guess?] and never invent a plausible sentence. Keep dates as written (Bikrami years stay Bikrami, mark 'Bk.'). "
"Verse: translate as plain prose lines. Output only the translation of the PAGE; the context lines are for reading only.")
def page(book,n):
    p=glob.glob(f'{R}/text/{book}*')[0]; f=lambda k:(re.sub(r'<!--.*?-->\n?','',open(f'{p}/p{k:04d}.md').read()) if os.path.exists(f'{p}/p{k:04d}.md') else '')
    return f(n-1).strip().splitlines()[-3:],f(n).strip(),f(n+1).strip().splitlines()[:3]
def run(a):
    model,out,book,n=a; pv,cur,nx=page(book,n)
    msg=f"CONTEXT (end of previous page, do not translate):\n{chr(10).join(pv)}\n\nPAGE TO TRANSLATE:\n{cur}\n\nCONTEXT (start of next page, do not translate):\n{chr(10).join(nx)}"
    r=C.messages.create(model=model,max_tokens=8000,system=SYS,output_config={'effort':'medium'},messages=[{'role':'user','content':msg}])
    t=''.join(b.text for b in r.content if b.type=='text')
    os.makedirs(out,exist_ok=True); open(f'{out}/{book}_p{n:04d}.md','w').write(t)
    return r.usage.input_tokens,r.usage.output_tokens
if __name__=='__main__':
    model,out,spec=sys.argv[1:4]; jobs=[]
    for s in spec.split(';'):
        b,ps=s.split(':'); jobs+=[(model,out,b,int(x)) for x in ps.split(',')]
    with cf.ThreadPoolExecutor(8) as ex: res=list(ex.map(run,jobs))
    i=sum(x[0] for x in res); o=sum(x[1] for x in res); pi,po=PRICE[model]
    print(model,len(jobs),'pages in',i,'out',o,'cost $%.3f'%(i*pi/1e6+o*po/1e6))
