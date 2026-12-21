"""t_names.py (v640): the trainer types the eight team names and the code one after the other, with Tab, without the panel closing; a seat sees the names."""
import sys; sys.path.insert(0,'/home/claude/tests')
from seats import *
OKS=[]
def ok(n,c,i=''): OKS.append(bool(c)); print('PASS' if c else 'FAIL',n,'' if c else '-> '+str(i)[:500])
with sync_playwright() as p:
    R=Room(p); tr=R.seat('trainer',owner=True,h=700); a=R.seat('A')
    tr.evaluate("document.getElementById('tmhud').click()"); tr.wait_for_timeout(600); tr.evaluate("document.querySelector('#tmpop details.tm-names summary').click()"); tr.wait_for_timeout(300)
    tr.click('[data-tm-name="T1"]'); names=['Alpha','Bravo','Charlie','Delta','Echo','Foxtrot','Golf','Hotel']; st=[]
    for i,n in enumerate(names):
        tr.keyboard.type(n,delay=25); tr.keyboard.press('Tab'); tr.wait_for_timeout(350); R.sync(ms=150)
        st.append(tr.evaluate("(()=>{const d=document.querySelector('#tmpop details.tm-names'), a=document.activeElement; return [!!d&&d.open, a&&(a.dataset.tmName||(a.hasAttribute('data-tm-pin')?'pin':a.tagName)), document.getElementById('tmpop').scrollTop]})()"))
    print('   after each Tab [open, box in use, scroll]:',st)
    ok('"Name a team yourself" stays open through all eight names', all(x[0] for x in st), st)
    ok('Tab moves to the next box each time, and to the Code box after the last', [x[1] for x in st]==['T2','T3','T4','T5','T6','T7','T8','pin'], [x[1] for x in st])
    tr.keyboard.type('0000',delay=25); tr.keyboard.press('Tab'); tr.wait_for_timeout(500); R.sync()
    v=tr.evaluate("[...document.querySelectorAll('[data-tm-name]')].map(e=>e.value)"); ok('the eight names are in their boxes', v==names, v)
    nm=R.store.get('wb/_names') or {}; ok('names and code are in the shared store', all(nm.get('T%d'%(i+1))==n for i,n in enumerate(names)) and nm.get('_pin'), nm)
    ok('the panel did not jump back to the top while typing', st[-1][2]>0 or tr.evaluate("document.getElementById('tmpop').scrollHeight<=document.getElementById('tmpop').clientHeight"), st[-1])
    # typing while a save from elsewhere arrives: the text being typed is kept
    tr.click('[data-tm-name="T3"]'); tr.keyboard.press('Control+a'); tr.keyboard.type('Char',delay=20); a.evaluate("document.getElementById('tmhud').click()"); a.wait_for_timeout(400); a.select_option('#wb-team','T2'); a.wait_for_timeout(900); R.sync(); R.sync()
    tr.keyboard.type('lie 2',delay=20); tr.wait_for_timeout(300)
    ok('a save arriving from a seat does not wipe what the trainer is typing', tr.evaluate("document.querySelector('[data-tm-name=\"T3\"]').value")=='Charlie 2' and tr.evaluate("document.querySelector('#tmpop details.tm-names').open"), tr.evaluate("document.querySelector('[data-tm-name=\"T3\"]').value"))
    ok('the seat sees its team under the trainer\'s name', 'Bravo' in a.evaluate("document.getElementById('tmhud').innerText"), a.evaluate("document.getElementById('tmhud').innerText"))
    ok('no page error', not tr.errs and not a.errs, (tr.errs,a.errs)); R.close()
print('SUMMARY',sum(OKS),'of',len(OKS))
# Copy made for Navigator_v712_source on 19 Dec 2026: the value typed into the Code box was replaced by '0000' (the value of the original file is not repeated here).
