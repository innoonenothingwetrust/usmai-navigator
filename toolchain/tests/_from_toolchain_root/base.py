import sys, os
HERE=os.path.dirname(os.path.abspath(__file__))
NAV=os.environ.get('NAV_HTML', os.path.join(HERE,'site','index.html'))
from playwright.sync_api import sync_playwright
MOCK='''(()=>{const S=window.__S={},L=[];const snap=c=>({docs:Object.entries(S).filter(([k])=>k.startsWith(c+'/')).map(([k,v])=>({id:k.slice(c.length+1),data:()=>v}))});const fire=()=>L.forEach(f=>f());
 const db={doc:p=>({set:o=>{S[p]=JSON.parse(JSON.stringify(o));fire();return Promise.resolve()},get:()=>Promise.resolve({exists:!!S[p],data:()=>S[p]}),onSnapshot:f=>{setTimeout(()=>f({exists:!!S[p],data:()=>S[p]}),0);return()=>{}}}),collection:c=>({onSnapshot:(f)=>{const g=()=>f(snap(c));L.push(g);setTimeout(g,0);return()=>{}}})};
 window.__fire=fire; window.claude={use:()=>Promise.resolve(db)};})()'''
def page(p, w=1440, h=860):
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':w,'height':h}, device_scale_factor=1.5)
    pg.add_init_script(MOCK); pg.add_init_script(path=os.path.join(HERE,'ann.js'))
    pg.route("**fonts.g**", lambda r: r.abort())
    errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto('file://'+NAV, wait_until='commit', timeout=60000); pg.wait_for_timeout(4000)
    pg.evaluate("try{localStorage.clear()}catch(e){}")
    return b,pg,errs

def box(pg, loc):
    locs = loc if isinstance(loc, list) else [loc]
    bs = []
    for l in locs:
        bb = pg.locator(l).first.bounding_box()
        if bb: bs.append(bb)
    if not bs: return None
    x0=min(b['x'] for b in bs); y0=min(b['y'] for b in bs); x1=max(b['x']+b['width'] for b in bs); y1=max(b['y']+b['height'] for b in bs)
    return [x0,y0,x1-x0,y1-y0]

JA = os.environ.get('NAV_LANG') == 'ja'   # Japanese pictures. The scripts find their way in English; the language is switched just before the shot and back after it
# 18 Nov 2026: the switch is done IN PLACE (window.__keep: the capture copy of the page skips the full redraw), so pop-ups stay open and every element keeps its identity.
# Every box and line end is tied, in English, to the element under it; after the switch it is read again from that element, so callouts follow the Japanese layout.
def _lang(pg):
    pg.evaluate("window.__keep=true; document.getElementById('langbtn').dispatchEvent(new MouseEvent('click'))"); pg.wait_for_timeout(1500)
_TIE = r"""(its)=>{ let k=0; document.querySelectorAll('[data-cap]').forEach(e=>e.removeAttribute('data-cap'));
  const tie=(b)=>{ const cx=b[0]+b[2]/2, cy=b[1]+b[3]/2; const ov=document.getElementById('__ann'); if(ov) ov.style.display='none';
    let e=document.elementFromPoint(Math.max(1,Math.min(innerWidth-2,cx)),Math.max(1,Math.min(innerHeight-2,cy))); let best=null,bs=-1;
    for(;e&&e!==document.documentElement;e=e.parentElement){ const r=e.getBoundingClientRect(); if(!r.width||!r.height) continue;
      const ix=Math.max(0,Math.min(r.right,b[0]+b[2])-Math.max(r.left,b[0])), iy=Math.max(0,Math.min(r.bottom,b[1]+b[3])-Math.max(r.top,b[1]));
      let sc; if(!b[2]&&!b[3]){ const a=r.width*r.height; sc=(cx>=r.left&&cx<=r.right&&cy>=r.top&&cy<=r.bottom&&a>=100)?1/a:-1; } else { const A=b[2]*b[3]; sc=(ix*iy)/Math.max(1,r.width*r.height+A-ix*iy); }
      if(sc>bs){bs=sc;best=e;} }
    if(!best||(b[2]&&b[3]&&bs<0.3)) return null; const r=best.getBoundingClientRect(); const id=String(k++); best.setAttribute('data-cap-'+id,'1'); const path=(e)=>{ const seg=[]; for(;e&&e!==document.body&&e.parentElement;e=e.parentElement){ if(e.id&&/^[A-Za-z][\w-]*$/.test(e.id)&&document.querySelectorAll('#'+e.id).length===1){ seg.unshift('#'+e.id); return seg.join('>'); } seg.unshift(':scope>:nth-child('+([...e.parentElement.children].indexOf(e)+1)+')'); } return 'body>'+seg.join('>'); };
    const pth=(()=>{ const seg=[]; let e=best; for(;e&&e!==document.body&&e.parentElement;e=e.parentElement){ if(e.id&&/^[A-Za-z][\w-]*$/.test(e.id)&&document.querySelectorAll('#'+e.id).length===1){ seg.unshift('#'+e.id); return seg; } seg.unshift([...e.parentElement.children].indexOf(e)); } seg.unshift('body'); return seg; })();
    const ed=(v,a,z)=>Math.abs(v-a)<=Math.abs(v-z)?['a',v-a]:['z',v-z];
    return {id, pth, tag:best.tagName, top:r.top, x0:ed(b[0],r.left,r.right), y0:ed(b[1],r.top,r.bottom), x1:ed(b[0]+b[2],r.left,r.right), y1:ed(b[1]+b[3],r.top,r.bottom)}; };
  return its.map(it=>{ if(it.line){const [a,b,c,d]=it.line; return {l:[tie([a,b,0,0]),tie([c,d,0,0])]};} return it.box?{b:tie(it.box)}:{}; }); }"""
_UNTIE = r"""(ts)=>{ const back=(t,old)=>{ if(!t) return old; let e=document.querySelector('[data-cap-'+t.id+']'); if(!e||!e.isConnected){ e=t.pth[0]==='body'?document.body:document.querySelector(t.pth[0]); for(const i of t.pth.slice(1)){ if(!e) break; e=e.children[i]; } if(!e||e.tagName!==t.tag){ (window.__capLost=window.__capLost||[]).push(t.pth.join('/')); return old; } } const r=e.getBoundingClientRect(); if(!r.width&&!r.height) return old;
    const g=(p,a,z)=>(p[0]==='a'?a:z)+p[1]; const x0=g(t.x0,r.left,r.right), y0=g(t.y0,r.top,r.bottom), x1=g(t.x1,r.left,r.right), y1=g(t.y1,r.top,r.bottom); return [x0,y0,Math.max(0,x1-x0),Math.max(0,y1-y0)]; };
  const out=ts.map(([t,old])=>{ if(t.l){ const p=back(t.l[0],[old[0],old[1],0,0]), q=back(t.l[1],[old[2],old[3],0,0]); return [p[0],p[1],q[0],q[1]]; } return t.b?back(t.b,old):old; });
  document.querySelectorAll('*').forEach(e=>{ for(const a of [...e.attributes]) if(a.name.startsWith('data-cap-')) e.removeAttribute(a.name); }); return out; }"""
_SCROLL = r"""(ts)=>{ const done=new Set(); for(const t of ts){ if(!t) continue; const e=document.querySelector('[data-cap-'+t.id+']'); if(!e||!e.isConnected) continue;
    let sc=e.parentElement; for(;sc&&sc!==document.body;sc=sc.parentElement){ const c=getComputedStyle(sc); if(/(auto|scroll)/.test(c.overflowY)&&sc.scrollHeight>sc.clientHeight+2) break; }
    if(!sc||sc===document.body) sc=document.scrollingElement; if(done.has(sc)) continue; done.add(sc);
    const d=e.getBoundingClientRect().top-t.top; if(Math.abs(d)>1) sc.scrollTop+=d; } }"""
def shot(pg, path, items, clip=None, veil=True):
    its=[]
    for it in items:
        d=dict(it)
        if 'line' in d: its.append(d); continue
        b=box(pg, d.pop('loc')) if 'loc' in d else d.get('box')
        if not b: print('MISSING', it); continue
        d['box']=b; its.append(d)
    if JA:
        path = path.replace('v2/', 'v2_ja/'); os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
        ties = pg.evaluate(_TIE, its)
        # no hover card on screen: park the pointer, so the wait for the switch does not raise one (a mode card, a list pop-up)
        if not pg.evaluate("['mtip','mxtip','xcard','nwcard','rtcard'].some(i=>{const e=document.getElementById(i); if(!e) return false; const c=getComputedStyle(e), r=e.getBoundingClientRect(); return c.display!=='none'&&c.visibility!=='hidden'&&+c.opacity>0.05&&r.width*r.height>0})"):
            v=pg.viewport_size; pg.mouse.move(v['width']-1, v['height']-1)
            parked=True
        else: parked=False
        was = pg.evaluate("document.documentElement.lang")
        if was != 'ja': _lang(pg)
        if parked:   # a card whose timer had already started may still have come up: a small move of the pointer closes it
            v=pg.viewport_size; pg.mouse.move(v['width']-6, v['height']-6); pg.wait_for_timeout(120); pg.mouse.move(v['width']-2, v['height']-3); pg.wait_for_timeout(250)
        pg.evaluate(_SCROLL, [t.get('b') or (t.get('l') or [None])[0] for t in ties]); pg.wait_for_timeout(120)
        new = pg.evaluate(_UNTIE, [[t, (it.get('line') or it.get('box'))] for t, it in zip(ties, its)])
        lost = pg.evaluate("(()=>{const l=window.__capLost||[]; window.__capLost=[]; return l})()")
        if lost: print('LOST', os.path.basename(path), len(lost), lost[:3])
        for it, nb in zip(its, new):
            if 'line' in it: it['line'] = nb
            else: it['box'] = nb
    pg.evaluate("([its,v,n,c])=>window.__ann(its,{veil:v,numOnly:n,clip:c})", [its, bool(veil), JA, clip]); pg.wait_for_timeout(150)
    kw={'path':path}
    if clip: kw['clip']=dict(zip(['x','y','width','height'],clip))
    pg.screenshot(**kw); pg.evaluate("document.getElementById('__ann')?.remove()")
    if JA and was != 'ja': _lang(pg)

def nodebox(pg, t, idx=-1):
    r = pg.evaluate("""([t,i])=>{const g=[...document.querySelectorAll('#bdsvg .bd-n')].filter(g=>(g.dataset.bt||g.querySelector('.bd-nt').textContent.split(' ·')[0])===({VER:'AV',REP:'AR'}[t]||t));const e=g.at(i);if(!e)return null;const r=e.getBoundingClientRect();return [r.x,r.y,r.width,r.height]}""", [t, idx])
    return r
def edgebox(pg, num):
    return pg.evaluate("""n=>{const e=[...document.querySelectorAll('#bdsvg .bd-lt')].find(x=>x.textContent.startsWith(n));if(!e)return null;const r=e.getBoundingClientRect();return [r.x,r.y,r.width,r.height]}""", num)
def canvas_pt(pg, x, y):
    return pg.evaluate("""([x,y])=>{const s=document.getElementById('bdsvg'),p=s.createSVGPoint();p.x=x;p.y=y;const q=p.matrixTransform(s.getScreenCTM());return [q.x,q.y]}""", [x, y])
def drop(pg, t, x, y):
    cx, cy = canvas_pt(pg, x, y); w = pg.query_selector('#bd-wrap').bounding_box()
    pg.drag_and_drop(f'[data-bd-add="{t}"]', '#bd-wrap', target_position={'x':cx-w['x'], 'y':cy-w['y']}); pg.wait_for_timeout(250)
    return pg.inner_text('#bd-toast')
def move(pg, t, x, y):
    b = nodebox(pg, t); sx, sy = b[0]+b[2]/2, b[1]+b[3]*0.35; cx, cy = canvas_pt(pg, x, y)
    pg.mouse.move(sx, sy); pg.mouse.down(); pg.mouse.move((sx+cx)/2, (sy+cy)/2, steps=5); pg.mouse.move(cx, cy, steps=5); pg.mouse.up(); pg.wait_for_timeout(250)
    return pg.inner_text('#bd-toast')
def world(pg, t, idx=-1):
    return pg.evaluate("""([t,i])=>{const g=[...document.querySelectorAll('#bdsvg .bd-n')].filter(g=>(g.dataset.bt||g.querySelector('.bd-nt').textContent.split(' ·')[0])===({VER:'AV',REP:'AR'}[t]||t)).at(i);const m=/translate\\(([-\\d.]+),([-\\d.]+)\\)/.exec(g.getAttribute('transform'));return [+m[1],+m[2]]}""", [t, idx])
def textbox(pg, txt, scope='main'):
    return pg.evaluate("""([t,s])=>{const w=document.createTreeWalker(document.querySelector(s),NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode()){if(n.textContent.trim()===t){const r=n.parentElement.getBoundingClientRect();if(r.width>0)return [r.x,r.y,r.width,r.height]}}return null}""", [txt, scope])
def right(bb, dx=24, dy=0): return [bb[0]+bb[2]+dx, bb[1]+dy]
def below(bb, dx=0, dy=16): return [bb[0]+dx, bb[1]+bb[3]+dy]
