"""scan_dark.py: on the dark background, list every visible text still drawn in pure blue (HTML colour or SVG fill), grouped by tag.class, over a wide set of views. usage: scan_dark.py [n_paes]"""
import json,re,sys
from playwright.sync_api import sync_playwright
NP=int(sys.argv[1]) if len(sys.argv)>1 else 12
s=open('/home/claude/proj/v664.html',encoding='utf8').read()
ids=json.load(open('/tmp/paeids.json')); ids=ids[::max(1,len(ids)//NP)][:NP]
games=sorted(set(re.findall(r"\{\s*id:'([A-Z]\d[\w-]*)'",s)))[::6]
SCAN="""()=>{const o={};const B=window.__scanCol||'rgb(0, 0, 255)';document.querySelectorAll('body *').forEach(e=>{const own=[...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim());if(!own)return;const r=e.getBoundingClientRect();if(!r.width||!r.height)return;const c=getComputedStyle(e);if(c.visibility==='hidden'||c.display==='none')return;const svg=e instanceof SVGElement;const col=svg?c.fill:c.color;if(col!==B)return;const cl=(e.className&&e.className.baseVal!==undefined?e.className.baseVal:e.className)||'';const pc=e.parentNode&&e.parentNode.className?(e.parentNode.className.baseVal!==undefined?e.parentNode.className.baseVal:e.parentNode.className):'';const key=e.tagName.toLowerCase()+'.'+cl+' < '+String(pc).slice(0,40);if(!o[key])o[key]=[0,e.textContent.trim().slice(0,28),Math.round(parseFloat(c.fontSize))];o[key][0]++});return o}"""
tot={}
def add(view,res):
    for k,v in res.items():
        t=tot.setdefault(k,[0,v[1],v[2],view]); t[0]+=v[0]
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1500,'height':950}); errs=[]; pg.on('pageerror',lambda e: errs.append(str(e)[:160])); pg.on('dialog',lambda d:d.accept())
    import os
    if os.environ.get('SCANCOL'): pg.add_init_script('window.__scanCol=%r' % os.environ['SCANCOL'])
    pg.route("**fonts.g**",lambda r:r.abort()); pg.goto('file:///home/claude/site/index.html',wait_until='commit'); pg.wait_for_selector('#m-work',state='attached',timeout=60000); pg.wait_for_timeout(2500)
    D="document.documentElement.dataset.theme='dark'"; pg.evaluate(D)
    for i in ids:
        pg.evaluate("location.hash=%s"%json.dumps('#'+(i if i.startswith('PAE-') else 'PAE-'+i))); pg.wait_for_timeout(350); add('pae',pg.evaluate(SCAN))
    for g in games:
        pg.evaluate("location.hash=%s"%json.dumps('#game-'+g)); pg.wait_for_timeout(350); add('game',pg.evaluate(SCAN))
    for m in ('m-work','m-chains','m-threats','m-graph','m-build','m-theory','m-manual','m-cases','m-games'):
        pg.evaluate("document.getElementById('%s').click()"%m); pg.wait_for_timeout(1300); pg.evaluate(D); add(m,pg.evaluate(SCAN))
    pg.evaluate("document.getElementById('m-work').click()"); pg.wait_for_timeout(600)
    for src in ['thr','ctl','fw','chain','tgt']:
        pg.click(f'[data-wb-src="{src}"]'); pg.wait_for_timeout(500); add('wb-'+src,pg.evaluate(SCAN))
    pg.evaluate("document.getElementById('m-bia').click()"); pg.wait_for_timeout(700); pg.select_option('[data-wkx=\"pick\"]','bank|3'); pg.wait_for_timeout(1200)
    for st in ['A1','A2','A3','B','C','P']:
        pg.evaluate("s=>{const e=[...document.querySelectorAll('.bia-tab,[data-bia-step]')].find(x=>x.textContent.trim().startsWith(s));if(e)e.click()}",st); pg.wait_for_timeout(800); add('bia-'+st,pg.evaluate(SCAN))
    pg.evaluate("const e=document.querySelector('[data-bia-act=\"excv\"],[data-wkx=\"canvas\"]'); if(e) e.click()"); pg.wait_for_timeout(1200); add('ex-canvas',pg.evaluate(SCAN))
    pg.evaluate("const e=document.querySelector('.tmhud'); if(e) e.click()"); pg.wait_for_timeout(600); add('team',pg.evaluate(SCAN))
    print('errors',errs[:3]); b.close()
for k,v in sorted(tot.items(),key=lambda x:-x[1][0]): print(f"{v[0]:5d}  {k[:70]:70s} | {v[1]!r} {v[2]}px @{v[3]}")
print('GROUPS',len(tot),'TOTAL',sum(v[0] for v in tot.values()))
