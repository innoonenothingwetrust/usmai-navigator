"""probe_top701.py [PICDIR]: at a laptop window (1440 x 900), where does "＋ Add a Digital System" put the Digital System, and do the canvas buttons
   (Make space, Less space, See everything, zoom; ▲+ and ◀+) cover it? Three drawings with no Digital System: the top Value Processes in a row near
   the top edge, in a column near the left edge (as the example projects are drawn), and in a row with room above. Prints the model position, the
   canvas area, and for the Digital System its box on the screen and the buttons that overlap it."""
import sys,os,json,re
PIC=sys.argv[1] if len(sys.argv)>1 else None
sys.path.insert(0,'/home/claude/guide/capture'); os.chdir('/home/claude/guide/capture'); sys.argv=sys.argv[:1]+['__none__']
import c_1109 as C
from base import *
src=open('/home/claude/tests/shot701.py',encoding='utf8').read(); exec(src[src.index('src=open('):src.index('with sync_playwright() as p:')])
def turned(m):   # the same drawing turned: the root at the left, the tree to the right
    m=json.loads(json.dumps(m))
    for n in m['nodes']: n['x'],n['y']=round(150+(n['y']-190)*2.2),round(80+(n['x']-60)*0.54)
    return m
def lowered(m):  # the same drawing on a taller canvas, 240 lower
    m=json.loads(json.dumps(m)); m['vb']={'x':0,'y':0,'w':1200,'h':960}
    for n in m['nodes']: n['y']+=240
    return m
RD="""(()=>{const svg=document.getElementById('bdsvg'); if(!svg) return null;
  const box=(e)=>{const r=e.getBoundingClientRect(); return [Math.round(r.left),Math.round(r.top),Math.round(r.right),Math.round(r.bottom)]};
  const vis=[...document.querySelectorAll('.bd-fits button, [data-bd-grow]')].filter(e=>e.offsetParent).map(e=>({t:e.textContent.trim().slice(0,18),b:box(e)}));
  const ds=[...document.querySelectorAll('g.bd-n')].filter(g=>/Digital System/.test(g.getAttribute('aria-label')||'')).map(g=>({id:g.getAttribute('data-bd-n'),b:box(g)}));
  const sc=document.getElementById('bd-scroll'); return {vb:svg.getAttribute('viewBox'), svg:box(svg), sc:sc?box(sc):null, vis, ds}})()"""
def report(tag,pg):
    r=pg.evaluate(RD); m=pg.evaluate("JSON.parse(localStorage.getItem('usm-work')||'{}')"); d=[n for n in m['nodes'] if n['t']=='DS']
    for x in r['ds']:
        hit=[k['t'] for k in r['vis'] if not (k['b'][2]<=x['b'][0] or k['b'][0]>=x['b'][2] or k['b'][3]<=x['b'][1] or k['b'][1]>=x['b'][3])]
        inside=r['sc'] and x['b'][0]>=r['sc'][0] and x['b'][2]<=r['sc'][2] and x['b'][1]>=r['sc'][1] and x['b'][3]<=r['sc'][3]
        print(f"  {tag}: model {[(n['x'],n['y']) for n in d]} vb {m.get('vb')} · on screen {x['b']} in the canvas area {r['sc']}: {'inside' if inside else 'OUTSIDE'} · {'COVERED by '+', '.join(hit) if hit else 'clear of every button'}")
    return r
with sync_playwright() as p:
    b,pg,errs=C.fresh(p,owner=True,w=1440,h=900)
    for name,m,rx in (('row near the top',NODS_,r'\(Deliver orders\) is not composed'),('column near the left',turned(NODS_),r'\(Deliver orders\) is not composed'),('row with room above',lowered(NODS_),r'\(Deliver orders\) is not composed')):
        load(pg,m); brief_off(pg); line(pg,rx); press(pg,'[data-bd-issdo^="newds|"]'); pg.wait_for_timeout(500); print(name, tab(pg), prog(pg))
        report('selected',pg)
        if PIC: toast_off(pg); pg.mouse.move(700,895); pg.screenshot(path=os.path.join(PIC,'top_'+name.replace(' ','_')+'.png'))
        press(pg,'[data-bd-act="desel"]'); report('deselected',pg)
    print('errors',errs[:2]); b.close()
