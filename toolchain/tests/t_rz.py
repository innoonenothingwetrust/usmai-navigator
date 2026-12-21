"""t_rz.py (v668): the Team window can be resized; the size is remembered; wide = one row per machine."""
import sys,json; sys.path.insert(0,'/home/claude/tests')
from seats import *
OKS=[]
def ok(n,c,i=''): OKS.append(bool(c)); print('PASS' if c else 'FAIL',n,'' if c else '-> '+str(i)[:500]); sys.stdout.flush()
SHOT=sys.argv[1] if len(sys.argv)>1 else ''
box=lambda pg: pg.evaluate("(()=>{const r=document.getElementById('tmpop').getBoundingClientRect(); return [Math.round(r.left),Math.round(r.top),Math.round(r.width),Math.round(r.height),Math.round(innerWidth-r.right)]})()")
with sync_playwright() as p:
    R=Room(p); tr=R.seat('trainer',owner=True,uid='u_owner'); S=[R.seat(n,uid='u_t8') for n in 'ABC']
    for s_ in S:
        s_.evaluate("document.getElementById('tmhud').click()"); s_.wait_for_timeout(500); s_.select_option('#wb-team','T8'); s_.wait_for_timeout(800); R.sync(); R.sync(); s_.evaluate("document.querySelector('[data-tmpop-x]')?.click()")
    tr.evaluate("document.getElementById('tmhud').click()"); tr.wait_for_timeout(600); tr.evaluate("document.querySelectorAll('#tmpop .tm-roster details.tm-grp').forEach(d=>d.open=true)"); tr.wait_for_timeout(300)
    b0=box(tr); ok('the trainer’s Team window opens wide (1120 px on a 1440 px screen), anchored top right', b0[2]==1120 and b0[4]>=8, b0)
    rowh=lambda: tr.evaluate("Math.round(document.querySelector('#tmpop .tm-rmach').getBoundingClientRect().height)")
    tr.evaluate("(()=>{const p=document.getElementById('tmpop'); p.style.width='380px'; p.classList.remove('tm-wide')})()"); tr.wait_for_timeout(200); h_n=rowh(); tr.evaluate("(()=>{const p=document.getElementById('tmpop'); p.style.width=''; p.classList.add('tm-wide')})()"); tr.wait_for_timeout(200)
    # drag the left edge 400 px to the left
    x,y=b0[0]+3,b0[1]+200; tr.mouse.move(x,y); cur=tr.evaluate("document.getElementById('tmpop').style.cursor"); tr.mouse.down(); tr.mouse.move(x-200,y,steps=5); tr.mouse.move(x-400,y,steps=5); tr.mouse.up(); tr.wait_for_timeout(300)
    b1=box(tr); ok('the pointer shows a resize arrow on the left edge', cur=='ew-resize', cur)
    ok('dragging the left edge widens the window to the left; the right side does not move', b1[2]>=b0[2]+150 and b1[4]==b0[4] and b1[1]==b0[1], (b0,b1))
    ok('the window is still open after the drag (the click did not close it)', tr.evaluate("!!document.getElementById('tmpop')"), '')
    h_w=rowh(); ok('wide: a machine and its selector share one row, so each machine takes less height', tr.evaluate("document.getElementById('tmpop').classList.contains('tm-wide')") and h_w<h_n, (h_n,h_w))
    if SHOT: tr.screenshot(path=SHOT+'_wide.png')
    # drag the bottom edge up
    b=box(tr); x,y=b[0]+300,b[1]+b[3]-3; tr.mouse.move(x,y); cur=tr.evaluate("document.getElementById('tmpop').style.cursor"); tr.mouse.down(); tr.mouse.move(x,y-150,steps=6); tr.mouse.up(); tr.wait_for_timeout(300)
    b2=box(tr); ok('dragging the bottom edge changes the height; the top does not move', cur=='ns-resize' and abs(b2[3]-(b[3]-150))<=3 and b2[1]==b[1], (b,b2,cur))
    ok('the content scrolls inside the window when it is shorter', tr.evaluate("(()=>{const p=document.getElementById('tmpop'); return getComputedStyle(p).overflowY})()") in ('auto','scroll'), '')
    # remembered
    tr.evaluate("document.querySelector('[data-tmpop-x]').click()"); tr.wait_for_timeout(200); tr.evaluate("document.getElementById('tmhud').click()"); tr.wait_for_timeout(600)
    b3=box(tr); ok('closed and opened again: the same size', abs(b3[2]-b2[2])<=1 and abs(b3[3]-b2[3])<=1, (b2,b3))
    tr.select_option('[data-tm-mcol]','red') if tr.evaluate("!!document.querySelector('#tmpop .tm-roster details.tm-grp[open] [data-tm-mcol]')") else None
    tr.evaluate("document.querySelectorAll('#tmpop .tm-roster details.tm-grp').forEach(d=>d.open=true)"); tr.wait_for_timeout(200); tr.select_option('[data-tm-mcol]','red'); tr.wait_for_timeout(800); R.sync()
    b4=box(tr); ok('after a change in the list (the window is rebuilt) the size is kept', abs(b4[2]-b2[2])<=1 and abs(b4[3]-b2[3])<=1, (b2,b4))
    # a control still works: Forget button and close button
    ok('controls inside still work after resizing (close button)', (tr.evaluate("document.querySelector('[data-tmpop-x]').click()"), tr.wait_for_timeout(200), not tr.evaluate("!!document.getElementById('tmpop')"))[2], '')
    # too wide is clamped
    tr.evaluate("localStorage.setItem('usm-tmpop-size', JSON.stringify({w:5000,h:5000}))"); tr.evaluate("document.getElementById('tmhud').click()"); tr.wait_for_timeout(600)
    b5=box(tr); vw,vh=tr.evaluate("[innerWidth,innerHeight]"); ok('a size larger than the screen is cut to the screen', b5[0]>=8 and b5[1]+b5[3]<=vh-7, (b5,vw,vh))
    # double-click resets
    tr.mouse.dblclick(b5[0]+3,b5[1]+200); tr.wait_for_timeout(300); b6=box(tr); ok('double-click on an edge: back to the usual size', b6[2]==1120 and tr.evaluate("localStorage.getItem('usm-tmpop-size')") is None, b6)
    # a member's own window too
    a=S[0]; a.evaluate("document.getElementById('tmhud').click()"); a.wait_for_timeout(500); ba=box(a); a.mouse.move(ba[0]+3,ba[1]+100); a.mouse.down(); a.mouse.move(ba[0]-150,ba[1]+100,steps=5); a.mouse.up(); a.wait_for_timeout(300)
    ok('a member can resize its own Team window too', abs(box(a)[2]-(ba[2]+153))<=4, (ba,box(a)))
    for s_ in R.seats: ok('no page error on '+s_.name, not s_.errs, s_.errs)
    R.close()
print(sum(OKS),'of',len(OKS),'pass')
