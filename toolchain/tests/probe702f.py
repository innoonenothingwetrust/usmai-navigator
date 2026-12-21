import sys, json, re, os; sys.path.insert(0, '/home/claude/tests')
from seats import *
with sync_playwright() as p:
    R = Room(p); pg = R.seat('trainer', owner=True, uid='u_owner', w=1440, h=900)
    T = lambda sel: pg.evaluate("(s)=>{const e=document.querySelector(s); return e?e.innerText.replace(/\\s+/g,' ').trim():null}", sel)
    pg.evaluate("document.getElementById('m-threats').click()"); pg.wait_for_timeout(900)
    print('boxes:', pg.evaluate("[...document.querySelectorAll('input[type=\"search\"], input[type=\"text\"], textarea')].filter(e=>e.offsetParent).map(e=>[e.id, e.placeholder.slice(0,60)])"))
    box = pg.evaluate("(()=>{const e=[...document.querySelectorAll('input')].find(x=>x.offsetParent && /Find, or ask/.test(x.placeholder)); return e?e.id:null})()")
    print('box id', box)
    pg.click('#' + box); pg.keyboard.type('encryption', delay=12); pg.keyboard.press('Enter'); pg.wait_for_timeout(2500)
    print('tqsel:', T('#detail .tqsel')); print('reg:', pg.evaluate("!!document.querySelector('#detail section.reg')"), '| posts:', pg.evaluate("[...document.querySelectorAll('#detail [data-vpost]')].map(b=>b.dataset.vpost)"))
    print('left status:', pg.evaluate("(()=>{const e=document.getElementById('%s'); const b=e.closest('.vq, .vqbox, form, div'); return (b.parentElement.innerText||'').replace(/\\s+/g,' ').slice(0,300)})()" % box))
    print('head of detail:', (T('#detail') or '')[:260])
