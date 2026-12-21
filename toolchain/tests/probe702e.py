import sys, json, re, os; sys.path.insert(0, '/home/claude/tests')
from seats import *
with sync_playwright() as p:
    R = Room(p); pg = R.seat('trainer', owner=True, uid='u_owner', w=1440, h=900)
    pg.evaluate("document.getElementById('m-threats').click()"); pg.wait_for_timeout(800)
    pg.click('#q'); pg.fill('#q', ''); pg.keyboard.type('IL-0026', delay=12); pg.wait_for_timeout(600)
    print(pg.evaluate("[...document.getElementById('sug').children].slice(0,6).map(e=>e.tagName+':'+e.innerText.replace(/\\s+/g,' ').slice(0,70))"))
    pg.evaluate("(()=>{let on=false; for(const e of document.getElementById('sug').children){ if(e.tagName==='H5') on=/^PAES$/i.test(e.textContent.trim()); else if(on && e.matches('.opt')){ e.dispatchEvent(new MouseEvent('mousedown',{bubbles:true,cancelable:true})); return } } })()"); pg.wait_for_timeout(1000)
    print('sel line:', pg.evaluate("(document.querySelector('#detail .tqsel')||{innerText:'(none)'}).innerText.replace(/\\s+/g,' ')"))
    seq = []
    for k in range(4):
        seq.append(pg.evaluate("(()=>{const d=document.getElementById('detail'); return [(d.querySelector('.pid')||{innerText:''}).innerText.replace(/\\s+/g,''), (d.querySelector('.hnav .hpos')||{innerText:''}).innerText.trim(), (d.querySelector('.hnav')||{innerText:''}).innerText.replace(/\\s+/g,' ').trim().slice(0,60), (d.querySelector('[data-go=\"back\"]')||{innerText:''}).innerText.trim()]})()"))
        pg.evaluate("(()=>{const b=document.querySelector('#detail .hnav [title=\"Next threat\"]'); if(b) b.click()})()"); pg.wait_for_timeout(600)
    print(json.dumps(seq, ensure_ascii=False))
