"""shot701.py PREFIX: the pictures of v701 (Jacques, 4 Dec 2026 15:25 "agree" to "list them": in the project the Issues list names
   "no Digital System" and "a second Digital System"). A laptop-size window (1440 x 900). Run once with NAV_HTML = the v700 page for 'before',
   once on the test copy.
   _1 no Digital System (white)                   _2 a line opened: the button                    _3 after "＋ Add a Digital System"
   _4 two Digital Systems, a process in each      _5 its line opened: "Move its 1 Value Process"  _6 after the move: "Remove this Digital System"
   _7 after the removal: Issues 0, Day 1 8 of 8   _8 no Digital System on black                   _9 no Digital System in Japanese
   _10 Japanese, the second Digital System opened _11 the same model in free Build (the Build menu)  _12 after the button when the Value Processes stand in a column"""
import sys,os,json,re
PRE=sys.argv[1]
sys.path.insert(0,'/home/claude/guide/capture'); os.chdir('/home/claude/guide/capture'); sys.argv=sys.argv[:1]+['__none__']
import c_1109 as C
from base import *
src=open('/home/claude/tests/t_k701.py',encoding='utf8').read(); exec(src[src.index('def mk('):src.index('def fam():')])
NAMES={'System':'Order platform','Process A':'Take orders','Process B':'Deliver orders','Sub A1':'Receive the order','Sub A2':'Confirm the order','Asset X':'Order application','Asset Y':'Fleet system',
       'X code':'Order code','X data':'Order data','X hardware':'Order servers','Y code':'Routing code','Y data':'Routing data','Y hardware':'Vehicle units',
       'Alice':'Sales agents','Dan':'Drivers','Bob':'Application administrators','Carol':'Fleet administrators','Legacy platform':'Old order system'}
def named(m):
    m=json.loads(json.dumps(m))
    for n in m['nodes']: n['label']=NAMES[n['label']]
    return m
def lowered(m):  # the same drawing 240 lower on a taller canvas: icons at the very top edge lie under the row of canvas buttons (Make space … zoom), which would hide the two Digital Systems in the pictures
    m=json.loads(json.dumps(m)); m['vb']={'x':0,'y':0,'w':1200,'h':960}
    for n in m['nodes']: n['y']+=240
    return m
NODS_,TWO_=named(NODS),lowered(named(TWO_WITH))
def turned(m):   # the same drawing turned: the root at the left, the tree to the right, as the example projects are drawn
    m=json.loads(json.dumps(m))
    for n in m['nodes']: n['x'],n['y']=round(150+(n['y']-190)*2.2),round(80+(n['x']-60)*0.54)
    return m
def openp(pg): pg.click('#m-work'); pg.wait_for_timeout(500); pg.evaluate("document.querySelector('[data-wb-act=\"project\"]').click()"); pg.wait_for_timeout(1100)
def load(pg,m,lang='en',theme='light',key='usm-work'):
    pg.evaluate("([k,m,l,t])=>{localStorage.setItem(k,JSON.stringify(m)); localStorage.setItem('usm-chk-open','0'); localStorage.setItem('usm-iss','1'); localStorage.setItem('usm-bd-ltab','issues'); localStorage.setItem('usm-bd-left','open'); localStorage.setItem('usm-lang',l); localStorage.setItem('usm-pae-explorer-theme',t)}",[key,m,lang,theme]); C.reload(pg)
    assert pg.evaluate("document.documentElement.dataset.theme")==theme
    if key=='usm-work': openp(pg)
    else: pg.evaluate("document.getElementById('m-build').click()"); pg.wait_for_timeout(1300)
def shot(pg,name): pg.mouse.move(700,895); pg.wait_for_timeout(250); pg.screenshot(path=PRE+name); print('  ',name)
def brief_off(pg): pg.evaluate("(()=>{const h=[...document.querySelectorAll('button')].find(b=>/Hide brief|概要を隠す/.test(b.textContent)); if(h) h.click()})()"); pg.wait_for_timeout(400)
def line(pg,rx): r=pg.evaluate("(rx)=>{const e=[...document.querySelectorAll('.bd-issl')].find(e=>new RegExp(rx).test(e.textContent)); if(e){e.click(); return true} return false}",rx); pg.wait_for_timeout(600); return r
def press(pg,sel): r=pg.evaluate("(s)=>{const e=document.querySelector(s); if(e){e.click(); return true} return false}",sel); pg.wait_for_timeout(700); return r
def top(pg): pg.evaluate("scrollTo(0,0); document.querySelectorAll('main,#detail,aside').forEach(e=>e.scrollTop=0)"); pg.wait_for_timeout(250)
def toast_off(pg): pg.evaluate("(()=>{const t=document.getElementById('bd-toast'); if(t) t.className='bd-toast'})()"); pg.wait_for_timeout(150)
tab=lambda pg: pg.evaluate("(document.querySelector('[data-bd-ltab=\"issues\"]')||{}).textContent||''")
prog=lambda pg: pg.evaluate("[...document.querySelectorAll('.wk-day .wk-prog')].map(e=>e.textContent)")[:1]
with sync_playwright() as p:
    b,pg,errs=C.fresh(p,owner=True,w=1440,h=900)
    print('build', pg.evaluate("(document.documentElement.innerHTML.match(/build (v\\d+)/)||[])[1]"))
    # the pictures taken before and after, each from a fresh load
    load(pg,NODS_); top(pg); print(' 1', tab(pg), prog(pg)); shot(pg,'_1_no_ds_white.png')
    load(pg,TWO_); top(pg); print(' 4', tab(pg), prog(pg)); shot(pg,'_4_two_ds.png')
    load(pg,NODS_,theme='dark'); top(pg); print(' 8', tab(pg)); shot(pg,'_8_no_ds_black.png')
    load(pg,NODS_,lang='ja'); top(pg); print(' 9', tab(pg)); shot(pg,'_9_no_ds_japanese.png')
    load(pg,NODS_,key='usm-build'); top(pg); print('11', tab(pg)); shot(pg,'_11_free_build_no_ds.png')
    # the fix paths (after only: before, the lines are not there)
    load(pg,NODS_); brief_off(pg); ok1=line(pg,r'\(Deliver orders\) is not composed in a Digital System'); toast_off(pg); print(' 2 line opened:',ok1, tab(pg))
    if ok1:
        shot(pg,'_2_line_opened.png')
        press(pg,'[data-bd-issdo^="newds|"]'); pg.wait_for_timeout(400); print(' 3', tab(pg), prog(pg), '|', pg.inner_text('#bd-toast')[:110]); shot(pg,'_3_ds_added.png')
    load(pg,turned(NODS_)); brief_off(pg); ok4=line(pg,r'\(Deliver orders\) is not composed in a Digital System'); toast_off(pg)
    if ok4: press(pg,'[data-bd-issdo^="newds|"]'); pg.wait_for_timeout(400); toast_off(pg); print('12', tab(pg), prog(pg)); shot(pg,'_12_column_ds_added.png')
    load(pg,TWO_); brief_off(pg); ok2=line(pg,r'Old order system\) is a second Digital System'); toast_off(pg); print(' 5 line opened:',ok2, tab(pg))
    if ok2:
        shot(pg,'_5_second_ds_opened.png')
        press(pg,'[data-bd-issdo^="dsmove|"]'); pg.wait_for_timeout(400); print(' 6', tab(pg), '|', pg.inner_text('#bd-toast')[:110]); shot(pg,'_6_moved.png')
        press(pg,'[data-bd-issdo^="dsdel|"]'); pg.wait_for_timeout(400); print(' 7', tab(pg), prog(pg), '|', pg.inner_text('#bd-toast')[:110]); shot(pg,'_7_removed.png')
    load(pg,TWO_,lang='ja'); brief_off(pg); ok3=line(pg,r'Old order system.*2つ目'); toast_off(pg); print('10 line opened:',ok3, tab(pg))
    if ok3: shot(pg,'_10_second_ds_japanese.png')
    print('page errors', errs[:3]); b.close()
