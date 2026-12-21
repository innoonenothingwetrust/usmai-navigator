"""probe704e.py PAGE...: how long the list under the Graph's search box takes to answer one keystroke (ms), for each page given."""
import sys, json; sys.path.insert(0, '/home/claude/tests')
import seats
from seats import *
with sync_playwright() as p:
    for NAVF in sys.argv[1:]:
        seats.NAV = NAVF; R = Room(p); pg = R.seat('trainer', owner=True, uid='u_owner', w=1440, h=900)
        build = pg.evaluate("(document.documentElement.innerHTML.match(/build (v\\d+)/)||[])[1]")
        pg.evaluate("document.getElementById('m-graph').click()"); pg.wait_for_timeout(1800)
        r = pg.evaluate("""async ()=>{const q=document.getElementById('q'), sug=document.getElementById('sug'), out=[];
          const one=(v)=>new Promise(res=>{ let t0=0, done=false; const mo=new MutationObserver(()=>{ if(done) return; done=true; mo.disconnect(); res(performance.now()-t0) }); mo.observe(sug,{childList:true,subtree:true,characterData:true,attributes:true}); q.value=v; t0=performance.now(); q.dispatchEvent(new Event('input',{bubbles:true})); setTimeout(()=>{ if(!done){done=true; mo.disconnect(); res(-1)} }, 1500) });
          for (const W of ['encryption','access control','backup','se','ransomware data']) { for (let i=1;i<=W.length;i++){ const d=await one(W.slice(0,i)); out.push([W.slice(0,i), +d.toFixed(1)]); await new Promise(r=>setTimeout(r,120)); } }
          return out}""")
        ts = [x[1] for x in r if x[1] >= 0]; ts2 = sorted(ts)
        print(build, '| keystrokes', len(ts), '| median', ts2[len(ts2)//2], 'ms | worst', ts2[-1], 'ms', [x for x in r if x[1] == ts2[-1]][:1], '| first', r[0], '| over 50 ms:', [x for x in r if x[1] > 50][:6])
        R.close()
