import sys; sys.path.insert(0,'/home/claude/guide/capture'); sys.argv=sys.argv[:1]+['__none__']
import c_1109 as C
from base import *
from PIL import Image
S='/tmp/claude-0/-home-claude/e17813b9-0777-5729-9923-c388e58cb9da/scratchpad/'
with sync_playwright() as p:
    b,pg,errs=C.fresh(p,owner=True,w=1500,h=950)
    for th in ('light','dark'):
        D="document.documentElement.dataset.theme='%s'"%th; pg.evaluate(D)
        pg.evaluate("document.getElementById('m-threats').click()"); pg.wait_for_timeout(1300); pg.evaluate(D); pg.evaluate("document.querySelectorAll('.ann,.ann-layer,[data-ann]').forEach(e=>e.remove())")
        el=pg.query_selector('table.map'); el.scroll_into_view_if_needed(); pg.wait_for_timeout(300); pg.screenshot(path=S+f'heat_{th}.png')
        pg.evaluate("location.hash='#g-V:attack'"); pg.wait_for_timeout(300)
        pg.evaluate("(()=>{const b=[...document.querySelectorAll('button')].find(x=>/ATT&CK coverage matrix/.test(x.textContent)); if(b) b.click()})()"); pg.wait_for_timeout(1500); pg.evaluate(D)
        print(th,'mx cells',pg.evaluate("document.querySelectorAll('.mx-c').length")); pg.screenshot(path=S+f'cov_{th}.png')
    print(errs[:2]); b.close()
ims=[Image.open(S+f).crop((640,200,2250,1000)) for f in ('heat_light.png','heat_dark.png','cov_light.png','cov_dark.png')]
w,h=ims[0].size; c=Image.new('RGB',(w*2+12,h*2+12),'gray')
for i,im in enumerate(ims): c.paste(im,((i%2)*(w+12),(i//2)*(h+12)))
c=c.resize((c.width//2,c.height//2)); c.save(S+'heat_all.png'); print(c.size)
