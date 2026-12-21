"""t_e2e.py: end-to-end run of the Navigator, 18 Nov 2026. Every link kind and every screen that can be reached without several signed-in seats.
usage: t_e2e.py [files pae threats graph chains games build theory manual work bia ja]"""
import sys, re, os, json, time
ALL='files pae threats graph chains games build theory manual work bia ja'.split(); WHAT=sys.argv[1:] or ALL
sys.path.insert(0,'/home/claude/guide/capture'); sys.argv=sys.argv[:1]+['__none__']
import json as _json; MAN_FIGS=_json.load(open('/home/claude/tests/manual_edition.json',encoding='utf8'))['figs']   # the edition of the Manual in the site (4 Dec 2026: 111 pictures)
import c_1109 as C
from base import *
SITE='/home/claude/site'; NAV='file://'+C.NAV; R=[]
def ok(n,c,info=''):
    R.append((n,bool(c))); print('PASS' if c else 'FAIL',n,'' if c else str(info)[:500]); sys.stdout.flush()
src=open(C.NAV,encoding='utf8').read()
d=src[src.index('<script id="data" type="application/json">')+42:]; D=json.loads(d[:d.index('</script>')])
def new(p,owner=True):
    b,pg,errs=C.fresh(p,owner=owner); pg.on('dialog',lambda x:x.accept()); pg.on('console',lambda m: errs.append('console: '+m.text[:160]) if m.type=='error' and 'net::ERR' not in m.text and 'fonts.g' not in m.text else None); return b,pg,errs
head=lambda pg: pg.evaluate("(document.querySelector('main h1,main h2,main h3,main .req')||{}).textContent||''")
# click every visible element carrying an attribute, one after the other, looking the list up again each time (the page redraws)
CLK="""async ([sel,max,wait])=>{ const vis=e=>e.getBoundingClientRect().width>0; let n=0, bad=[]; const tot=[...document.querySelectorAll(sel)].filter(vis).length;
  for(let i=0;i<Math.min(tot,max);i++){ const els=[...document.querySelectorAll(sel)].filter(vis); const e=els[i]; if(!e) break; try{ e.click(); n++; }catch(x){ bad.push(String(x).slice(0,80)); } await new Promise(r=>setTimeout(r,wait)); if(!document.querySelector('main')||document.querySelector('main').innerText.trim().length<20) bad.push('empty after '+i); }
  return [tot,n,bad.slice(0,5)]; }"""
with sync_playwright() as p:
    if 'files' in WHAT:
        refs=set(re.findall(r'''(?:src|href)=["']((?:figures|modules|papers)/[^"'#?]+)''',src))|set(re.findall(r'''["'`]((?:figures|modules|papers)/[A-Za-z0-9_./-]+\.(?:png|jpg|webp|js|html|pdf))["'`]''',src))
        for f in os.listdir(SITE+'/modules'):
            if f.endswith('.js'): refs|={'modules/'+x for x in re.findall(r'(m\d+\.(?:en|ja)-\d+\.webp)',open(SITE+'/modules/'+f,encoding='utf8').read())}
        for f in os.listdir(SITE+'/papers'):
            if f.endswith('.html'): refs|={os.path.normpath('papers/'+x) for x in re.findall(r'<img[^>]+src="([^"]+)"',open(SITE+'/papers/'+f,encoding='utf8').read()) if not x.startswith(('http','data:'))}
        refs={r for r in refs if '${' not in r}; miss=sorted(r for r in refs if not os.path.exists(SITE+'/'+r)); ok('Files: every figure, module strip, paper and guide picture the page refers to exists (%d references)'%len(refs), not miss and len(refs)>300, miss[:8])
        pub={os.path.relpath(os.path.join(r,f),SITE) for r,_,fs in os.walk(SITE) for f in fs if not f.startswith(('_probe','index'))}
        ext=sorted(set(re.findall(r'https?://[^\s"\'<>)]+',src))-set()); print('   external addresses in the page (not fetched from here):',len(ext),[e for e in ext if 'w3.org' not in e][:8])
    if 'pae' in WHAT:
        b,pg,errs=new(p); ids=[x['id'] for x in D['paes']]
        res=pg.evaluate("""async (ids)=>{ let bad=[]; for(const id of ids){ location.hash='#'+id; await new Promise(r=>setTimeout(r,35)); const t=document.querySelector('main').innerText; if(!t.includes(id.replace('PAE-',''))) { await new Promise(r=>setTimeout(r,250)); if(!document.querySelector('main').innerText.includes(id.replace('PAE-',''))) bad.push(id); } } return bad; }""",ids)
        ok('Links: all %d PAE links open their PAE page (in an open tab)'%len(ids), not res and not errs, (res[:6],errs[:2])); errs.clear()
        res=pg.evaluate(CLK,['[data-bdpae]',1,900]); t=pg.evaluate("document.body.innerText"); ok('PAE page: Build this PAE draws an end-to-end PAE', 'end-to-end PAE' in t and not errs, errs[:2]); b.close()
    if 'threats' in WHAT:
        b,pg,errs=new(p); tg=[t['code'] for g in D['targetGroups'] for t in g['targets']]; tc=[c['code'] for f in D['threatFamilies'] for c in f['classes']]
        hs=['#threats-%s-'%t for t in tg]+['#threats--%s'%c for c in tc]+['#threats-%s-%s'%(t,c) for i,t in enumerate(tg) for j,c in enumerate(tc) if (i*7+j*3)%5==0]
        res=pg.evaluate("""async (hs)=>{ let bad=[]; for(const h of hs){ location.hash=h; await new Promise(r=>setTimeout(r,60)); const m=document.querySelector('main'); if(!m||m.innerText.trim().length<40) bad.push(h); } return bad; }""",hs)
        ok('Links: %d Threat Registry links (every target, every threat class, %d pairs) open'%(len(hs),len(hs)-len(tg)-len(tc)), not res and not errs, (res[:6],errs[:2])); errs.clear()
        b.close(); b,pg,errs=new(p); pg.evaluate("document.getElementById('m-threats').click()"); pg.wait_for_timeout(1200)
        r=pg.evaluate(CLK,['[data-cell]',80,70]); ok('Threat map: %d cells shown, 80 opened in the drawer'%r[0], r[0]>300 and not r[2] and not errs, (r,errs[:2])); b.close()
    if 'graph' in WHAT:
        b,pg,errs=new(p); pg.evaluate("document.getElementById('m-graph').click()"); pg.wait_for_timeout(1500)
        pg.evaluate("document.querySelectorAll('[data-sec]').forEach(e=>{ if(e.getAttribute('aria-expanded')==='false') e.click(); })"); pg.wait_for_timeout(600)
        r=pg.evaluate(CLK,['aside [data-gk], #side [data-gk], nav [data-gk]',400,110]); ok('Graph: every node of the Start-from list opens (%d)'%r[1], r[1]>100 and not r[2] and not errs, (r,errs[:2])); errs.clear()
        for h in ['#g-V.attack','#g-V.flow']:
            pg.evaluate("h=>{location.hash=h}",h); pg.wait_for_timeout(1500)
        pg.evaluate("h=>{location.hash=h}",'#PAE-VM-0010'); pg.wait_for_timeout(800); pg.evaluate("document.querySelector('[data-ggo]').click()"); pg.wait_for_timeout(1500)
        r2=pg.evaluate(CLK,['[data-gview]',2,900]); ok('Graph: ATT&CK coverage, framework flow, Connections map / Network switch', not errs and r2[1]>=1, (r2,errs[:2])); b.close()
    if 'chains' in WHAT:
        b,pg,errs=new(p); pg.evaluate("document.getElementById('m-chains').click()"); pg.wait_for_timeout(900)
        r=pg.evaluate(CLK,['[data-c]',30,160]); ok('Expressions: the 22 security domains open', r[0]==22 and not r[2] and not errs, (r,errs[:2])); errs.clear()
        r=pg.evaluate(CLK,['[data-s]',30,120]); r3=pg.evaluate(CLK,['[data-p]',40,60]); ok('Expressions: stages and PAEs of a domain open', r[1]>3 and r3[1]>10 and not errs, (r,r3,errs[:2])); errs.clear()
        pg.evaluate("document.querySelector('[data-xv=\"matrix\"]').click()"); pg.wait_for_timeout(1200); t=pg.evaluate("document.querySelector('main').innerText"); ok('Expressions: Matrix shows the 22 domains and the Quality Management Plan', all(c['name'] in t for c in D['chains']) and 'Quality Management Plan' in pg.evaluate("document.body.innerHTML") and not errs, errs[:2]); b.close()
    if 'games' in WHAT:
        b,pg,errs=new(p); bad=[]
        for g in ['E1','E2','E3','E4','E5','E6','E7','E8','E9','E10','E11','D4-P','X1','X2','X3','X4']:
            pg.evaluate("h=>{location.hash=h}",'#game-'+g); pg.wait_for_timeout(700); t=pg.evaluate("document.querySelector('main').innerText")
            if g.replace('-P','') not in t[:400] and g not in t[:600]: bad.append((g,'page'))
            for act in ['tstart','freeze','reveal','answer','defend']:
                pg.evaluate("a=>{const e=document.querySelector('[data-gm-act=\"'+a+'\"]'); if(e&&!e.disabled) e.click()}",act); pg.wait_for_timeout(260)
                if act=='defend': pg.keyboard.press('Escape'); pg.wait_for_timeout(150)
            if errs: bad.append((g,errs[:1])); errs.clear()
            pg.evaluate("document.querySelector('[data-gm-act=\"treset\"]')?.click()")
        ok('Training: the 16 game pages open; Start, Freeze, Reveal, Answer, Defence screen, Reset on each', not bad, bad[:5])
        bad=[]
        for g in ['E3','E4','E5','E6','E7','E8','E9','E10','E11']:
            pg.evaluate("h=>{location.hash=h}",'#game-%s?preset=slide'%g); pg.wait_for_timeout(700)
            if errs or 'Slide end state' not in pg.evaluate("document.querySelector('main').innerText"): bad.append((g,errs[:1])); errs.clear()
        ok('Training: slide end state links for E3 to E11', not bad, bad[:5])
        pg.evaluate("document.getElementById('m-games').click()"); pg.wait_for_timeout(600); r=pg.evaluate(CLK,['[data-gm-pick]',30,250]); ok('Training: every entry of the list opens (How the games work, Scoreboard, games)', r[1]>=17 and not r[2] and not errs, (r,errs[:2])); b.close()
    if 'build' in WHAT:
        b,pg,errs=new(p,owner=False); pg.evaluate("document.getElementById('m-build').click()"); pg.wait_for_timeout(1200)
        n=pg.evaluate("(()=>{const s=document.getElementById('bd-ex'); return s?s.options.length:0})()")
        bad=[]; k=0
        for i in range(1,n):
            okk=pg.evaluate("i=>{const s=document.getElementById('bd-ex'); if(!s) return false; s.selectedIndex=i; s.dispatchEvent(new Event('change',{bubbles:true})); return true}",i); pg.wait_for_timeout(420)
            if not okk:   # the chooser is a drop-down only while the canvas is empty: start again from an empty canvas
                pg.evaluate("try{localStorage.removeItem('usm-build')}catch(e){}"); pg.reload(wait_until='commit'); pg.wait_for_timeout(2600); pg.evaluate("document.getElementById('m-build').click()"); pg.wait_for_timeout(700)
                okk=pg.evaluate("i=>{const s=document.getElementById('bd-ex'); if(!s) return false; s.selectedIndex=i; s.dispatchEvent(new Event('change',{bubbles:true})); return true}",i); pg.wait_for_timeout(500)
            nn=pg.evaluate("document.querySelectorAll('[data-bd-n]').length"); k+=1 if (okk and nn>=3) else 0
            if errs or not okk or nn<3: bad.append((i,okk,nn,errs[:1])); errs.clear()
        ok('Build: every example of the chooser loads on the canvas (%d of %d)'%(k,n-1), n>30 and not bad, bad[:5])
        pg.evaluate("(()=>{const a=document.querySelector('[data-bd-act=\"clear\"]'); if(a){a.click(); a.click();}})()"); pg.wait_for_timeout(600)
        r=pg.evaluate(CLK,['[data-bd-add]',40,140]); nn=pg.evaluate("document.querySelectorAll('[data-bd-n]').length"); ok('Build: every icon of the palette can be placed (%d placed)'%nn, r[1]>=30 and nn>=30 and not errs, (r,nn,errs[:2])); errs.clear()
        for a in ['copy']: pg.evaluate("a=>document.querySelector('[data-bd-act=\"'+a+'\"]')?.click()",a)
        pg.keyboard.press('Control+z'); pg.wait_for_timeout(300); pg.keyboard.press('Control+y'); pg.wait_for_timeout(300); r=pg.evaluate(CLK,['[data-bd-grow]',10,200]); ok('Build: undo, redo, zoom and room tools', not errs and r[1]>=6, (r,errs[:2])); b.close()
    if 'theory' in WHAT:
        for lang in ('en','ja'):
            b,pg,errs=new(p,owner=False)
            if lang=='ja': pg.evaluate("document.getElementById('langbtn').click()"); pg.wait_for_timeout(1300)
            pg.evaluate("document.getElementById('m-theory').click()"); pg.wait_for_timeout(1500); tot=0; bad=[]
            for wp in range(4):
                pg.evaluate("i=>{const h=[...document.querySelectorAll('[data-th]')].filter(e=>e.getBoundingClientRect().width>0); }",wp)
            r=pg.evaluate(CLK,['[data-th]',200,170]); tot+=r[1]
            imgs=pg.evaluate("(()=>{const im=[...document.querySelectorAll('main img')]; return [im.length, im.filter(i=>i.complete&&i.naturalWidth===0).map(i=>i.getAttribute('src')).slice(0,4)]})()")
            pg.evaluate("document.querySelectorAll('[data-thtab]')[1].click()"); pg.wait_for_timeout(1200)
            attr=pg.evaluate("(()=>{const m={}; document.querySelectorAll('aside *, #side *').forEach(e=>{ if(e.getBoundingClientRect().width===0) return; for(const a of e.attributes) if(a.name.startsWith('data-')&&!/thtab|i18n|fs|vpost|cap/.test(a.name)) m[a.name]=(m[a.name]||0)+1; }); return Object.entries(m).sort((a,b)=>b[1]-a[1]).map(x=>x[0])})()")
            r2=pg.evaluate(CLK,['aside ['+attr[0]+'], #side ['+attr[0]+']',40,450]) if attr else [0,0,['no list']]
            pg.wait_for_timeout(1500); im2=pg.evaluate("(()=>{const im=[...document.querySelectorAll('main img')]; return [im.length, im.filter(i=>i.getAttribute('src')&&i.complete&&i.naturalWidth===0).length, im.filter(i=>i.getAttribute('src')&&i.naturalWidth>0).length]})()")
            ok('Theory (%s): %d entries of the papers open, pictures load; %d modules open, slide pictures load'%(lang,r[1],r2[1]), r[1]>=15 and not r[2] and not imgs[1] and r2[1]>=15 and not r2[2] and im2[1]==0 and im2[2]>=1 and not errs, (r,imgs,attr[:3],r2,im2,errs[:2])); b.close()
    if 'manual' in WHAT:
        for lang in ('en','ja'):
            b,pg,errs=new(p,owner=False)
            if lang=='ja': pg.evaluate("document.getElementById('langbtn').click()"); pg.wait_for_timeout(1300)
            pg.evaluate("document.getElementById('m-manual').click()"); pg.wait_for_timeout(2500); r=pg.evaluate(CLK,['[data-mn]',100,90])
            fr=[f for f in pg.frames if 'User_Guide' in f.url]; im=fr[0].evaluate("(async()=>{const im=[...document.querySelectorAll('img')]; im.forEach(i=>i.loading='eager'); await new Promise(r=>setTimeout(r,2500)); return [im.length, im.filter(i=>!(i.complete&&i.naturalWidth>0)).length]})()") if fr else pg.evaluate("(async()=>{const im=[...document.querySelectorAll('main img')]; im.forEach(i=>i.loading='eager'); await new Promise(r=>setTimeout(r,2500)); return [im.length, im.filter(i=>!(i.complete&&i.naturalWidth>0)).length]})()")
            ok('Manual (%s): the 91 sections open from the contents; the %d pictures load'%(lang,MAN_FIGS), r[0]==91 and not r[2] and im[0]==MAN_FIGS and im[1]==0 and not errs, (r,im,errs[:2])); b.close()
    if 'work' in WHAT:
        b,pg,errs=new(p); pg.evaluate("document.getElementById('m-work').click()"); pg.wait_for_timeout(1200)
        r=pg.evaluate(CLK,['[data-wb-src]',5,300]); r1=pg.evaluate(CLK,['[data-wb-read]',12,150]); r2=pg.evaluate(CLK,['[data-wb-pin]',4,200])
        ok('Workbench: the five source tabs, reading a row, pinning to a notebook', r[1]==5 and r1[1]>=10 and r2[1]>=3 and not errs, (r,r1,r2,errs[:2])); errs.clear(); bad=[]
        for q in ['how many security acts for backups','which threats for data in transit','where are my gaps for ransomware','which frameworks for identity','what assets and encryption']:
            box=pg.evaluate("(()=>{const i=[...document.querySelectorAll('main input, main textarea')].find(e=>/ask|question/i.test(e.placeholder||'')); if(!i) return false; i.focus(); i.value=''; return true})()")
            if not box: bad.append('no ask box'); break
            pg.keyboard.type(q); pg.keyboard.press('Enter'); pg.wait_for_timeout(700); t=pg.evaluate("document.body.innerText")
            if errs or not re.search(r'\d',t) : bad.append((q,errs[:1])); errs.clear()
            pg.keyboard.press('Escape'); pg.wait_for_timeout(200)
        ok('Workbench: five questions asked of the lens are answered', not bad, bad[:3])
        pg.evaluate("h=>{location.hash=h}",'#threats--MW'); pg.wait_for_timeout(900); okp=pg.evaluate("(()=>{const b=[...document.querySelectorAll('main button')].find(b=>/Open a protection plan for this threat/.test(b.textContent)); if(!b) return false; b.click(); return true})()"); pg.wait_for_timeout(1200); t=pg.evaluate("document.querySelector('main').innerText")
        ok('Protection plan: opened from a threat class, with its PAEs; Export CSV and Open in Matrix offered', okp and 'protection plan' in t and 'Export CSV' in t and 'Open in Matrix' in t and not errs, errs[:2]); b.close()
    if 'bia' in WHAT:
        b,pg,errs=new(p); pg.evaluate("document.getElementById('m-bia').click()"); pg.wait_for_timeout(800); vals=[v for v in pg.evaluate("[...document.querySelector('[data-wkx=\"pick\"]').options].map(o=>o.value)") if v]; bad=[]
        for v in vals:
            pg.select_option('[data-wkx="pick"]',v); pg.wait_for_timeout(900)
            if not pg.evaluate("!!document.querySelector('[data-bia-step]')"): pg.evaluate("document.querySelector('.bia-wkv [data-wk-bia], [data-wk-bia]')?.click()"); pg.wait_for_timeout(700)
            r=pg.evaluate(CLK,['[data-bia-step]',6,450]); r2=pg.evaluate(CLK,['[data-wkx-day]',3,450])
            if r[1]!=6 or r[2] or errs: bad.append((v,r,errs[:1])); errs.clear()
        ok('BIA: the %d example projects, each through A1, A2, A3, B, C and P, and as of Day 1, 2, 3'%len(vals), len(vals)>=3 and not bad, bad[:3]); b.close()
    if 'ja' in WHAT:
        b,pg,errs=new(p); pg.evaluate("document.getElementById('langbtn').click()"); pg.wait_for_timeout(1400); bad=[]
        for h in ['#game-E1','#game-E8','#game-E11','#game-D4-P','#game-X4','#build','#g-V.attack','#g-V.flow','#threats--MW','#threats-TR-IN','#PAE-IA-0008','#case-uc1','#case-uc8','#case-uc8-3']:
            pg.evaluate("h=>{location.hash=h}",h); pg.wait_for_timeout(900); t=pg.evaluate("document.querySelector('main').innerText")
            rej=[w for w in ('アシュアランス','正準','可能にする','カバレッジ','リスクアペタイト','残存リスク') if w in t]
            if errs or rej or len(t)<60: bad.append((h,rej,errs[:1])); errs.clear()
        for m in ['m-work','m-chains','m-threats','m-graph','m-build','m-theory','m-manual','m-cases','m-games']:
            pg.evaluate("i=>document.getElementById(i).click()",m); pg.wait_for_timeout(900)
            if errs: bad.append((m,errs[:1])); errs.clear()
        ok('Japanese: fourteen links and the nine modes open with no error and no rejected term', not bad, bad[:4]); b.close()
print('SUMMARY',sum(c for _,c in R),'of',len(R),'| failed:',[n for n,c in R if not c])
