"""shot701b.py PREFIX: the pictures of the second part of v701 (Jacques, 4 Dec 2026 20:14: "do it"), in a laptop-size window (1440 x 900).
   Run once with NAV_HTML = the v700 page for 'before', once on the test copy.
   _1 the project with nothing drawn, English          _2 the same in Japanese                       _3 Japanese: the Training list (the headings of Day 2 and Day 3)
   _4 Japanese, Build: the message after a link         _5 Japanese, Build, Check: the Evidence line   _6 Japanese: a PAE page (Subject, assessment items)
   _7 Japanese: the Work period with an example project open (the path)"""
import sys,os,json,re
PRE=sys.argv[1]
sys.path.insert(0,'/home/claude/guide/capture'); os.chdir('/home/claude/guide/capture'); sys.argv=sys.argv[:1]+['__none__']
import c_1109 as C
from base import *
EMPTY={"nodes":[],"edges":[],"seq":1,"title":"","frozen":False,"vb":None}
PAIR={"nodes":[{"id":1,"t":"VA","label":"Order application","x":420,"y":330},{"id":2,"t":"TV","label":"Order tampering","x":760,"y":330}],"edges":[],"seq":10,"title":"","frozen":False,"vb":None}
EXB=json.load(open('/home/claude/tests/snap_build_example.json')); EXB={k:EXB[k] for k in ('nodes','edges','seq','title','frozen','vb') if k in EXB}
def openp(pg): pg.click('#m-work'); pg.wait_for_timeout(500); pg.evaluate("document.querySelector('[data-wb-act=\"project\"]').click()"); pg.wait_for_timeout(1100)
def load(pg,m,lang='en',key='usm-work',ltab='issues'):
    pg.evaluate("([k,m,l,t])=>{localStorage.setItem(k,JSON.stringify(m)); localStorage.removeItem('usm-work-ex'); localStorage.setItem('usm-chk-open','0'); localStorage.setItem('usm-iss','1'); localStorage.setItem('usm-bd-ltab',t); localStorage.setItem('usm-bd-left','open'); localStorage.setItem('usm-lang',l); localStorage.setItem('usm-pae-explorer-theme','light')}",[key,m,lang,ltab]); C.reload(pg)
    if key=='usm-work': openp(pg)
    else: pg.evaluate("document.getElementById('m-build').click()"); pg.wait_for_timeout(1300)
def shot(pg,name,clip=None): pg.mouse.move(700,895); pg.wait_for_timeout(250); pg.screenshot(path=PRE+name,**({'clip':dict(x=clip[0],y=clip[1],width=clip[2],height=clip[3])} if clip else {})); print('  ',name)
def top(pg): pg.evaluate("scrollTo(0,0); document.querySelectorAll('main,#detail,aside').forEach(e=>e.scrollTop=0)"); pg.wait_for_timeout(250)
def brief_off(pg): pg.evaluate("(()=>{const h=[...document.querySelectorAll('button')].find(b=>/Hide brief|概要を隠す/.test(b.textContent)); if(h) h.click()})()"); pg.wait_for_timeout(400)
tab=lambda pg: pg.evaluate("(document.querySelector('[data-bd-ltab=\"issues\"]')||{}).textContent||''")
with sync_playwright() as p:
    b,pg,errs=C.fresh(p,owner=True,w=1440,h=900)
    print('build', pg.evaluate("(document.documentElement.innerHTML.match(/build (v\\d+)/)||[])[1]"))
    load(pg,EMPTY); top(pg); print(' 1', repr(tab(pg)), pg.evaluate("[...document.querySelectorAll('#bdissl .gm-note')].map(e=>e.textContent)")); shot(pg,'_1_empty_project_en.png')
    load(pg,EMPTY,lang='ja'); top(pg); print(' 2', repr(tab(pg)), pg.evaluate("[...document.querySelectorAll('#bdissl .gm-note')].map(e=>e.textContent)")); shot(pg,'_2_empty_project_ja.png')
    pg.evaluate("localStorage.setItem('usm-lang','ja')"); C.reload(pg); pg.evaluate("location.hash='#game-E1'"); pg.wait_for_timeout(1500); top(pg); print(' 3', re.findall(r'[123]日目 · [^\n]{0,22}', pg.inner_text('body'))[:3]); shot(pg,'_3_training_list_ja.png')
    # Build, Japanese: link two icons from the panel ("Link to another icon on the canvas")
    load(pg,PAIR,lang='ja',key='usm-build',ltab='icons'); top(pg)
    bx=pg.evaluate("(()=>{const g=document.querySelector('g.bd-n[data-bd-n=\"2\"]'); if(!g) return null; const r=g.getBoundingClientRect(); return [r.x+r.width/2,r.y+r.height/2]})()")
    if bx:
        pg.mouse.click(bx[0],bx[1]); pg.wait_for_timeout(600)
        ok=pg.evaluate("(()=>{const s=document.getElementById('bd-linkto'); if(!s) return 'no chooser'; const o=[...s.options].find(o=>o.value==='1'); if(!o) return 'no option'; s.value='1'; s.dispatchEvent(new Event('change',{bubbles:true})); return 'chosen'})()"); pg.wait_for_timeout(500)
        ap=pg.evaluate("(()=>{const b=document.querySelector('[data-bd-linkapply]'); if(!b) return null; const t=b.textContent.trim(); b.click(); return t})()"); pg.wait_for_timeout(500)
        print(' 4', ok, '|', ap, '|', pg.evaluate("(document.getElementById('bd-toast')||{textContent:''}).textContent")); shot(pg,'_4_build_link_message_ja.png')
    else: print(' 4 no icon found')
    load(pg,EXB,lang='ja',key='usm-build',ltab='icons'); pg.evaluate("document.getElementById('bd-chkpill')?.click()"); pg.wait_for_timeout(900)
    pg.evaluate("(()=>{const e=document.querySelector('.bd-evs'); if(e) e.scrollIntoView({block:'center'})})()"); pg.wait_for_timeout(400); print(' 5', pg.evaluate("(document.querySelector('.bd-evs')||{textContent:''}).textContent")); shot(pg,'_5_build_check_evidence_ja.png')
    pg.evaluate("localStorage.setItem('usm-lang','ja')"); C.reload(pg); pg.evaluate("location.hash='#PAE-IA-0008'"); pg.wait_for_timeout(1700)
    f=pg.evaluate("(()=>{const e=[...document.querySelectorAll('#detail p, #detail div, main p')].find(e=>/^(Subject:|主題：)/.test(e.textContent.trim())); if(!e) return null; e.scrollIntoView({block:'center'}); return [e.textContent.trim().slice(0,80), (e.nextElementSibling||{textContent:''}).textContent.trim().slice(0,60)]})()"); pg.wait_for_timeout(400); print(' 6', f); shot(pg,'_6_pae_page_ja.png')
    # the Work period with an example project open, Japanese: the path
    load(pg,EMPTY,lang='ja'); r=pg.evaluate("(()=>{const s=document.querySelector('[data-wkx=\"pick\"]'); if(!s) return 'no chooser'; const o=[...s.options].find(o=>/bank/i.test(o.value)); if(!o) return 'no bank: '+[...s.options].map(o=>o.value).join(','); s.value=o.value; s.dispatchEvent(new Event('change',{bubbles:true})); return o.value})()"); pg.wait_for_timeout(1600); top(pg)
    print(' 7', r, '|', pg.evaluate("(()=>{const e=document.querySelector('nav.crumbs, .crumbs, #crumbs'); return e?e.textContent.replace(/\\s+/g,' ').trim():''})()"), '|', pg.evaluate("(document.getElementById('bd-toast')||{textContent:''}).textContent")); shot(pg,'_7_example_project_path_ja.png')
    print('page errors', errs[:3]); b.close()
