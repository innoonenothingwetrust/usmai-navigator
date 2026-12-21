"""probe_cards.py OUTDIR: the four cards of a PAE in the five places that show them (PAE page, reading panel beside a PAE page,
Graph page of a PAE, Step card of a route, Details panel of the Network picture), on black and on white, in windows of 1440x900 and
1900x1500: for each card its width and whether any lettering runs out of the card. Pictures of every place."""
import sys,os,json
OUT=sys.argv[1]; os.makedirs(OUT,exist_ok=True)
sys.path.insert(0,'/home/claude/guide/capture'); os.chdir('/home/claude/guide/capture'); sys.argv=sys.argv[:1]+['__none__']
import c_1109 as C
from base import *
# for each card: width, columns, and the lettering that runs past the card's own box (text rectangles against the card's rectangle)
LOOK="""(sel)=>{const f=document.querySelector(sel+' .flow'); if(!f) return null; const cols=getComputedStyle(f).gridTemplateColumns.split(' ').length;
  const cards=[...f.querySelectorAll(':scope > .el')].map(e=>{const r=e.getBoundingClientRect(); let out=[]; const w=document.createTreeWalker(e,NodeFilter.SHOW_TEXT); let n;
    while(n=w.nextNode()){ if(!n.nodeValue.trim()) continue; const rg=document.createRange(); rg.selectNodeContents(n); for(const q of rg.getClientRects()){ if(q.width<1) continue; if(q.right>r.right+0.5||q.left<r.left-0.5||q.bottom>r.bottom+0.5) { out.push(n.nodeValue.trim().slice(0,24)); break; } } }
    const v=getComputedStyle(e.querySelector('.val')); return {k:e.className.split(' ').pop(), w:Math.round(r.width), h:Math.round(r.height), val:v.fontSize, bw:getComputedStyle(e).borderTopWidth, out}});
  return {cols, cards}}"""
BOX="""([sel,extra])=>{const d=document.querySelector(sel).getBoundingClientRect(), f=document.querySelector(sel+' .flow').getBoundingClientRect(); const x=Math.max(0,d.x), y=Math.max(0,d.y); return [x, y, Math.min(d.right,innerWidth)-x, Math.min(f.bottom+extra, d.bottom, innerHeight)-y]}"""
BAD=[]
def run(p,W,H,TH):
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':W,'height':H}, device_scale_factor=1.5)
    pg.add_init_script(MOCK); pg.add_init_script(C.OWNER); pg.route("**fonts.g**", lambda r: r.abort()); errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)[:160]))
    pg.goto('file://'+NAV, wait_until='commit', timeout=60000); pg.wait_for_timeout(3500); pg.evaluate("try{localStorage.clear()}catch(e){}")
    pg.evaluate("(t)=>{try{localStorage.setItem('usm-pae-explorer-theme',t)}catch(e){}}",TH); pg.reload(wait_until='commit'); pg.wait_for_timeout(3300)
    tag=f'{W}x{H} {TH}'; build=pg.evaluate("(document.documentElement.innerHTML.match(/build (v\\d+)/)||[])[1]")
    def rec(place,sel,extra=20,shot=True):
        r=pg.evaluate(LOOK,sel)
        if not r: print(tag,place,'NOT REACHED'); BAD.append((tag,place,'not reached')); return
        outs=[(c['k'],c['out']) for c in r['cards'] if c['out']]
        print(f"{build} {tag:16s} {place:15s} columns {r['cols']}  widths {[c['w'] for c in r['cards']]}  statement {r['cards'][0]['val']}  border {r['cards'][0]['bw']}  lettering out of its card: {outs or 'none'}")
        if outs: BAD.append((tag,place,outs))
        if shot:
            q=pg.evaluate(BOX,[sel,extra]); pg.mouse.move(5,H-5); pg.wait_for_timeout(150)
            if q[2]>10 and q[3]>10: pg.screenshot(path=os.path.join(OUT,f"{build}_{W}_{TH}_{place.replace(' ','_')}.png"),clip={'x':q[0],'y':q[1],'width':q[2],'height':q[3]})
    top=lambda: (pg.evaluate("scrollTo(0,0); document.querySelectorAll('main, #detail').forEach(e=>e.scrollTop=0)"), pg.wait_for_timeout(300))
    # 1. the PAE page
    pg.evaluate("location.hash='#PAE-CA-0105'"); pg.wait_for_timeout(1800); top(); rec('PAE page','#detail',20)
    # 2. the reading panel beside it, with another PAE read in it
    ks=pg.evaluate("[...document.querySelectorAll('#xcard [data-gk]')].map(e=>e.dataset.gk).filter(k=>k.startsWith('P:'))")
    if ks:
        pg.evaluate("(k)=>document.querySelector('#xcard [data-gk=\"'+k+'\"]').click()", ks[0]); pg.wait_for_timeout(1200); pg.evaluate("document.getElementById('xcard').scrollTop=0"); rec('reading panel','#xcard',160)
        pg.evaluate("document.querySelector('#xcard [data-x=\"root\"]')?.click()"); pg.wait_for_timeout(500)
    else: print(tag,'reading panel: no PAE item'); BAD.append((tag,'reading panel','no item'))
    # 3. the Graph's page of the PAE
    pg.evaluate("document.querySelector('#detail [data-ggo]').click()"); pg.wait_for_timeout(1800); top(); rec('Graph page','#detail',24)
    # 4. the Step card of a route
    pg.fill('#gto','payment'); pg.wait_for_timeout(700); pg.evaluate("document.querySelector('#gsug [data-gi]').dispatchEvent(new MouseEvent('mousedown',{bubbles:true,cancelable:true}))"); pg.wait_for_timeout(1800)
    pg.evaluate("[...document.querySelectorAll('.rnode')].find(e=>e.dataset.rtk.startsWith('P:')).click()"); pg.wait_for_timeout(900)
    pg.evaluate("document.querySelector('.rtwrap').scrollIntoView({block:'start'})"); pg.wait_for_timeout(500); pg.evaluate("document.getElementById('rtcard').scrollTop=0"); pg.wait_for_timeout(200); rec('Step card','#rtcard',20)
    # 5. the Details panel of the Network picture
    pg.evaluate("scrollTo(0,0)"); pg.evaluate("document.querySelector('#detail .gacts [data-gk^=\"P:\"]').click()"); pg.wait_for_timeout(1800)
    pg.evaluate("document.querySelector('[data-gview=\"net\"]').click()"); pg.wait_for_timeout(2800)
    pg.evaluate("(document.querySelector('#nwsvg g.nwn.ctr')||document.querySelector('#nwsvg g.nwn')).focus()"); pg.keyboard.press('Enter'); pg.wait_for_timeout(900)
    pg.evaluate("document.querySelector('[data-nwa=\"peek\"]').click()"); pg.wait_for_timeout(900); rec('Details panel','#peek',20)
    if errs: print(tag,'page errors',errs[:3]); BAD.append((tag,'page errors',errs[:2]))
    b.close()
with sync_playwright() as p:
    for W,H in ((1440,900),(1900,1500)):
        for TH in ('dark','light'): run(p,W,H,TH)
print('\nPLACES WITH A FAULT:',len(BAD))
for x in BAD: print('  ',x)
