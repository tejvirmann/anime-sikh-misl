#!/usr/bin/env python3
# usage: python3 index/search.py "tara singh" [-n 10] [--src substring]
import sys,sqlite3,os
a=sys.argv[1:]; n=10; src=None
if '-n' in a: i=a.index('-n'); n=int(a[i+1]); del a[i:i+2]
if '--src' in a: i=a.index('--src'); src=a[i+1]; del a[i:i+2]
q=' '.join(a); c=sqlite3.connect(os.path.join(os.path.dirname(__file__),'search.db'))
sql="select src,loc,kind,snippet(docs,3,'[',']','…',24) from docs where docs match ?"+(" and src like ?" if src else "")+" order by rank limit ?"
for r in c.execute(sql,(q,)+((f'%{src}%',) if src else ())+(n,)): print(f'{r[0][:38]} | {r[1]} | {r[3]}')
