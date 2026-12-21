"""shot699d.py PREFIX: a laptop-size window (1440 x 900). The four cards of a PAE whose statement has a long word, on white and
on black; and a PAE read in the reading panel, on white and on black.
Run once with NAV_HTML = the v698 page for 'before', once on the test copy."""
import sys,os,json
PRE=sys.argv[1]; PAE=sys.argv[2] if len(sys.argv)>2 else 'PAE-RG-0002'
sys.path.insert(0,'/home/claude/guide/capture'); os.chdir('/home/claude/guide/capture'); sys.argv=sys.argv[:1]+['__none__']
import c_1109 as C
from base import *
FIT="""(sel)=>{const f=document.querySelector(sel+' .flow'); if(!f) return null; const cols=getComputedStyle(f).gridTemplateColumns.split(' ').length; let w=0, out=[];
  for(const e of f.querySelectorAll(':scope > .el')){ const r=e.getBoundingClientRect(); w=Math.round(r.width); const t=document.createTreeWalker(e,NodeFilter.SHOW_TEXT); let n;
    while(n=t.nextNode()){ if(!n.nodeValue.trim()) continue; const g=document.createRange(); g.selectNodeContents(n); for(const q of g.getClientRects()){ if(q.width<1) continue; if(q.right>r.right+0.5||q.left<r.left-0.5||q.bottom>r.bottom+0.5){ out.push(n.nodeValue.trim().slice(0,30)); break; } } } }
  return {cols, w, out}}"""
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1440,'height':900}, device_scale_factor=1.5)
    pg.add_init_script(MOCK); pg.add_init_script(C.OWNER); pg.route("**fonts.g**", lambda r: r.abort()); errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)[:160]))
    pg.goto('file://'+NAV, wait_until='commit', timeout=60000); pg.wait_for_timeout(3500); pg.evaluate("try{localStorage.clear()}catch(e){}")
    def theme(t):
        pg.evaluate("(t)=>{try{localStorage.setItem('usm-pae-explorer-theme',t)}catch(e){}}",t); pg.reload(wait_until='commit'); pg.wait_for_timeout(3300); assert pg.evaluate("document.documentElement.dataset.theme")==t
    print('build', pg.evaluate("(document.documentElement.innerHTML.match(/build (v\\d+)/)||[])[1]"))
    for t,n1,n2 in (('light','_12_pae_1440_white.png','_14_reading_panel_white.png'),('dark','_13_pae_1440_black.png','_15_reading_panel_black.png')):
        theme(t); pg.evaluate("(h)=>{location.hash=h}",'#'+PAE); pg.wait_for_timeout(1800)
        # the row of cards, with a little of what is above it
        pg.evaluate("document.querySelector('#detail .xmain .flow').scrollIntoView({block:'center'})"); pg.wait_for_timeout(500); pg.mouse.move(5,895); pg.wait_for_timeout(200)
        print(t,'PAE page',PAE,pg.evaluate(FIT,'#detail .xmain'))
        r=pg.evaluate("(()=>{const f=document.querySelector('#detail .xmain .flow').getBoundingClientRect(), m=document.querySelector('#detail .xmain').getBoundingClientRect(), x=document.getElementById('xcard').getBoundingClientRect(); const y=Math.max(0,f.top-70); return [m.x-10, y, Math.min(x.right+10,innerWidth)-(m.x-10), Math.min(f.bottom+24,innerHeight)-y]})()")
        pg.screenshot(path=PRE+n1,clip={'x':r[0],'y':r[1],'width':r[2],'height':r[3]})
        # another PAE read in the reading panel
        pg.evaluate("scrollTo(0,0); document.querySelectorAll('main, #detail').forEach(e=>e.scrollTop=0)"); pg.wait_for_timeout(300)
        k=pg.evaluate("([...document.querySelectorAll('#xcard [data-gk]')].map(e=>e.dataset.gk).find(k=>k.startsWith('P:')))||''")
        if not k: print(t,'no PAE item in the reading panel of',PAE); continue
        pg.evaluate("(k)=>document.querySelector('#xcard [data-gk=\"'+k+'\"]').click()",k); pg.wait_for_timeout(1200); pg.evaluate("document.getElementById('xcard').scrollTop=0"); pg.mouse.move(5,895); pg.wait_for_timeout(200)
        print(t,'reading panel',k,pg.evaluate(FIT,'#xcard'))
        r=pg.evaluate("(()=>{const d=document.getElementById('xcard').getBoundingClientRect(), f=document.querySelector('#xcard .flow').getBoundingClientRect(); const y=Math.max(0,d.y); return [d.x, y, Math.min(d.right,innerWidth)-d.x, Math.min(f.bottom+110, d.bottom, innerHeight)-y]})()")
        pg.screenshot(path=PRE+n2,clip={'x':r[0],'y':r[1],'width':r[2],'height':r[3]})
    print('page errors', errs); b.close()
