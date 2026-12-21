"""shot700.py PREFIX: the pictures of v700 (Jacques, 4 Dec 2026: Issues · 0 while Check · Day 1 · 6 of 8). A laptop-size window (1440 x 900).
His case: three Value Assets with no component, a person on each. Run once with NAV_HTML = the v699 page for 'before', once on the test copy.
   _1 the project as on his screenshot (white)          _2 the first line of the list opened            _3 the three components of the first asset added
   _4 after "Move the control to the components"        _5 the three assets done                        _6 his case on black
   _7 his case in Japanese                              _8 the same model in free Build (the Build menu)"""
import sys,os,json,re
PRE=sys.argv[1]
sys.path.insert(0,'/home/claude/guide/capture'); os.chdir('/home/claude/guide/capture'); sys.argv=sys.argv[:1]+['__none__']
import c_1109 as C
from base import *
src=open('/home/claude/tests/t_k700.py',encoding='utf8').read(); exec(src[src.index('def mk('):src.index('# ---- a complete model')])
def openp(pg): pg.click('#m-work'); pg.wait_for_timeout(500); pg.evaluate("document.querySelector('[data-wb-act=\"project\"]').click()"); pg.wait_for_timeout(1100)
def load(pg,m,lang='en',theme='light',key='usm-work'):
    pg.evaluate("([k,m,l,t])=>{localStorage.setItem(k,JSON.stringify(m)); localStorage.setItem('usm-chk-open','0'); localStorage.setItem('usm-iss','1'); localStorage.setItem('usm-bd-ltab','issues'); localStorage.setItem('usm-bd-left','open'); localStorage.setItem('usm-lang',l); localStorage.setItem('usm-pae-explorer-theme',t)}",[key,m,lang,theme]); C.reload(pg)
    assert pg.evaluate("document.documentElement.dataset.theme")==theme
    if key=='usm-work': openp(pg)
    else: pg.evaluate("document.getElementById('m-build').click()"); pg.wait_for_timeout(1300)
def shot(pg,name): pg.mouse.move(700,895); pg.wait_for_timeout(250); pg.screenshot(path=PRE+name); print('  ',name)
def brief_off(pg): pg.evaluate("(()=>{const h=[...document.querySelectorAll('button')].find(b=>/Hide brief/.test(b.textContent)); if(h) h.click()})()"); pg.wait_for_timeout(400)
def line(pg,rx): r=pg.evaluate("(rx)=>{const e=[...document.querySelectorAll('.bd-issl')].find(e=>new RegExp(rx).test(e.textContent)); if(e){e.click(); return true} return false}",rx); pg.wait_for_timeout(600); return r
def press(pg,sel): r=pg.evaluate("(s)=>{const e=document.querySelector(s); if(e){e.click(); return true} return false}",sel); pg.wait_for_timeout(700); return r
def top(pg): pg.evaluate("scrollTo(0,0); document.querySelectorAll('main,#detail,aside').forEach(e=>e.scrollTop=0)"); pg.wait_for_timeout(250)
def toast_off(pg): pg.evaluate("(()=>{const t=document.getElementById('bd-toast'); if(t) t.className='bd-toast'})()"); pg.wait_for_timeout(150)
tab=lambda pg: pg.evaluate("(document.querySelector('[data-bd-ltab=\"issues\"]')||{}).textContent||''")
with sync_playwright() as p:
    b,pg,errs=C.fresh(p,owner=True,w=1440,h=900)
    print('build', pg.evaluate("(document.documentElement.innerHTML.match(/build (v\\d+)/)||[])[1]"))
    # the four pictures taken before and after, each from a fresh load (the brief open, the canvas at its normal scale, as on his screenshot)
    load(pg,HIS); top(pg); print(' 1', tab(pg)); shot(pg,'_1_his_case_white.png')
    load(pg,HIS,theme='dark'); top(pg); print(' 6', tab(pg)); shot(pg,'_6_his_case_black.png')
    load(pg,HIS,lang='ja'); top(pg); print(' 7', tab(pg)); shot(pg,'_7_his_case_japanese.png')
    load(pg,HIS,key='usm-build'); top(pg); print(' 8', tab(pg)); shot(pg,'_8_free_build_same_model.png')
    # the fix path (after only: before, the list is empty)
    load(pg,HIS); brief_off(pg); ok1=line(pg,r'Engineering workbench\) has no components'); pg.evaluate("document.getElementById('bdissl')?.closest('aside')?.scrollTo(0,0)"); toast_off(pg); print(' 2 line opened:',ok1, tab(pg))
    if ok1:
        shot(pg,'_2_first_line_opened.png')
        for t in ('VC','VD','VH'):
            if not pg.query_selector(f'[data-bd-issdo="cmp|6|{t}"]'): line(pg,r'Engineering workbench\) (has no components|is decomposed but)')
            press(pg,f'[data-bd-issdo="cmp|6|{t}"]')
        pg.evaluate("document.activeElement&&document.activeElement.blur()"); line(pg,'Tool administrators.*cannot control it at the asset'); toast_off(pg); print(' 3', tab(pg)); shot(pg,'_3_components_added.png')
        press(pg,'[data-bd-issdo^="ctldown|6|"]'); pg.wait_for_timeout(300); print(' 4', tab(pg), '|', pg.inner_text('#bd-toast')[:120]); shot(pg,'_4_control_moved.png')
        for a,label,per in ((7,'Test range','Range administrators'),(8,'Production line','Plant engineers')):
            for t in ('VC','VD','VH'):
                if not pg.query_selector(f'[data-bd-issdo="cmp|{a}|{t}"]'): line(pg,re.escape('('+label+')')+r' (has no components|is decomposed but)')
                press(pg,f'[data-bd-issdo="cmp|{a}|{t}"]')
            line(pg,per+'.*cannot control it at the asset'); press(pg,f'[data-bd-issdo^="ctldown|{a}|"]')
        pg.evaluate("document.activeElement&&document.activeElement.blur()"); press(pg,'[data-bd-act="desel"]'); toast_off(pg)
        if pg.query_selector('[data-bd-grow="all"]'): press(pg,'[data-bd-grow="all"]'); toast_off(pg)
        print(' 5', tab(pg), pg.evaluate("[...document.querySelectorAll('.wk-day .wk-prog')].map(e=>e.textContent)")[:1]); shot(pg,'_5_three_assets_done.png')
    print('page errors', errs[:3]); b.close()
