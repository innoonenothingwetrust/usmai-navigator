"""probe_scroll8.py: does an action that scrolls a list into view also move the whole page (the header) by a few pixels? v701 and the new builds."""
import sys, json, re, os; sys.path.insert(0, '/home/claude/tests')
import seats
from seats import *
M = "({y:window.scrollY, doc:document.documentElement.scrollHeight, win:window.innerHeight, body:document.body.scrollHeight, top:Math.round(document.querySelector('.top, header').getBoundingClientRect().top), ovf:getComputedStyle(document.documentElement).overflowY+'/'+getComputedStyle(document.body).overflowY})"
with sync_playwright() as p:
    for NAVF in sys.argv[1:]:
        seats.NAV = NAVF; R = Room(p); pg = R.seat('trainer', owner=True, uid='u_owner', w=1440, h=900)
        build = pg.evaluate("(document.documentElement.innerHTML.match(/build (v\\d+)/)||[])[1]"); out = {'build': build, 'at_rest': pg.evaluate(M)}
        mode = lambda b: (pg.evaluate("(b)=>document.getElementById(b).click()", b), pg.wait_for_timeout(800))
        # existing actions of v701 that use scrollIntoView: a target page in the Threat Registry, then "Top"; a PAE picked in a long list
        mode('m-threats'); pg.evaluate("(()=>{const b=document.querySelector('#detail [data-pick-tgt]'); if(b) b.click()})()"); pg.wait_for_timeout(900); out['registry_target_page'] = pg.evaluate(M)
        pg.evaluate("(()=>{const d=document.getElementById('detail'); d.scrollTop=600})()"); pg.wait_for_timeout(400); out['detail_scrolled_600'] = pg.evaluate(M)
        mode('m-chains'); pg.evaluate("(()=>{const b=document.querySelector('#chains [data-c]'); b.click()})()"); pg.wait_for_timeout(700)
        pg.evaluate("(()=>{const r=[...document.querySelectorAll('#list .row[data-p]')]; if(r.length>30) r[30].click()})()"); pg.wait_for_timeout(900); out['expressions_row_30_picked'] = pg.evaluate(M)
        pg.keyboard.press('ArrowDown'); pg.wait_for_timeout(500); out['after_arrow_key'] = pg.evaluate(M)
        nx = pg.evaluate("(()=>{const b=document.querySelector('[title=\"Next\"], .hnav button:last-child'); if(b){b.click(); return true} return false})()"); pg.wait_for_timeout(700); out['next_pae'] = pg.evaluate(M)
        # the new button, when the page has it
        mode('m-threats'); pg.evaluate("(()=>{const x=document.querySelector('#detail [data-clear]'); if(x) x.click()})()"); pg.wait_for_timeout(500)
        pg.click('#q'); pg.fill('#q', ''); pg.keyboard.type('encryption', delay=8); pg.keyboard.press('Enter'); pg.wait_for_timeout(1000); out['registry_refined'] = pg.evaluate(M)
        if pg.evaluate("!!document.querySelector('#detail [data-tqlist]')"):
            pg.evaluate("document.querySelector('#detail [data-tqlist]').click()"); pg.wait_for_timeout(900); out['after_see_the_list'] = pg.evaluate(M)
            pg.evaluate("(()=>{const t=[...document.querySelectorAll('button')].filter(b=>/Top/.test(b.innerText)&&b.offsetParent).pop(); if(t) t.click()})()"); pg.wait_for_timeout(700); out['after_top'] = pg.evaluate(M)
        for k, v in out.items(): print(' ', k, v)
        print('page errors', pg.errs[:3]); R.close()
