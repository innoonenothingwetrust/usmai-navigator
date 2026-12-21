"""t_less.py (v672): Less space is the opposite of Make space."""
import sys,os,re,json,math; sys.path.insert(0,'/home/claude/guide/capture'); sys.argv=sys.argv[:1]+['__none__']
import c_1109 as C
from base import *
OKS=[]
def ok(n,c,i=''): OKS.append(bool(c)); print('PASS' if c else 'FAIL',n,'' if c else '-> '+str(i)[:500]); sys.stdout.flush()
nodes=lambda pg: pg.evaluate("(JSON.parse(localStorage.getItem('usm-build')||'{}').nodes||[]).map(n=>[n.id,n.x,n.y])")
def span(N): xs=[n[1] for n in N]; ys=[n[2] for n in N]; return (max(xs)-min(xs), max(ys)-min(ys))
def dmin(N): return min(math.hypot(a[1]-b[1],a[2]-b[2]) for i,a in enumerate(N) for b in N[i+1:])
click=lambda pg,k: (pg.evaluate("(k)=>document.querySelector('[data-bd-grow=\"'+k+'\"]').click()",k), pg.wait_for_timeout(500))
with sync_playwright() as p:
    b,pg,errs=C.fresh(p); C.open_build_model(pg)
    n0=nodes(pg); s0=span(n0)
    ok('the canvas has Make space and Less space', pg.evaluate("!!document.querySelector('[data-bd-grow=\"space\"]') && !!document.querySelector('[data-bd-grow=\"less\"]')"), '')
    click(pg,'space'); n1=nodes(pg); s1=span(n1); ok('Make space widens the layout by about a third', abs(s1[0]/s0[0]-1.35)<0.02 and abs(s1[1]/s0[1]-1.35)<0.02, (s0,s1))
    click(pg,'less'); n2=nodes(pg); s2=span(n2); t=pg.inner_text('#bd-toast')
    ok('Less space brings every icon back to where it stood among the others (within a rounding step)', abs(s2[0]-s0[0])<=3 and abs(s2[1]-s0[1])<=3 and (lambda A,B: all(abs((a[1]-A[0][1])-(b[1]-B[0][1]))<=3 and abs((a[2]-A[0][2])-(b[2]-B[0][2]))<=3 for a,b in zip(A,B)))(sorted(n0),sorted(n2)), (s0,s2))
    ok('it says what it did', 'Less space' in t and 'Ctrl+Z' in t, t)
    order=lambda N,ax: [n[0] for n in sorted(N,key=lambda n:(n[ax],n[0]))]
    ok('every icon keeps its place: same order left to right and top to bottom', order(n0,1)==order(n2,1) and order(n0,2)==order(n2,2), '')
    k=0
    while k<12:
        before=nodes(pg); click(pg,'less'); after=nodes(pg); k+=1
        if before==after: break
    t=pg.inner_text('#bd-toast'); nf=nodes(pg)
    ok('pressed again and again it stops before icons sit on each other, and says so', k<12 and dmin(nf)>=118 and 'as close as they can be' in t, (k,dmin(nf),t))
    pg.keyboard.press('Control+z'); pg.wait_for_timeout(500); nu=nodes(pg); ok('Ctrl+Z takes back one step of Less space', span(nu)[0]>span(nf)[0], (span(nf),span(nu)))
    ok('Trim space, when shown, explains that it does not move the icons', pg.evaluate("(()=>{const e=document.querySelector('[data-bd-grow=\"fit\"]'); return !e || /does not move the icons/.test(e.title)})()"), '')
    ok('no page error', not errs, errs[:2]); b.close()
print(sum(OKS),'of',len(OKS),'pass')
