#!/usr/bin/env python3
# batch.py submit | batch.py collect   (Sonnet 5.5 batch translation of both Gian Singh books)
import sys,os,glob,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import translate as T
from anthropic.types.message_create_params import MessageCreateParamsNonStreaming
from anthropic.types.messages.batch_create_params import Request
M='claude-sonnet-5-5'; ID='batch_id.txt'
def books(): return {'shamsher':len(glob.glob(glob.glob(f'{T.R}/text/shamsher*')[0]+'/p*.md')),'raj-khalsa':len(glob.glob(glob.glob(f'{T.R}/text/raj-khalsa*')[0]+'/p*.md'))}
if sys.argv[1]=='submit':
    reqs=[]
    for b,n in books().items():
        for k in range(1,n+1):
            pv,cur,nx=T.page(b,k)
            if len(cur)<40 or os.path.exists(f'{b}/p{k:04d}.md'): continue
            msg=f"CONTEXT (end of previous page, do not translate):\n{chr(10).join(pv)}\n\nPAGE TO TRANSLATE:\n{cur}\n\nCONTEXT (start of next page, do not translate):\n{chr(10).join(nx)}"
            reqs.append(Request(custom_id=f'{b}_p{k:04d}',params=MessageCreateParamsNonStreaming(model=M,max_tokens=8000,system=T.SYS,output_config={'effort':'medium'},messages=[{'role':'user','content':msg}])))
    b=T.C.messages.batches.create(requests=reqs); open(ID,'w').write(b.id); print('submitted',len(reqs),b.id)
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
