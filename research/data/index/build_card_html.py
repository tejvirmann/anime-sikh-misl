#!/usr/bin/env python3
"""Standalone card pages findings/cards/S-xxxx.html in the same readable format as the explorer."""
import glob,os,re,sys
from urllib.parse import quote
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import cardfmt
CSS='''<meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><style>:root{--bg:#fafaf7;--fg:#1d1d1b;--m:#6b6b66;--c:#fff;--l:#dedcd3;--a:#a8501c}@media(prefers-color-scheme:dark){:root{--bg:#161614;--fg:#ecebe5;--m:#9a998f;--c:#1f1f1c;--l:#34332e;--a:#e08a52}}
body{margin:0;background:var(--bg);color:var(--fg);font:16px/1.6 system-ui}main{max-width:860px;margin:0 auto;padding:18px 20px 60px}h1{font-size:1.5em;line-height:1.25}a{color:var(--a)}.m{color:var(--m)}'''+cardfmt.CSS+'</style>'
n=0
for p in sorted(glob.glob('findings/cards/S-*.md')):
    t,h=cardfmt.render(open(p).read())
    h=re.sub(r'href="#" data-go="(S-\d+)"',r'href="\1.html"',h)
    h=re.sub(r'href="#" data-vp="([^"]*)"',lambda m:'href="../explore.html#who='+quote(m.group(1))+'"',h)
    open(p[:-3]+'.html','w').write(f'<!doctype html><title>{t}</title>{CSS}<main><div><a href="../explore.html">Back to the explorer</a></div><h1>{t}</h1><div class=cardbody>{h}</div></main>')
    n+=1
print(n)
