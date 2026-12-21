import sys
from playwright.sync_api import sync_playwright
NAV='file:///home/claude/site/index.html'
H=['#game-'+g for g in 'E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 E11 D4-P X1 X2 X3 X4'.split()]+['#game-E8?preset=slide','#game-E11?pae=PAE-FP-0014','#build','#g-V.attack','#g-V.flow','#PAE-IA-0008','#threats--MW','#threats-TR-IN','#case-uc8','#case-uc8-3']
with sync_playwright() as p:
    b=p.chromium.launch(); bad=[]
    for h in H:
        for rel in (False,True):
            cx=b.new_context(); pg=cx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)[:90])); pg.goto(NAV+h); pg.wait_for_timeout(2300)
            if rel: pg.reload(); pg.wait_for_timeout(2300)
            t=pg.evaluate("(document.querySelector('main')||{innerText:''}).innerText.length")
            if errs or t<60: bad.append((h,'reload' if rel else 'fresh',errs[:1],t))
            cx.close()
    print('BAD',bad); print('SUMMARY',len(H)*2-len(bad),'of',len(H)*2); b.close()
