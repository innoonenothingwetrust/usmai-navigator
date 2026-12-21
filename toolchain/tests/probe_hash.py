import sys
from playwright.sync_api import sync_playwright
def site(v):
    s=open('/home/claude/proj/%s.html'%v,encoding='utf8').read(); p='/home/claude/site/_probe_%s.html'%v
    open(p,'w',encoding='utf8').write('<!doctype html><html><head><meta charset="utf-8"></head><body>\n'+s+'</body></html>'); return 'file://'+p
with sync_playwright() as p:
    b=p.chromium.launch()
    for v in sys.argv[1:]:
        for h in ['#game-E8','#game-D4-P','#case-uc3','#PAE-IA-0008','#g-V.attack','#build','#threats--MW']:
            pg=b.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e))); pg.goto(site(v)); pg.wait_for_timeout(2500)
            pg.evaluate("h=>{location.hash=h}",h); pg.wait_for_timeout(1800)
            act=pg.evaluate("(()=>{const a=[...document.querySelectorAll('[id^=m-]')].find(e=>e.getAttribute('aria-pressed')==='true'||e.classList.contains('on')||e.getAttribute('aria-current')); return (a?a.id:'?')+' | '+(document.querySelector('main h1,main h2,main h3')?.textContent||'').slice(0,50)})()")
            print(v,h,'->',act,errs[:1]); pg.close()
    b.close()
