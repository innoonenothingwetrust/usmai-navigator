"""t_find.py (v668): a Find box in the trainer's Team window."""
import sys,json; sys.path.insert(0,'/home/claude/tests')
from seats import *
OKS=[]
def ok(n,c,i=''): OKS.append(bool(c)); print('PASS' if c else 'FAIL',n,'' if c else '-> '+str(i)[:600]); sys.stdout.flush()
SHOT=sys.argv[1] if len(sys.argv)>1 else ''
with sync_playwright() as p:
    R=Room(p); tr=R.seat('trainer',owner=True,uid='u_owner'); A=[R.seat(n,uid='u_t8') for n in 'AB']; C=R.seat('C',uid='u_t3')
    def join(pg,t,nm=None,col=None):
        pg.evaluate("document.getElementById('tmhud').click()"); pg.wait_for_timeout(500); pg.select_option('#wb-team',t); pg.wait_for_timeout(800); R.sync(); R.sync()
        if not pg.evaluate("!!document.getElementById('tmpop')"): pg.evaluate("document.getElementById('tmhud').click()"); pg.wait_for_timeout(400)
        if nm: pg.fill('#tm-me',nm); pg.evaluate("document.getElementById('tm-me').dispatchEvent(new Event('change',{bubbles:true}))"); pg.wait_for_timeout(300); R.sync()
        if col:
            if not pg.evaluate("!!document.getElementById('tmpop')"): pg.evaluate("document.getElementById('tmhud').click()"); pg.wait_for_timeout(400)
            pg.evaluate("document.querySelector('[data-tm-col=\"%s\"]').click()"%col); pg.wait_for_timeout(600); R.sync(); R.sync()
        pg.evaluate("document.querySelector('[data-tmpop-x]')?.click()")
    join(A[0],'T8','Kenji','gold'); join(A[1],'T8','Taro','red'); join(C,'T3','Aoi','gold')
    ok('a member has no Find box', (A[0].evaluate("document.getElementById('tmhud').click()"), A[0].wait_for_timeout(400), not A[0].evaluate("!!document.getElementById('tm-find')"))[2], ''); A[0].evaluate("document.querySelector('[data-tmpop-x]')?.click()")
    tr.evaluate("document.getElementById('tmhud').click()"); tr.wait_for_timeout(700)
    ok('the trainer has a Find box at the top of the Team window', tr.evaluate("!!document.getElementById('tm-find')"), '')
    vis=lambda sel: tr.evaluate("[...document.querySelectorAll('#tmpop %s')].filter(e=>e.offsetParent!==null).map(e=>e.textContent.replace(/\\s+/g,' ').slice(0,40))"%sel)
    opened=lambda: tr.evaluate("['tm-leads','tm-accts','tm-colsd'].map(c=>document.querySelector('#tmpop details.'+c).open)")
    o0=opened(); ok('before typing, the three lists are folded as usual', o0==[False,False,False], o0)
    def typ(q): tr.fill('#tm-find',q); tr.wait_for_timeout(350)
    typ('taro'); rows=vis('.tm-colsd .tm-ac'); heads=vis('.tm-colsd .tm-colt'); n=tr.evaluate("document.getElementById('tm-find-n').textContent")
    ok('"taro": Members opens by itself and shows only Taro, under Team 8', opened()[2] and len(rows)==1 and 'Taro' in rows[0] and len(heads)==1 and 'Team 8' in heads[0], (rows,heads,opened()))
    ok('the count says how many were found', n.endswith('found') and int(n.split()[0])>=1, n)
    if SHOT: tr.screenshot(path=SHOT+'_find.png')
    typ('gold'); rows=vis('.tm-colsd .tm-ac'); ok('"gold": the two gold machines, in Team 3 and Team 8', len(rows)==2 and sorted(x.split(' · ')[0].replace(' lead','') for x in rows)==['Gold 3-1','Gold 8-1'], rows)
    typ('team 8 red'); rows=vis('.tm-colsd .tm-ac'); ok('"team 8 red": every word must be there: Taro only (the team name counts)', len(rows)==1 and 'Taro' in rows[0], rows)
    typ('team 3'); tiles=vis('.wb-tgrid [data-tm-view]'); rows=vis('.tm-colsd .tm-ac'); leads=vis('.tm-leadrow')
    ok('"team 3": one tile, the lead line of Team 3 and its machine', len(tiles)==1 and 'Team 3' in tiles[0] and len(leads)==1 and len(rows)==1 and 'Aoi' in rows[0], (tiles,leads,rows))
    typ('ken'); ok('the start of a word is enough: "ken" finds Kenji', len(vis('.tm-colsd .tm-ac'))==1, vis('.tm-colsd .tm-ac'))
    dv=tr.evaluate("(()=>{const r=document.querySelector('#tmpop .tm-colsd .tm-ac:not([hidden]) [data-tm-mcol]'); return r.dataset.tmMcol.slice(0,4)})()"); typ(dv); ok('the four-letter mark of a machine finds it', len(vis('.tm-colsd .tm-ac'))==1 and 'Kenji' in vis('.tm-colsd .tm-ac')[0], (dv,vis('.tm-colsd .tm-ac')))
    typ('8'); r8=vis('.tm-colsd .tm-ac'); t8=vis('.wb-tgrid [data-tm-view]'); ok('a number is a whole number: "8" finds Team 8 and its two machines, not a time or a mark that holds an 8', len(t8)==1 and 'Team 8' in t8[0] and len(r8)==2, (t8,r8))
    typ('8-1'); r=vis('.tm-colsd .tm-ac'); ok('"8-1" finds the machines numbered 8-1 (one per colour), none of Team 3', len(r)>=1 and all('8-1' in x for x in r), r)
    typ('zzzz'); n=tr.evaluate("document.getElementById('tm-find-n').textContent"); ok('nothing matches: it says so, and no row is shown', n=='Nothing found' and not vis('.tm-colsd .tm-ac') and not vis('.wb-tgrid [data-tm-view]'), n)
    # typing survives a refresh of the list
    typ('kenji'); A[1].evaluate("document.getElementById('tmhud').click()"); A[1].wait_for_timeout(400); A[1].fill('#tm-me','Taro S'); A[1].evaluate("document.getElementById('tm-me').dispatchEvent(new Event('change',{bubbles:true}))"); A[1].wait_for_timeout(400); R.sync(); R.sync(); tr.wait_for_timeout(500)
    rows=vis('.tm-colsd .tm-ac'); ok('when the list refreshes, the Find box keeps its words and the list stays filtered', tr.evaluate("document.getElementById('tm-find').value")=='kenji' and len(rows)==1 and 'Kenji' in rows[0], (tr.evaluate("document.getElementById('tm-find').value"),rows))
    # a control on a found row still works
    dev=tr.evaluate("document.querySelector('#tmpop .tm-colsd .tm-ac:not([hidden]) [data-tm-mcol]').dataset.tmMcol"); tr.select_option('[data-tm-mcol="%s"]'%dev,'blue'); tr.wait_for_timeout(800); R.sync(); R.sync()
    rows=vis('.tm-colsd .tm-ac'); ok('setting a colour on a found machine works; the filter stays', len(rows)==1 and 'Blue 8-1' in rows[0] and 'Kenji' in rows[0], rows)
    typ(''); tr.wait_for_timeout(300); o1=opened(); allrows=vis('.wb-tgrid [data-tm-view]')
    ok('cleared: everything is back and the lists fold as they were before', o1==[False,False,False] and len(allrows)==8 and tr.evaluate("document.getElementById('tm-find-n').textContent")=='', (o1,len(allrows)))
    tr.evaluate("document.querySelector('#tmpop details.tm-colsd').open=true"); tr.wait_for_timeout(300); ok('opened by hand afterwards, Members shows all three machines', len(vis('.tm-colsd .tm-ac'))==3, vis('.tm-colsd .tm-ac'))
    # Japanese
    tr.evaluate("document.querySelector('[data-tmpop-x]').click()"); tr.evaluate("document.getElementById('langbtn').click()"); tr.wait_for_timeout(1500); tr.evaluate("document.getElementById('tmhud').click()"); tr.wait_for_timeout(700)
    ph=tr.evaluate("document.getElementById('tm-find').placeholder"); tr.fill('#tm-find','ケンジ zz'); tr.wait_for_timeout(300); nn=tr.evaluate("document.getElementById('tm-find-n').textContent"); tr.fill('#tm-find','kenji'); tr.wait_for_timeout(300); n2=tr.evaluate("document.getElementById('tm-find-n').textContent")
    ok('in Japanese the box and its messages are in Japanese', ph=='チーム、マシン、名前を検索…' and nn=='見つかりません' and n2.endswith('件'), (ph,nn,n2))
    for s_ in R.seats: ok('no page error on '+s_.name, not s_.errs, s_.errs)
    R.close()
print(sum(OKS),'of',len(OKS),'pass')
# Copy made for Navigator_v712_source on 19 Dec 2026, on Jacques's word ("remove"): a first name used for test seats was replaced. The judge seat is now u_ypsilon (label Ypsilon); the test member of Team 8 is now Taro. Nothing else was changed.
