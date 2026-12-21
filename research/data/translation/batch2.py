#!/usr/bin/env python3
# batch2.py submit | collect  -- Raj Khalsa Part II (states) and Shamsher Khalsa Part I (Banda); Sonnet 5.5 batch
import sys,os,re
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import translate as T
from anthropic.types.message_create_params import MessageCreateParamsNonStreaming
from anthropic.types.messages.batch_create_params import Request
M='claude-sonnet-5-5'; ID='batch_id2.txt'
B={'raj-khalsa-2-states':'raj-khalsa-rise-of-the-sikh-states-of-patiala-nabha-jind-faridkot-kapurthala-giani-gian-singh_pa','shamsher-1-banda':'shamsher-khalsa-baba-banda-singh-bahadurs-achievements-giani-gian-singh_pa'}
def isbad(l):
    a=sum(c.isascii() and not c.isspace() for c in l); n=len([c for c in l if not c.isspace()])
    return len(l.split())<=100 and n>15 and a/n>0.5
def pg(d,k,raw=False):
    f=f'{T.R}/text/{d}/p{k:04d}.md'
    if not os.path.exists(f): return ''
    t=re.sub(r'<!--.*?-->\n?','',open(f).read()).strip()
    if raw: return t
    L=t.splitlines(); rest=set(w for l in L if len(l.split())<=100 for w in l.split()); out=[]
    for l in L:   # lessons from batch 1: drop giant duplicate lines (OCR union artifact) when the rest of the page already has them
        w=l.split()
        if len(w)>100 and sum(x in rest for x in w)/len(w)>=0.8: continue
        out.append(l)
    return '\n'.join(out)
def needs_image(d,k): return sum(isbad(l) for l in pg(d,k,True).splitlines())>=2
if sys.argv[1]=='submit':
    reqs=[]; img={}
    for key,d in B.items():
        n=len([x for x in os.listdir(f'{T.R}/text/{d}') if x.startswith('p')])
        for k in range(1,n+1):
            cur=pg(d,k)
            if len(cur)<40 or cur=='stub': continue
            if needs_image(d,k): img.setdefault(key,[]).append(k); continue   # English quotations / bad OCR -> translate from page image instead
            msg=f"CONTEXT (end of previous page, do not translate):\n{chr(10).join(pg(d,k-1).splitlines()[-3:])}\n\nPAGE TO TRANSLATE:\n{cur}\n\nCONTEXT (start of next page, do not translate):\n{chr(10).join(pg(d,k+1).splitlines()[:3])}"
            reqs.append(Request(custom_id=f'{key}_p{k:04d}',params=MessageCreateParamsNonStreaming(model=M,max_tokens=8000,system=T.SYS,output_config={'effort':'medium'},messages=[{'role':'user','content':msg}])))
    b=T.C.messages.batches.create(requests=reqs); open(ID,'w').write(b.id); print('submitted',len(reqs),b.id,'image pages',img,flush=True)
    import subprocess,glob
    for key,ps in img.items():
        pdf=glob.glob(f'{T.R}/raw/{B[key]}/*.pdf')[0]; subprocess.run([sys.executable,'imgtr.py',pdf,key,','.join(map(str,ps))])
else:
    b=T.C.messages.batches.retrieve(open(ID).read().strip()); print(b.processing_status,b.request_counts)
    if b.processing_status=='ended':
        i=o=0
        for r in T.C.messages.batches.results(b.id):
            bk,p=r.custom_id.rsplit('_p',1)
            if r.result.type!='succeeded': print('FAIL',r.custom_id,r.result.type); continue
            m=r.result.message; i+=m.usage.input_tokens; o+=m.usage.output_tokens
            os.makedirs(bk,exist_ok=True); open(f'{bk}/p{p}.md','w').write(''.join(x.text for x in m.content if x.type=='text'))
        print('cost $%.2f'%((i*2+o*10)/2e6))
