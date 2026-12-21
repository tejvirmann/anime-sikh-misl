import sqlite3,os,re,json
D=os.path.dirname(os.path.abspath(__file__))
def _meta(src):
    p=f'{D}/../text/{src}/_meta.json'
    try: return json.load(open(p))
    except: return {}
def search(q,n=5,src=None):
    c=sqlite3.connect(f'{D}/search.db')
    sql="select src,loc,kind,snippet(docs,3,'[',']','…',20) from docs where docs match ?"+(" and src like ?" if src else "")+" order by rank limit ?"
    return c.execute(sql,(q,)+((f'%{src}%',) if src else ())+(n,)).fetchall()
def cite(src,loc):
    """Return 'Book, pdf p.N' or 'Video part, hh:mm:ss'."""
    t=re.sub(r'-+',' ',src).title()[:70]
    return f'{t}, {loc}'

def get_page(src,loc):
    """Full text of one search hit (src and loc as returned by search())."""
    c=sqlite3.connect(f'{D}/search.db')
    r=c.execute("select text from docs where src=? and loc=?",(src,loc)).fetchone()
    return r[0] if r else None
