"""probe_modules701.py OUTDIR: Theory > Training modules as the page shows them: the list, then every module opened in English and in Japanese:
   does its data file load, how many slides, does every picture strip load, and is the slide picture where it should be. Screenshots of the list and of some slides.
   usage: [NAV_HTML=/path/page.html] python3 probe_modules701.py OUTDIR"""
import sys,json,re,os; sys.path.insert(0,'/home/claude/tests')
OUT=sys.argv[1]; sys.argv=sys.argv[:1]; os.makedirs(OUT,exist_ok=True)
from seats import *
with sync_playwright() as p:
    R=Room(p); pg=R.seat('trainer',owner=True,uid='u_owner',w=1440,h=900)
    print('build', pg.evaluate("(document.documentElement.innerHTML.match(/build (v\\d+)/)||[])[1]"))
    pg.evaluate("document.getElementById('m-theory').click()"); pg.wait_for_timeout(1200)
    tree=pg.evaluate("(document.getElementById('th-tree')||{innerText:''}).innerText"); print('--- the Theory list (left panel):'); print(tree[:1500])
    pg.screenshot(path=OUT+'/theory_list_en.png')
    idx=pg.evaluate("(()=>{try{return MD_INDEX}catch(e){return null}})()")
    tab=lambda: (pg.evaluate("(()=>{const b=document.querySelector('[data-thtab=\"md\"]'); if(b){b.click(); return b.textContent.trim()} return null})()"), pg.wait_for_timeout(900))[0]
    print('--- the tab clicked:',tab()); pg.screenshot(path=OUT+'/modules_list_en.png')
    mods=pg.evaluate("[...document.querySelectorAll('[data-th^=\"md|\"]')].map(e=>[e.getAttribute('data-th'),e.textContent.trim(),e.getAttribute('title')||''])"); print('--- module buttons in the list:',len(mods)); [print('  ',m) for m in mods]
    print('--- the list as shown:'); print(pg.evaluate("(document.getElementById('th-tree')||document.getElementById('th-list')||{innerText:''}).innerText")[:900])
    res=[]
    for lang in ('en','ja'):
        pg.evaluate("(l)=>{localStorage.setItem('usm-lang',l)}",lang); R.reload(pg); pg.evaluate("document.getElementById('m-theory').click()"); pg.wait_for_timeout(900); tab()
        ids=pg.evaluate("[...document.querySelectorAll('[data-th^=\"md|\"]')].map(e=>e.getAttribute('data-th')).filter(t=>t.split('|').length===2 || t.split('|')[2]==='')")
        if lang=='ja': pg.screenshot(path=OUT+'/modules_list_ja.png')
        for t in ids:
            mid=t.split('|')[1]
            pg.evaluate("(t)=>{const b=document.querySelector('[data-th=\"'+t+'\"]'); if(b) b.click()}",t); pg.wait_for_timeout(1500)
            head=pg.evaluate("(document.querySelector('.th-head .crumbs')||{innerText:''}).innerText.replace(/\\s+/g,' ')")
            n=pg.evaluate("document.querySelectorAll('#md-doc .md-s').length"); msg=pg.evaluate("(document.querySelector('#md-doc .md-load, #md-doc .md-note')||{innerText:''}).innerText")
            # force every strip to load and check each picture
            imgs=pg.evaluate("""async()=>{const out=[]; const seen={}; for(const im of document.querySelectorAll('#md-doc .md-s img')){ const src=im.dataset.src||im.getAttribute('src'); if(seen[src]) continue; seen[src]=1; const r=await new Promise(res=>{const i=new Image(); i.onload=()=>res([src,i.naturalWidth,i.naturalHeight]); i.onerror=()=>res([src,0,0]); i.src=src}); out.push(r)} return out}""")
            bad=[i for i in imgs if not i[1]]
            res.append((lang,mid,head,n,msg,len(imgs),bad))
            print(lang,mid,'|',head,'| slides shown',n,'| strips',len(imgs),'| strips that did not load',bad,'|',msg[:80])
            if mid in ('m01','m02','m13'):
                for s in ((1,4) if mid=='m01' else (1,3) if mid=='m02' else (1,2)):
                    pg.evaluate("(s)=>{const b=document.getElementById('md-doc'), e=b&&b.querySelector('#md-s-'+s); if(e){ b.scrollTo({top:e.offsetTop-6}); }}",s); pg.wait_for_timeout(900)
                    pg.screenshot(path=OUT+'/%s_%s_slide%d.png'%(mid,lang,s))
    print('page errors:',pg.errs[:5]); R.close()
