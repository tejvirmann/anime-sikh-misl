#!/usr/bin/env python3
# imgtr.py PDF OUTDIR page,page,... [label]  -- translate pages straight from the page image (for English quotations / bad OCR)
import sys,os,subprocess,base64,glob,shutil,concurrent.futures as cf
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import translate as T
SYS=T.SYS.replace("The input is OCR text and contains errors.","The input is a scan image of one printed page. Read it carefully.").replace("If a word or passage is too garbled to read with confidence","If a word or passage is too hard to read with confidence")+" Where the page prints English (quotations from British documents, footnotes), reproduce that English verbatim and mark it as [English in original: ...]. Ignore the page-footer band about the 400th anniversary of the Akal Takht."
def one(a):
    pdf,out,n,tmp=a
    subprocess.run(['pdftoppm','-f',str(n),'-l',str(n),'-r','170','-png',pdf,f'{tmp}/p{n}'],check=True)
    img=glob.glob(f'{tmp}/p{n}-*.png')[0]; b=base64.b64encode(open(img,'rb').read()).decode()
    r=T.C.messages.create(model='claude-sonnet-5-5',max_tokens=8000,system=SYS,output_config={'effort':'medium'},messages=[{'role':'user','content':[{'type':'image','source':{'type':'base64','media_type':'image/png','data':b}},{'type':'text','text':'Translate this page.'}]}])
    t=''.join(x.text for x in r.content if x.type=='text'); f=f'{out}/p{n:04d}.md'
    os.makedirs(f'{out}/_ocr_version',exist_ok=True)
    if os.path.exists(f) and not os.path.exists(f'{out}/_ocr_version/p{n:04d}.md'): shutil.copy(f,f'{out}/_ocr_version/p{n:04d}.md')
    open(f,'w').write(t); return r.usage.input_tokens,r.usage.output_tokens
if __name__=='__main__':
    pdf,out,ps=sys.argv[1:4]; tmp=f'/tmp/imgtr_{os.getpid()}'; os.makedirs(tmp)
    with cf.ThreadPoolExecutor(4) as ex: res=list(ex.map(one,[(pdf,out,int(x),tmp) for x in ps.split(',')]))
    shutil.rmtree(tmp); i=sum(x for x,_ in res); o=sum(y for _,y in res); print(len(res),'pages in',i,'out',o,'cost $%.3f'%((i*2+o*10)/1e6))
