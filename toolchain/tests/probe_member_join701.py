"""probe_member_join701.py: the steps of the member guide ("Join Team N"), run on the page as a NEW machine of a team account that the trainer
   has assigned to its team (as on the course copy), with no name yet: the words the guide quotes, as the page writes them.
   usage: [NAV_HTML=/path/page.html] python3 probe_member_join701.py"""
import sys,json,re; sys.path.insert(0,'/home/claude/tests')
from seats import *
def pop(pg):
    if not pg.evaluate("!!document.getElementById('tmpop')"): pg.evaluate("document.getElementById('tmhud').click()"); pg.wait_for_timeout(700)
def unpop(pg): pg.evaluate("document.querySelector('[data-tmpop-x]')?.click()"); pg.wait_for_timeout(300)
hud=lambda pg: pg.evaluate("document.getElementById('tmhud').innerText.replace(/\\s+/g,' ').trim()")
ptxt=lambda pg: pg.evaluate("(()=>{const e=document.getElementById('tmpop'); return e?e.innerText.replace(/\\n+/g,' | ').replace(/\\s+/g,' ').trim():'(Team window closed)'})()")
with sync_playwright() as p:
    R=Room(p)
    tr=R.seat('trainer',owner=True,uid='u_owner')
    a=R.seat('A',uid='u_t1',who='Ben')                                   # the TA's machine of the account: the first one
    pop(a); a.select_option('#wb-team','T1'); a.wait_for_timeout(900); R.sync(); R.sync(); unpop(a)
    pop(tr); tr.evaluate("document.querySelectorAll('#tmpop .tm-roster details.tm-grp').forEach(d=>d.open=true)"); tr.wait_for_timeout(300)
    tr.select_option('[data-tm-acct="u_t1"]','T1'); tr.wait_for_timeout(700); R.sync(); R.sync(); unpop(tr)   # the trainer assigns the account to Team 1
    print('0. the first machine of the account (the TA):',repr(hud(a)))
    b=R.seat('B',uid='u_t1',who=''); R.sync(); R.sync(); b.wait_for_timeout(1200)                              # a NEW machine of the same account, no name
    print('1. a NEW machine of the account. Title:',repr(b.evaluate("document.querySelector('.top .brand h1').innerText.replace(/\\s+/g,' ')")),'| version beside it:',b.evaluate("document.getElementById('usm-ver').textContent"))
    print('   the Team button reads:',repr(hud(b)),'| the Team window is open by itself:',b.evaluate("!!document.getElementById('tmpop')"))
    pop(b); t=ptxt(b); print('   Team window:',t[:1100])
    print('   fields:',b.evaluate("[...document.querySelectorAll('#tmpop input, #tmpop select')].map(i=>[i.tagName,i.id||'',i.placeholder||'',i.disabled])"))
    x=b.evaluate("(()=>{const x=document.querySelector('[data-tmpop-x]'); if(x) x.click(); return !document.getElementById('tmpop')})()"); b.wait_for_timeout(400)
    print('   ✕ before a name is typed closes the window:',x,'| still open:',b.evaluate("!!document.getElementById('tmpop')"))
    pop(b)
    ok=b.evaluate("(()=>{const i=[...document.querySelectorAll('#tmpop input')].find(i=>/type your name/i.test(i.placeholder||'')); if(!i) return 'no name field'; i.focus(); i.value='Mika'; i.dispatchEvent(new Event('input',{bubbles:true})); i.dispatchEvent(new Event('change',{bubbles:true})); i.blur(); return 'typed in the field with placeholder \"'+i.placeholder+'\"'})()"); b.wait_for_timeout(800); R.sync()
    print('2. name:',ok)
    t2=ptxt(b); i=t2.find('What color'); print('   the colour question:',t2[max(0,i-20):i+200] if i>=0 else '(not found) '+t2[:500])
    cb=b.evaluate("(()=>{const q=[...document.querySelectorAll('#tmpop button, #tmpop [role=radio], #tmpop label')].filter(e=>/gold|red|blue|orange/i.test((e.getAttribute('title')||'')+' '+(e.getAttribute('aria-label')||'')+' '+e.textContent)); return q.map(e=>[e.tagName,(e.getAttribute('title')||e.getAttribute('aria-label')||e.textContent).trim().slice(0,40),[...e.attributes].map(a=>a.name).filter(n=>n.startsWith('data-')).join(',')])})()"); print('   colour controls:',cb[:8])
    c=b.evaluate("(()=>{const e=[...document.querySelectorAll('#tmpop button, #tmpop [role=radio]')].find(e=>/gold/i.test((e.getAttribute('title')||'')+' '+(e.getAttribute('aria-label')||'')+' '+e.textContent)); if(e){e.click(); return true} return false})()"); b.wait_for_timeout(600); R.sync()
    x=b.evaluate("(()=>{const x=document.querySelector('[data-tmpop-x]'); if(x) x.click(); return true})()"); b.wait_for_timeout(500)
    print('3. colour clicked:',c,'| after ✕ the window is closed:',b.evaluate("!document.getElementById('tmpop')"),'| the Team button reads:',repr(hud(b)))
    pop(b); t3=ptxt(b); j=t3.find('This machine'); print('   line:',t3[j:j+140] if j>=0 else '(no "This machine" line) '+t3[:300]); unpop(b)
    b.evaluate("document.getElementById('m-work').click()"); b.wait_for_timeout(700); b.evaluate("document.querySelector('[data-wb-act=\"project\"]')?.click()"); b.wait_for_timeout(1400)
    print('4. in Workbench › the project, buttons that name the lead:',b.evaluate("[...document.querySelectorAll('main button')].map(e=>e.textContent.trim()).filter(t=>/lead/i.test(t)).slice(0,6)"))
    print('   page errors:',[e for s in R.seats for e in s.errs][:3]); R.close()
