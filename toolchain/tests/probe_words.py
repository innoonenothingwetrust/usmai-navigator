"""probe_words.py: the widest words in the four statements of every PAE, measured in the page's own font at 16 px and 20 px."""
import sys,os,json
sys.path.insert(0,'/home/claude/guide/capture'); os.chdir('/home/claude/guide/capture'); sys.argv=sys.argv[:1]+['__none__']
import c_1109 as C
from base import *
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1440,'height':900})
    pg.add_init_script(MOCK); pg.add_init_script(C.OWNER); pg.route("**fonts.g**", lambda r: r.abort())
    pg.goto('file://'+NAV, wait_until='commit', timeout=60000); pg.wait_for_timeout(3500)
    pg.evaluate("location.hash='#PAE-CA-0105'"); pg.wait_for_timeout(1500)
    r=pg.evaluate("""(()=>{const D=JSON.parse(document.getElementById('data').textContent); const v=document.querySelector('#detail .flow .val'); const cs=getComputedStyle(v);
      const c=document.createElement('canvas').getContext('2d'); const fam=cs.fontFamily; const W={};
      const words=new Map(); for(const p of D.paes) for(const f of ['gold','red','blue','orange']) for(const w of String(p[f]||'').split(/[\\s]+/)) { for(const part of w.split(/(?<=[-\\/])/)) if(part) words.set(part,(words.get(part)||0)+1); }
      const out=[]; for(const [w,n] of words){ c.font='500 20px '+fam; const a=c.measureText(w).width; c.font='500 16px '+fam; const b2=c.measureText(w).width; out.push([w,n,Math.round(a),Math.round(b2)]); }
      out.sort((x,y)=>y[2]-x[2]); return {fam, weight:cs.fontWeight, n:D.paes.length, words:words.size, top:out.slice(0,25), over99at16:out.filter(x=>x[3]>99).length, over99at16paes:D.paes.filter(p=>['gold','red','blue','orange'].some(f=>String(p[f]||'').split(/\\s+/).some(w=>{c.font='500 16px '+fam; return c.measureText(w).width>99}))).length}})()""")
    print('font',r['fam'][:80],'weight',r['weight'],'PAEs',r['n'],'distinct words',r['words'])
    print('words wider than 99 px at 16 px (the card of a 1440 px window):',r['over99at16'],' PAEs with such a word:',r['over99at16paes'])
    for w in r['top']: print('  %-34s used %4d  20px: %3d px   16px: %3d px'%tuple(w))
    b.close()
