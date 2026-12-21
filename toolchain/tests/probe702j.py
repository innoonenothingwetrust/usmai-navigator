"""probe702j.py: the two new lines of v702 in narrower windows (1366 x 768, 1280 x 720, 1100 x 700), white: nothing runs out of its panel."""
import sys, json, re, os; sys.path.insert(0, '/home/claude/tests')
from seats import *
OUT = sys.argv[1] if len(sys.argv) > 1 else None
with sync_playwright() as p:
    for w, h in ((1366, 768), (1280, 720), (1100, 700)):
        R = Room(p); pg = R.seat('trainer', owner=True, uid='u_owner', w=w, h=h)
        pg.evaluate("document.getElementById('m-chains').click()"); pg.wait_for_timeout(700)
        pg.click('#q'); pg.fill('#q', ''); pg.keyboard.type('encryption', delay=12); pg.wait_for_timeout(400); pg.keyboard.press('Enter'); pg.wait_for_timeout(900)
        a = pg.evaluate("(()=>{const b=document.querySelector('#plact [data-vpost]').getBoundingClientRect(), s=document.querySelector('aside').getBoundingClientRect(); return {btn:[Math.round(b.left),Math.round(b.right),Math.round(b.top)], aside:[Math.round(s.left),Math.round(s.right)], inside:b.left>=s.left && b.right<=s.right && b.width>0}})()")
        if OUT: pg.screenshot(path=f'{OUT}/narrow_{w}_expressions.png')
        pg.evaluate("document.getElementById('m-threats').click()"); pg.wait_for_timeout(800)
        pg.click('#q'); pg.fill('#q', ''); pg.keyboard.type('encryption', delay=12); pg.wait_for_timeout(400); pg.keyboard.press('Enter'); pg.wait_for_timeout(1000)
        b = pg.evaluate("(()=>{const l=document.querySelector('#detail .tqsel'), m=document.querySelector('main').getBoundingClientRect(); const ks=[...l.children].map(e=>{const r=e.getBoundingClientRect(); return [e.innerText.replace(/\\s+/g,' ').trim().slice(0,22), Math.round(r.left), Math.round(r.right), Math.round(r.top)]}); return {kids:ks, main:[Math.round(m.left),Math.round(m.right)], inside:ks.every(k=>k[1]>=m.left-1 && k[2]<=m.right+1), rows:new Set(ks.map(k=>k[3])).size, scrollW:document.documentElement.scrollWidth, winW:innerWidth}})()")
        pg.evaluate("document.querySelector('#detail [data-tqlist]').click()"); pg.wait_for_timeout(600)
        c = pg.evaluate("(()=>{const r=document.querySelector('#detail section.reg'), m=document.querySelector('main').getBoundingClientRect(), b=r.getBoundingClientRect(); const over=[...r.querySelectorAll('.rg-h h5, .rg-h .fam, .th')].filter(e=>{const x=e.getBoundingClientRect(); return x.right>m.right+1}).length; return {reg:[Math.round(b.left),Math.round(b.right)], over, htop:Math.round(document.getElementById('rg-h').getBoundingClientRect().top)}})()")
        if OUT: pg.screenshot(path=f'{OUT}/narrow_{w}_registry_list.png')
        print(w, 'x', h, '| Expressions Post inside the left panel:', a['inside'], a['btn'], a['aside'], '| Refined line inside the main panel:', b['inside'], 'on', b['rows'], 'row(s)', [k[0] for k in b['kids']], '| page wider than the window:', b['scrollW'] > b['winW'], '| list: pieces past the panel:', c['over'], 'title at y', c['htop'], '| errors', pg.errs[:2])
        R.close()
