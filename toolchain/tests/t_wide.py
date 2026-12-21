"""t_wide.py (19 Nov 2026): the page exactly as served (site/index_live.html = the live index.html with the service's own wrapper), at five window widths, nine modes, English and Japanese, light and dark:
page errors, console errors, a page wider than its window, an empty main, the header on more than one row, controls of the header hidden behind another element."""
import sys, json
from playwright.sync_api import sync_playwright
NAV='file:///home/claude/site/index_live.html'
MODES=['m-work','m-chains','m-threats','m-graph','m-build','m-theory','m-manual','m-cases','m-games']
R={'err':[], 'wide':[], 'empty':[], 'hdr':{}, 'hidden':[]}; n=0
with sync_playwright() as p:
    b=p.chromium.launch()
    for w,h in [(1920,1080),(1440,900),(1280,800),(1024,768),(820,900),(600,900)]:
        for lang in ('en','ja'):
            for dark in (False,True):
                if dark and w not in (1440,820): continue
                cx=b.new_context(viewport={'width':w,'height':h}); pg=cx.new_page(); errs=[]
                pg.on('pageerror',lambda e:errs.append('page: '+str(e)[:140])); pg.on('console',lambda m: errs.append('console: '+m.text[:140]) if m.type=='error' and 'net::ERR' not in m.text and 'fonts.g' not in m.text and 'Failed to load resource' not in m.text else None)
                pg.route("**fonts.g**",lambda r:r.abort()); pg.goto(NAV,wait_until='commit'); pg.wait_for_timeout(3000)
                if lang=='ja': pg.evaluate("document.getElementById('langbtn').click()"); pg.wait_for_timeout(1300)
                if dark: pg.evaluate("(document.getElementById('themebtn')||document.querySelector('[data-theme-toggle],#darkbtn,#theme'))?.click()"); pg.wait_for_timeout(400)
                for m in MODES:
                    key=(w,lang,'dark' if dark else 'light',m); n+=1
                    try: pg.evaluate("i=>document.getElementById(i).click()",m)
                    except Exception as e: R['err'].append((key,'click '+str(e)[:80])); continue
                    pg.wait_for_timeout(1100)
                    d=pg.evaluate("""()=>{const de=document.documentElement, hd=document.querySelector('header'), mn=document.querySelector('main'); const hb=hd?hd.getBoundingClientRect():{height:0};
                      const hid=[]; if(hd) hd.querySelectorAll('button,a,select,input').forEach(e=>{const r=e.getBoundingClientRect(); if(!r.width||!r.height) return; const x=r.left+r.width/2,y=r.top+r.height/2; if(x<0||x>innerWidth||y<0||y>innerHeight){hid.push((e.id||e.textContent.trim().slice(0,14))+' off-screen'); return;} const t=document.elementFromPoint(x,y); if(t&&!e.contains(t)&&!t.contains(e)&&!(t.closest('header'))) hid.push((e.id||e.textContent.trim().slice(0,14))+' under '+(t.id||t.className||t.tagName).toString().slice(0,20)); });
                      return {sw:de.scrollWidth, iw:innerWidth, hh:Math.round(hb.height), ml:mn?mn.innerText.trim().length:0, hid, dark:document.documentElement.getAttribute('data-theme')||document.body.className}}""")
                    if errs: R['err'].append((key,errs[:2])); errs.clear()
                    if d['sw']>d['iw']+2: R['wide'].append((key,d['sw']))
                    if d['ml']<40 and m not in ('m-theory','m-manual'): R['empty'].append((key,d['ml']))
                    R['hdr'].setdefault((w,lang),set()).add(d['hh'])
                    if d['hid']: R['hidden'].append((key,d['hid'][:4]))
                cx.close()
    b.close()
print('views checked',n); print('errors',len(R['err']),R['err'][:6]); print('wider than window',len(R['wide']),R['wide'][:12]); print('empty main',len(R['empty']),R['empty'][:6])
print('header heights',{k:sorted(v) for k,v in R['hdr'].items()}); print('header controls hidden',len(R['hidden'])); 
import collections; c=collections.Counter((k[0],tuple(v)) for k,v in R['hidden']); [print('  ',k,n) for k,n in c.most_common(14)]
