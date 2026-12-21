"""shot702b.py OUTDIR: the picture of the one protection of v702: a member of Team 1 whose notebooks are nearly full (195,000 bytes) asks to
   post the list "security" (806 PAEs); the menu says the list does not fit. 1440 x 900, white and black.
   usage: [NAV_HTML=/path/page.html] python3 shot702b.py OUTDIR"""
import sys, json, re, os; sys.path.insert(0, '/home/claude/tests')
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
src = open('/home/claude/tests/t_lead690.py').read(); sys.argv = sys.argv[:1]; exec(src[:src.index("CASES=[")])
SZ = "(()=>new Blob([JSON.stringify((JSON.parse(localStorage.getItem('usm-wb')||'{}').books)||[])]).size)()"
with sync_playwright() as p:
    R, tr, a, m = room(p)
    m.evaluate("document.getElementById('m-work').click()"); m.wait_for_timeout(800)
    m.evaluate("document.querySelector('[data-wb-act=\"new\"]').click()"); m.wait_for_timeout(500); m.fill('#wb-title', 'FILL'); m.keyboard.press('Tab'); m.wait_for_timeout(700)
    m.evaluate("document.querySelector('[data-wb-act=\"add-note\"]').click()"); m.wait_for_timeout(900); s0 = m.evaluate(SZ)
    m.evaluate("(k)=>{const t=[...document.querySelectorAll('textarea.wb-note[data-wb-text]')].pop(); t.value='x'.repeat(k); t.dispatchEvent(new Event('input',{bubbles:true}))}", 195000 - s0); m.wait_for_timeout(1500); R.sync(900); R.sync(900)
    print('member notebooks', m.evaluate(SZ), 'bytes')
    m.evaluate("document.getElementById('m-chains').click()"); m.wait_for_timeout(800)
    m.evaluate("(()=>{const x=document.querySelector('[data-selrm=\"all\"]'); if(x) x.click()})()"); m.wait_for_timeout(600)
    m.click('#q'); m.fill('#q', ''); m.keyboard.type('security', delay=15); m.wait_for_timeout(400); m.keyboard.press('Enter'); m.wait_for_timeout(1000)
    for theme in ('light', 'dark'):
        if m.evaluate("document.documentElement.dataset.theme") != theme: m.evaluate("document.getElementById('themebtn').click()"); m.wait_for_timeout(600)
        m.click('#plact [data-vpost]'); m.wait_for_timeout(500); m.mouse.move(900, 700)
        print(theme, '|', m.evaluate("document.documentElement.dataset.theme"), '|', m.evaluate("document.querySelector('#vpmenu .vp-h').innerText"), '|', m.evaluate(SZ), 'bytes |', m.evaluate("document.getElementById('tmhud').innerText.replace(/\\s+/g,' ')")[:60])
        m.screenshot(path=f'{OUT}/8_member_notebooks_nearly_full_list_not_posted_{"white" if theme == "light" else "black"}.png')
        m.keyboard.press('Escape'); m.evaluate("(()=>{const x=document.getElementById('vpmenu'); if(x&&!x.hidden) document.body.click()})()"); m.wait_for_timeout(300)
    R.close()
