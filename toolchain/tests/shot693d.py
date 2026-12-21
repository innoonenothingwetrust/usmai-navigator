import sys; sys.path.insert(0,'/home/claude/tests')
from seats import *
OUT='/tmp/claude-0/-home-claude/e17813b9-0777-5729-9923-c388e58cb9da/scratchpad/'
CSS='.gly [style*="--blue-i"][style*="--ic-h"]{fill:#fff!important}'
with sync_playwright() as p:
    R=Room(p); pg=R.seat('trainer',owner=True,uid='u_owner',w=1500,h=1000)
    pg.evaluate("document.documentElement.setAttribute('data-theme','dark')")
    for tag in ('now','white'):
        if tag=='white': pg.add_style_tag(content=CSS)
        pg.evaluate("document.getElementById('m-work').click()"); pg.wait_for_timeout(900)
        pg.evaluate("document.querySelector('[data-wb-src=\"ctl\"]').click()"); pg.wait_for_timeout(500)
        pg.screenshot(path=OUT+f'd_wb_{tag}.png',clip={'x':1010,'y':150,'width':440,'height':520})
        pg.evaluate("document.getElementById('m-chains').click()"); pg.wait_for_timeout(900)
        pg.evaluate("(()=>{const c=document.querySelector('#chains .chip'); c&&c.click()})()"); pg.wait_for_timeout(700)
        pg.screenshot(path=OUT+f'd_ex_{tag}.png',clip={'x':0,'y':60,'width':400,'height':520})
        print(tag, pg.evaluate("document.querySelectorAll('.gly [style*=\"--blue-i\"][style*=\"--ic-h\"]').length"))
    R.close()
from PIL import Image
ims=[Image.open(OUT+f) for f in ('d_wb_now.png','d_wb_white.png','d_ex_now.png','d_ex_white.png')]
W=sum(i.width for i in ims)+30; o=Image.new('RGB',(W,520),(120,120,120)); x=0
for i in ims: o.paste(i,(x,0)); x+=i.width+10
o.save('/mnt/user-data/outputs/v693/TRIAL_blue_hollow_icons_white_inside.png')
