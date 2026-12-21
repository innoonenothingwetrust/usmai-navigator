import sys; sys.path.insert(0,'/home/claude/guide/capture'); sys.argv=sys.argv[:1]+['__none__']
import c_1109 as C
from base import *
S='/tmp/claude-0/-home-claude/e17813b9-0777-5729-9923-c388e58cb9da/scratchpad/'
with sync_playwright() as p:
    b,pg,errs=C.fresh(p,owner=False,w=1300,h=900); pg.evaluate("document.documentElement.dataset.theme='dark'")
    pg.evaluate("document.querySelector('.tmhud').click()"); pg.wait_for_timeout(700)
    print(pg.evaluate("[...document.querySelectorAll('.tmpop select, .tmpop button')].slice(0,8).map(e=>e.tagName+'#'+e.id+'.'+e.className+':'+(e.value||e.textContent).slice(0,20))"))
    sel=pg.evaluate("(()=>{const s=[...document.querySelectorAll('.tmpop select')].find(x=>[...x.options].some(o=>/Team 1|Team One|T1/.test(o.textContent+o.value)));if(!s)return null;const o=[...s.options].find(o=>/Team 1|Team One|T1/.test(o.textContent+o.value));s.value=o.value;s.dispatchEvent(new Event('change',{bubbles:true}));return s.id||s.className})()"); print('team select', sel); pg.wait_for_timeout(900)
    if not pg.query_selector('.tm-colb'): pg.evaluate("document.querySelector('.tmhud').click()"); pg.wait_for_timeout(700)
    print('colb', pg.evaluate("[...document.querySelectorAll('.tm-colb')].map(b=>b.textContent+':'+getComputedStyle(b).color+'/'+getComputedStyle(b,'::before').backgroundColor)"))
    el=pg.query_selector('.tm-cols'); bb=el.bounding_box(); pg.screenshot(path=S+'colb1.png', clip={'x':bb['x']-10,'y':bb['y']-40,'width':520,'height':100})
    pg.click('.tm-colb[data-tm-col=\"blue\"]'); pg.wait_for_timeout(700)
    if not pg.query_selector('.tm-colb'): pg.evaluate("document.querySelector('.tmhud').click()"); pg.wait_for_timeout(700)
    el=pg.query_selector('.tm-cols'); bb=el.bounding_box(); pg.screenshot(path=S+'colb2.png', clip={'x':bb['x']-10,'y':bb['y']-40,'width':520,'height':100})
    print('on:', pg.evaluate("[...document.querySelectorAll('.tm-colb.on')].map(b=>b.textContent+':'+getComputedStyle(b).color+'/'+getComputedStyle(b).backgroundColor+'/'+getComputedStyle(b,'::before').content)"))
    print(errs[:2]); b.close()
from PIL import Image
a=Image.open(S+'colb1.png'); c=Image.open(S+'colb2.png'); im=Image.new('RGB',(a.width,a.height*2+6),'gray'); im.paste(a,(0,0)); im.paste(c,(0,a.height+6)); im.save(S+'colb.png')
