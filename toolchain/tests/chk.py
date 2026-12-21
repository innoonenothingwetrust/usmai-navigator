import sys; sys.path.insert(0,'/home/claude/guide/capture'); sys.argv=sys.argv[:1]+['__none__']
import c_1109 as C
from base import *
with sync_playwright() as p:
    b,pg,errs=C.fresh(p,owner=True,w=1024,h=700)
    print(errs[:3]); print(pg.evaluate("[!!document.querySelector('.hdr-wrap'), !!document.querySelector('header'), document.querySelector('header')&&document.querySelector('header').className, document.body.children.length]")); b.close()
