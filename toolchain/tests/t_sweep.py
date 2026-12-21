"""t_sweep.py (21 Nov 2026): a wide sweep for page errors and empty pages on the final version: 200 PAE pages spread over the registry, every game page, every mode, in English and in Japanese."""
import json,re,sys
from playwright.sync_api import sync_playwright
s=open('/home/claude/proj/v664.html',encoding='utf8').read()
ids=json.load(open('/tmp/paeids.json')); ALL=len(ids); ids=ids[::max(1,len(ids)//200)][:200]
games=sorted(set(re.findall(r"\{\s*id:'([A-Z]\d[\w-]*)'",s)))
print('PAEs sampled',len(ids),'of',ALL,'| game ids',len(games))
bad=[]; n=0
with sync_playwright() as p:
    b=p.chromium.launch()
    for lang in ('en','ja'):
        pg=b.new_page(viewport={'width':1440,'height':900}); errs=[]; pg.on('pageerror',lambda e: errs.append(str(e)[:160])); pg.on('dialog',lambda d:d.accept())
        pg.route("**fonts.g**",lambda r:r.abort()); pg.goto('file:///home/claude/site/index.html',wait_until='commit'); pg.wait_for_timeout(3000)
        if lang=='ja': pg.evaluate("document.getElementById('langbtn').click()"); pg.wait_for_timeout(1200)
        def visit(h,need=40):
            global n
            k=len(errs); pg.evaluate("location.hash=%s"%json.dumps(h)); pg.wait_for_timeout(260); n+=1
            t=pg.evaluate("(document.querySelector('main')||document.body).innerText.length")
            if len(errs)>k or t<need: bad.append((lang,h,t,errs[k:k+1]))
        for i in ids: visit('#'+(i if i.startswith('PAE-') else 'PAE-'+i),200)
        for g in games: visit('#game-'+g)
        for m in ('m-work','m-bia','m-chains','m-threats','m-graph','m-build','m-theory','m-manual','m-cases','m-games'):
            k=len(errs); pg.evaluate("document.getElementById('%s').click()"%m); pg.wait_for_timeout(1500); n+=1
            if len(errs)>k: bad.append((lang,m,0,errs[k:k+1]))
        print(lang,'visited so far',n,'| page errors',len(errs)); pg.close()
    b.close()
print('views',n,'| bad',len(bad),bad[:8])
print('SUMMARY','PASS' if not bad else 'FAIL')
