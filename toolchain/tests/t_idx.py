"""t_idx.py (v673): every icon carries its own number, computed from the drawing."""
import sys,os,re,json; sys.path.insert(0,'/home/claude/guide/capture'); sys.argv=sys.argv[:1]+['__none__']
import c_1109 as C
from base import *
OKS=[]
def ok(n,c,i=''): OKS.append(bool(c)); print('PASS' if c else 'FAIL',n,'' if c else '-> '+str(i)[:700]); sys.stdout.flush()
SHOT=os.environ.get('SHOT','')
N=[(1,'DS',560,70),(2,'VPr',300,200),(3,'VPr',760,200),(12,'VPr',1080,200),(4,'VPr.1',180,340),(5,'VPr.1',420,340),(6,'VPr.1',760,340),(13,'VPr.1.1',100,480),(14,'VPr.1.1',260,480),
   (7,'VA',420,500),(8,'VA',760,500),(15,'VC',640,640),(16,'VD',760,640),(17,'VH',880,640),(9,'VPe',1080,340),(10,'VPe',1080,500),(11,'TV',1080,70),(18,'VC',1080,640)]
E_=[(1,2,'⊂'),(1,3,'⊂'),(1,12,'⊂'),(2,4,'⊃'),(2,5,'⊃'),(3,6,'⊃'),(4,13,'⊃'),(4,14,'⊃'),(7,5,'1.1'),(8,6,'1.1'),(8,15,'⊃'),(8,16,'⊃'),(8,17,'⊃'),(9,6,'1.2'),(10,16,'1.3')]
M={"nodes":[{"id":i,"t":t,"label":"","x":x,"y":y} for i,t,x,y in N],"edges":[{"id":40+k,"f":f,"t":t,"n":n} for k,(f,t,n) in enumerate(E_)],"seq":80,"title":"","frozen":False,"vb":None}
codes=lambda pg: pg.evaluate("Object.fromEntries([...document.querySelectorAll('#bdsvg .bd-n')].map(g=>[g.dataset.bdN,g.dataset.bx]))")
shown=lambda pg: pg.evaluate("Object.fromEntries([...document.querySelectorAll('#bdsvg .bd-n')].map(g=>[g.dataset.bdN,g.querySelector('.bd-nt').textContent.trim()]))")
WANT={'1':'DS','2':'VPr 1','3':'VPr 2','12':'VPr 3','4':'VPr 1.1','5':'VPr 1.2','6':'VPr 2.1','13':'VPr 1.1.1','14':'VPr 1.1.2','7':'VA 1','8':'VA 2','15':'VC 2','16':'VD 2','17':'VH 2','9':'VPe 1','10':'VPe 2','11':'TV 1','18':'VC'}
with sync_playwright() as p:
    b,pg,errs=C.fresh(p); C.seed_model(pg,'usm-build',M); pg.evaluate("localStorage.setItem('usm-chk-open','0'); localStorage.setItem('usm-pae-explorer-bctx','fintech')"); C.reload(pg); pg.click('#m-build'); pg.wait_for_timeout(900)
    c=codes(pg); ok('every icon has its number: VPr 1, 2, 3 · VPr 1.1, 1.2, 2.1 · VPr 1.1.1, 1.1.2 · VA 1, 2 · VC/VD/VH 2 · VPe 1, 2', c==WANT, {k:(c.get(k),v) for k,v in WANT.items() if c.get(k)!=v})
    s=shown(pg); ok('the number is what is written on the canvas', all(s[k].split(' ·')[0]==v for k,v in WANT.items()), {k:(s.get(k),v) for k,v in WANT.items() if s.get(k,'').split(' ·')[0]!=v})
    ok('a component not yet attached to an asset has no number', c['18']=='VC', c['18'])
    over=pg.evaluate("[...document.querySelectorAll('#bdsvg .bd-n')].map(g=>{const t=g.querySelector('.bd-nt.bd-in'); if(!t) return null; const a=t.getBBox(); return [g.dataset.bx, Math.round(a.width)]}).filter(Boolean)")
    ok('a code written inside a shape stays inside it (under 52 px wide)', all(w<=52 for _,w in over), over)
    if SHOT: pg.screenshot(path=SHOT+'_canvas.png')
    pg.evaluate("document.getElementById('bd-isspill')?.click()"); pg.wait_for_timeout(700); it=pg.evaluate("document.querySelector('#bd-grid .bd-side').innerText")
    ok('Issues names each icon by its number ("VPr 1.1.1", "VC 2", "VA 1")', all(x in it for x in ('VPr 1.1.1','VPr 1.2','VC 2','VH 2')), it[:900])
    if SHOT: pg.screenshot(path=SHOT+'_issues.png')
    pg.evaluate("document.getElementById('bd-isspill')?.click()"); pg.wait_for_timeout(300)
    pg.evaluate("document.getElementById('bd-chkpill').click()"); pg.wait_for_timeout(500); ct=pg.evaluate("document.querySelector('#bd-grid .bd-side').innerText")
    ok('Check and the story use the numbers too', ('TV 1 is not linked' in ct), ct[:900])
    if SHOT: pg.screenshot(path=SHOT+'_check.png')
    pg.evaluate("document.getElementById('bd-chkpill').click()"); pg.wait_for_timeout(300)
    # delete VPr 2 (id 3): VPr 3 becomes VPr 2; its sub-process loses its parent and its number
    box=pg.evaluate("(()=>{const r=document.querySelector('#bdsvg [data-bd-n=\"3\"] .bd-hit').getBoundingClientRect(); return [r.x+r.width/2,r.y+r.height/2]})()"); pg.mouse.click(box[0],box[1]); pg.wait_for_timeout(400); pg.keyboard.press('Delete'); pg.wait_for_timeout(700)
    d=codes(pg); ok('delete VPr 2: the later process closes the gap (VPr 3 becomes VPr 2), the others keep theirs', '3' not in d and d.get('12')=='VPr 2' and d.get('2')=='VPr 1' and d.get('4')=='VPr 1.1', d)
    ok('its sub-process, now without a parent, shows its level again (VPr.1) until it is attached', d.get('6')=='VPr.1', d.get('6'))
    pg.keyboard.press('Control+z'); pg.wait_for_timeout(700); u=codes(pg); ok('Undo brings every number back', u==WANT, {k:(u.get(k),v) for k,v in WANT.items() if u.get(k)!=v})
    # delete an asset: its components lose the number, the other asset closes the gap
    box=pg.evaluate("(()=>{const r=document.querySelector('#bdsvg [data-bd-n=\"7\"] .bd-hit').getBoundingClientRect(); return [r.x+r.width/2,r.y+r.height/2]})()"); pg.mouse.click(box[0],box[1]); pg.wait_for_timeout(400); pg.keyboard.press('Delete'); pg.wait_for_timeout(700)
    d=codes(pg); ok('delete VA 1: VA 2 becomes VA 1 and its code, data and hardware follow (VC 1, VD 1, VH 1)', d.get('8')=='VA 1' and d.get('15')=='VC 1' and d.get('16')=='VD 1' and d.get('17')=='VH 1', d)
    pg.keyboard.press('Control+z'); pg.wait_for_timeout(700); ok('Undo again restores', codes(pg)==WANT)
    saved=pg.evaluate("JSON.stringify(JSON.parse(localStorage.getItem('usm-build')).nodes[1])"); ok('nothing new is saved in the project (the number is computed)', 'VPr 1' not in saved and '_ix' not in saved, saved)
    # Japanese
    pg.evaluate("(()=>{const b=[...document.querySelectorAll('button')].find(b=>b.textContent.trim()==='日本語'||b.dataset.lang==='ja'); if(b) b.click()})()"); pg.wait_for_timeout(1500)
    j=shown(pg); ok('in Japanese the numbers are the same', all(j[k].split(' ·')[0]==v for k,v in WANT.items()), {k:j.get(k) for k in WANT if j.get(k,'').split(' ·')[0]!=WANT[k]})
    if SHOT: pg.screenshot(path=SHOT+'_ja.png')
    ok('no page error', not errs, errs[:2]); b.close()
print(f"\n{sum(OKS)}/{len(OKS)}"); sys.exit(0 if all(OKS) else 1)
