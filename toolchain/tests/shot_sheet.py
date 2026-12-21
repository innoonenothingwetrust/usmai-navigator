import sys, random; sys.path.insert(0,'/home/claude/tests')
from win_lib import *
OUT='/mnt/user-data/outputs/d4/'
random.seed(3)
_src=open('/home/claude/tests/t_race.py').read(); sys.argv=sys.argv[:1]; exec(_src[:_src.index('with sync_playwright() as p:')])
from win_lib import put
with sync_playwright() as p:
    R=Room(p); tr=R.seat('trainer',owner=True,uid='u_owner',w=1500,h=1000); m=R.seat('m1',uid='u_t1',w=1500,h=1300)
    sc=[4,3,4, 3,2,3, 5,4,4, 3,3,2, 4,4,3]; i='D4-P__T1__T5'
    docs={'reviews/'+i:{'id':i,'game':'D4-P','from':'T1','to':'T5','by':'lead','scores':sc,'total':sum(sc),'max':75,'finding':'The asset that enables the payment process has no security asset supporting it (3.3 is missing).','why':[],'t':'2026-12-16T04:20:00Z','ok':None},
          'work/T5':dict(M3,id='T5',name='Team 5',day=4,t='2026-12-16T03:00:00Z',updated='2026-12-16T03:00:00Z'),'builds/T5':dict(M3,id='T5',name='Team 5',game='D4-P',updated='2026-12-16T03:00:00Z'),
          'wb/_round':{'id':'_round','game':'D4-P','perf':['T5'],'order':['T3','T7','T1','T5','T8','T2','T6','T4'],'done':['T3','T7','T1'],'locked':False}}
    put(R,tr,docs); m.evaluate("document.documentElement.setAttribute('data-theme','light')")
    m.evaluate("document.getElementById('tmhud').click()"); m.wait_for_timeout(500); m.select_option('#wb-team','T1'); m.wait_for_timeout(900); R.sync(); R.sync()
    m.evaluate("(()=>{const x=document.querySelector('#tmpop [data-tm-close], #tmpop .tm-x'); x&&x.click()})()"); m.keyboard.press('Escape'); m.wait_for_timeout(300)
    m.evaluate("document.getElementById('m-work').click()"); m.wait_for_timeout(700); m.evaluate("document.querySelector('[data-wb-act=\"project\"]')?.click()"); m.wait_for_timeout(1200)
    m.evaluate("document.querySelector('[data-bd-act=\"takelead\"]')?.click()"); m.wait_for_timeout(1500); R.sync(); R.sync(1500)
    print(m.evaluate("[...document.querySelectorAll('[data-bd-view]')].map(b=>b.dataset.bdView+':'+b.innerText.trim())"), m.evaluate("document.getElementById('tmhud').innerText.replace(/\\s+/g,' ')"))
    m.evaluate("document.getElementById('m-games').click()"); m.wait_for_timeout(700); m.evaluate("document.querySelector('[data-gm-pick=\"D4-P\"]').click()"); m.wait_for_timeout(800)
    m.evaluate("(()=>{const b=[...document.querySelectorAll('button')].find(x=>x.innerText.trim()=='Team canvas'); b&&b.click()})()"); m.wait_for_timeout(1200)
    m.evaluate("document.querySelector('[data-bd-view=\"review\"]')?.click()"); m.wait_for_timeout(1000)
    print('btns', m.evaluate("[...document.querySelectorAll('button')].filter(b=>b.getBoundingClientRect().top>120&&b.innerText.trim()&&b.getBoundingClientRect().width>0).map(b=>b.innerText.trim()).slice(0,25)"))
    print('card', m.evaluate("(()=>{const b=[...document.querySelectorAll('*')].filter(x=>/^Team 5\\s*To review/.test((x.innerText||'').trim())).pop(); return b? b.outerHTML.slice(0,300): null})()"))
    print('par', m.evaluate("(()=>{const b=document.querySelector('.bd-ch'); const p=b.closest('button,[data-bd-open],[data-rv-open],a')||b.parentElement; const h=p.outerHTML.slice(0,200); p.click(); return h})()")); m.wait_for_timeout(1500)
    m.evaluate("document.querySelector('.bd-pal [data-bd-pal-x], .pal-close')?.click()")
    print(m.evaluate("document.querySelector('main, #detail').innerText.slice(0,1500)"))
    print(m.evaluate("[...new Set([...document.querySelectorAll('[class^=\"rv-\"]')].map(e=>e.className))].slice(0,30)"))
    m.screenshot(path=OUT+'D4_score_sheet_example.png',full_page=True); print(m.errs[:2]); R.close()
