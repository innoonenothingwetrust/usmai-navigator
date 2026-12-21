"""probe_overflow.py [N]: on the page given by NAV_HTML (default: the test copy), white background, window 1440x900 and 1900x1000:
a sample of N PAE pages; counts the pages where lettering runs out of one of the four cards."""
import sys,os,json
N=int(sys.argv[1]) if len(sys.argv)>1 else 150; TH=sys.argv[2] if len(sys.argv)>2 else 'light'
sys.path.insert(0,'/home/claude/guide/capture'); os.chdir('/home/claude/guide/capture'); sys.argv=sys.argv[:1]+['__none__']
import c_1109 as C
from base import *
LOOK="""()=>{const f=document.querySelector('#detail .flow'); if(!f) return null;
  return [...f.querySelectorAll(':scope > .el')].map(e=>{const r=e.getBoundingClientRect(); let out=[]; const w=document.createTreeWalker(e,NodeFilter.SHOW_TEXT); let n;
    while(n=w.nextNode()){ if(!n.nodeValue.trim()) continue; const rg=document.createRange(); rg.selectNodeContents(n); for(const q of rg.getClientRects()){ if(q.width<1) continue; if(q.right>r.right+0.5||q.left<r.left-0.5||q.bottom>r.bottom+0.5) { out.push(n.nodeValue.trim().slice(0,30)); break; } } }
    return [Math.round(r.width), out]})}"""
with sync_playwright() as p:
    for W,H in ((1440,900),(1900,1000)):
        b=p.chromium.launch(); pg=b.new_page(viewport={'width':W,'height':H})
        pg.add_init_script(MOCK); pg.add_init_script(C.OWNER); pg.route("**fonts.g**", lambda r: r.abort())
        pg.goto('file://'+NAV, wait_until='commit', timeout=60000); pg.wait_for_timeout(3500); pg.evaluate("try{localStorage.clear()}catch(e){}")
        pg.evaluate("(t)=>{try{localStorage.setItem('usm-pae-explorer-theme',t)}catch(e){}}",TH); pg.reload(wait_until='commit'); pg.wait_for_timeout(3300)
        ids=pg.evaluate("JSON.parse(document.getElementById('data').textContent).paes.map(p=>p.id)"); step=max(1,len(ids)//N); S=ids[::step][:N]
        bad=[]; widths=set()
        for i in S:
            pg.evaluate("(h)=>{location.hash=h}",'#'+i); pg.wait_for_timeout(140)
            r=pg.evaluate(LOOK)
            if not r: continue
            widths.add(r[0][0])
            o=[x for c in r for x in c[1]]
            if o: bad.append((i,o[:3]))
        print(pg.evaluate("(document.documentElement.innerHTML.match(/build (v\\d+)/)||[])[1]"), f'{W}x{H}', TH, 'PAE pages looked at:',len(S),' card widths:',sorted(widths),' pages with lettering out of a card:',len(bad))
        for x in bad[:6]: print('    ',x)
        b.close()
