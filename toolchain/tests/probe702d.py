import sys, json, re, os; sys.path.insert(0, '/home/claude/tests')
from seats import *
with sync_playwright() as p:
    R = Room(p); pg = R.seat('trainer', owner=True, uid='u_owner', w=1440, h=900)
    mode = lambda m: (pg.evaluate("(b)=>document.getElementById(b).click()", {'x': 'm-chains', 't': 'm-threats', 'g': 'm-graph', 'w': 'm-work', 'th': 'm-theory'}[m]), pg.wait_for_timeout(700))
    T = lambda sel: pg.evaluate("(s)=>{const e=document.querySelector(s); return e?e.innerText.replace(/\\s+/g,' ').trim():null}", sel)
    mode('x')
    pg.evaluate("(()=>{const x=document.querySelector('[data-selrm=\"all\"]'); if(x) x.click()})()"); pg.wait_for_timeout(600)
    for w in ['security', 'data', 'access', 'system', 'key', 'network', 'encryption', 'the']:
        pg.click('#q'); pg.fill('#q', ''); pg.keyboard.type(w, delay=10); pg.wait_for_timeout(400); pg.keyboard.press('Enter'); pg.wait_for_timeout(900)
        print('Expressions', w, '|', T('#pcount'), '| rows', pg.evaluate("document.querySelectorAll('#list .row[data-p]').length"))
    # the biggest list: post it through the page, then time the Workbench
    def post(sel):
        pg.evaluate("(s)=>document.querySelector(s).click()", sel); pg.wait_for_timeout(350)
        pg.evaluate("(()=>{const b=[...document.querySelectorAll('#vpmenu [data-vp]')].find(x=>x.dataset.vp==='new'); b.click()})()"); pg.wait_for_timeout(500)
    for w in ['security', 'data', 'access', 'system', 'key', 'network']:
        pg.click('#q'); pg.fill('#q', ''); pg.keyboard.type(w, delay=10); pg.wait_for_timeout(400); pg.keyboard.press('Enter'); pg.wait_for_timeout(900)
        t = pg.evaluate("(()=>{const t0=performance.now(); document.querySelector('#plact [data-vpost]').click(); const b=[...document.querySelectorAll('#vpmenu [data-vp]')].find(x=>x.dataset.vp==='new'); b.click(); return Math.round(performance.now()-t0)})()"); pg.wait_for_timeout(500)
        st = pg.evaluate("(()=>{const s=localStorage.getItem('usm-wb'); const B=JSON.parse(s).books; return {post_ms:%d, books:B.length, store_KB:Math.round(s.length/1024), ids:B[0].blocks[0].q.ids.length, block_KB:Math.round(JSON.stringify(B[0].blocks[0]).length/1024)}})()" % t)
        print(w, st)
    t = pg.evaluate("(()=>{const t0=performance.now(); document.getElementById('m-work').click(); return Math.round(performance.now()-t0)})()"); pg.wait_for_timeout(900)
    print('open the Workbench (6 notebooks, the last one open):', t, 'ms', '|', T('#detail .wb-bht'))
    # one notebook holding the six big lists
    pg.evaluate("(()=>{const s=JSON.parse(localStorage.getItem('usm-wb')); const all=s.books.flatMap(b=>b.blocks); s.books[0].blocks=all.map((x,i)=>Object.assign({},x,{id:'z'+i})); s.books=[s.books[0]]; s.cur=s.books[0].id; localStorage.setItem('usm-wb', JSON.stringify(s))})()")
    R.reload(pg); pg.wait_for_timeout(1500)
    t = pg.evaluate("(()=>{const t0=performance.now(); document.getElementById('m-work').click(); return Math.round(performance.now()-t0)})()"); pg.wait_for_timeout(900)
    print('open the Workbench, one notebook with 6 big lists:', t, 'ms', '|', pg.evaluate("[...document.querySelectorAll('#detail .wb-bht')].map(e=>e.innerText.replace(/\\s+/g,' ').trim())"), '| store KB', pg.evaluate("Math.round(localStorage.getItem('usm-wb').length/1024)"))
    t = pg.evaluate("(()=>{const b=document.querySelector('#detail .wb-list [data-wb-more]'); if(!b) return -1; const t0=performance.now(); b.click(); return Math.round(performance.now()-t0)})()"); pg.wait_for_timeout(500)
    print('click "all N" on the first list:', t, 'ms')
