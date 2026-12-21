"""probe704d.py: words that NO PAE contains but that name nodes of the Graph: what does Enter do?"""
import sys, json, re, os; sys.path.insert(0, '/home/claude/tests')
from seats import *
C = ['kerberoasting', 'golden ticket', 'steganography', 'bootkit', 'rootkit', 'weaken', 'reflective', 'timestomp', 'masquerading', 'dll', 'croe', 'nydfs', 'trmg', 'improvement', 'benchmark', 'ffiec', 'occ', 'heightened', 'bcm', 'l2 people', 'sustain', 'forensics']
with sync_playwright() as p:
    R = Room(p); pg = R.seat('trainer', owner=True, uid='u_owner', w=1440, h=900)
    for W in C:
        pg.evaluate("document.getElementById('m-chains').click()"); pg.wait_for_timeout(500)
        pg.click('#q'); pg.fill('#q', ''); pg.keyboard.type(W, delay=4); pg.wait_for_timeout(300); pg.keyboard.press('Enter'); pg.wait_for_timeout(600)
        nx = pg.evaluate("(document.getElementById('pcount')||{innerText:''}).innerText.trim()")
        pg.evaluate("document.getElementById('m-graph').click()"); pg.wait_for_timeout(700)
        pg.click('#q'); pg.fill('#q', ''); pg.keyboard.type(W, delay=4); pg.wait_for_timeout(500)
        s = pg.evaluate("(()=>{const s=document.getElementById('sug'); return {first:(s.querySelector('button')||{innerText:''}).innerText.replace(/\\s+/g,' ').trim(), nb:s.querySelectorAll('button').length, heads:[...s.querySelectorAll('h5')].map(h=>h.innerText.replace(/\\s+/g,' ').trim()), hint:(s.querySelector('.hint')||{innerText:''}).innerText.trim()}})()")
        k0 = pg.evaluate("(()=>{try{return JSON.parse(localStorage.getItem('usm-pae-explorer')||'{}').gk||''}catch(e){return 'ERR'}})()")
        pg.keyboard.press('Enter'); pg.wait_for_timeout(900)
        d = pg.evaluate("(()=>{const d=document.getElementById('detail'); return {h3:(d.querySelector('h3.req, h3')||{innerText:''}).innerText.trim().slice(0,60), empty:(d.querySelector('.empty')||{innerText:''}).innerText.trim(), rows:d.querySelectorAll('.gfr').length, key:(()=>{try{return JSON.parse(localStorage.getItem('usm-pae-explorer')||'{}').gk||''}catch(e){return 'ERR'}})()}})()")
        print(repr(W), '| Expressions:', nx[:28], '| Graph list:', s['nb'], 'lines', s['heads'], '| first:', s['first'][:60], '| hint:', s['hint'][:50], '| Enter ->', d['key'], '|', d['h3'], '|', d['empty'][:70])
    print('page errors', pg.errs[:5]); R.close()
