"""t_k694.py (v694): every title keeps its USM colour on black; the card beside the Network view carries icons."""
import sys; sys.path.insert(0,'/home/claude/tests')
from seats import *
OKS=[]
def ok(n,c,d=''): OKS.append(bool(c)); print(('PASS ' if c else 'FAIL ')+n+('' if c else '  :: '+str(d)[:300]))
RED,BLUE,GOLD='rgb(192, 0, 0)','rgb(0, 0, 255)','rgb(255, 192, 0)'
col=lambda pg,sel: pg.evaluate("(s)=>{const e=document.querySelector(s); return e?getComputedStyle(e).color:'none'}",sel)
with sync_playwright() as p:
    R=Room(p); pg=R.seat('trainer',owner=True,uid='u_owner',w=1500,h=1000)
    for th in ('dark','light'):
        pg.evaluate("(t)=>document.documentElement.setAttribute('data-theme',t)",th)
        pg.evaluate("document.getElementById('m-threats').click()"); pg.wait_for_timeout(900)
        ok(f'{th}: Threat Registry: panel heading and family headings are red', col(pg,'#h-thr')==RED and col(pg,'#classes .fam-h')==RED, (col(pg,'#h-thr'),col(pg,'#classes .fam-h')))
        ok(f'{th}: matrix: family headings red, security-element group heading blue', col(pg,'.map thead .fam th[scope=colgroup]')==RED and col(pg,'.map tr.gh.sec th')==BLUE, (col(pg,'.map thead .fam th[scope=colgroup]'),col(pg,'.map tr.gh.sec th')))
        pg.evaluate("document.querySelector('#classes .stage[data-thr=\"EX\"]').click()"); pg.wait_for_timeout(900)
        ok(f'{th}: title "Targets exposed to <threat>": gold and red', col(pg,'h3.req .c-gold')==GOLD and col(pg,'h3.req .c-red')==RED, (col(pg,'h3.req .c-gold'),col(pg,'h3.req .c-red')))
        pg.evaluate("document.querySelector('#classes .stage[data-thr=\"\"]').click()"); pg.wait_for_timeout(400)
        pg.evaluate("document.querySelector('#targets .chip[data-tgt=\"GOV.RK\"]').click()"); pg.wait_for_timeout(900)
        ok(f'{th}: title "Threats to <security element>": red and blue', col(pg,'h3.req .c-red')==RED and col(pg,'h3.req .c-blue')==BLUE, (col(pg,'h3.req .c-red'),col(pg,'h3.req .c-blue')))
        pg.evaluate("document.querySelector('#targets .chip.all, #targets .chip[data-tgt=\"\"]')?.click()"); pg.wait_for_timeout(300)
        pg.evaluate("document.getElementById('m-chains').click()"); pg.wait_for_timeout(900)
        ok(f'{th}: Expressions: panel heading and group headings are blue', col(pg,'#h-chain')==BLUE and col(pg,'#chains .layer-h')==BLUE, (col(pg,'#h-chain'),col(pg,'#chains .layer-h')))
        ok(f'{th}: list names keep the text colour (v693)', pg.evaluate("(()=>{const e=document.querySelector('#chains .chip:not([aria-pressed=\"true\"]) .t.li-t'); return getComputedStyle(e).color===getComputedStyle(document.body).color})()"))
    pg.evaluate("document.documentElement.setAttribute('data-theme','dark')"); pg.evaluate("document.getElementById('m-graph').click()"); pg.wait_for_timeout(900)
    pg.evaluate("document.querySelectorAll('#gstart .layer-h[aria-expanded=\"false\"]').forEach(b=>b.click())"); pg.wait_for_timeout(300)
    pg.evaluate("[...document.querySelectorAll('#gstart [data-gk]')].find(x=>/^TC:/.test(x.dataset.gk)).click()"); pg.wait_for_timeout(1000)
    pg.evaluate("[...document.querySelectorAll('button')].find(x=>x.innerText.trim()=='Network').click()"); pg.wait_for_timeout(2500)
    box=pg.evaluate("(()=>{const g=[...document.querySelectorAll('svg g')].find(g=>/^TC:/.test(g.dataset.k||'')); const r=g.getBoundingClientRect(); return [r.x+r.width/2,r.y+r.height/2]})()"); pg.mouse.click(box[0],box[1]); pg.wait_for_timeout(900)
    n=pg.evaluate("[document.querySelectorAll('.nwc-r').length, document.querySelectorAll('.nwc-r .nwc-ro .gly').length, !!document.querySelector('.nwc-k .gly'), getComputedStyle(document.querySelector('.nwc-h')).color]")
    ok('Network card: icon in the heading line and on every linked row; the name is red', n[0]>3 and n[0]==n[1] and n[2] and n[3]==RED, n)
    print('errs',pg.errs[:3]); ok('no page error', not pg.errs); R.close()
print(f'\n{sum(OKS)} of {len(OKS)} passed'); sys.exit(0 if all(OKS) else 1)
