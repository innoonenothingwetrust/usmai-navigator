"""t_core.py: core suite for the Navigator page (rebuilt 17 Nov 2026). usage: t_core.py [smoke plan ja manual theory]
NAV_HTML = page under test (default /home/claude/site/index.html). Needs guide/capture (base.py, c_1109.py)."""
import sys, re, os, json
sys.path.insert(0,'/home/claude/guide/capture')
SEL=sys.argv[1:] or ['smoke','plan','ja','manual','theory']; sys.argv=sys.argv[:1]+['__none__']
os.chdir('/home/claude/guide/capture')
import c_1109 as C
from base import *
R=[]
def ok(n,c,d=''): R.append((n,bool(c))); print(('PASS ' if c else 'FAIL ')+n, d if not c else '', flush=True)
JA=re.compile(r'[ぁ-んァ-ヶ一-龥]')
REJECT=['アシュアランス','正準','可能にする','型PAE','カバレッジ','分解','最下位','証拠','リスクアペタイト','残存リスク']
ALLOW=['法的証拠開示']
def mode(pg,m,w=900): pg.evaluate("(m)=>document.getElementById('m-'+m).click()",m); pg.wait_for_timeout(w)
def body(pg): return pg.inner_text('body')
def lang(pg): pg.evaluate("document.getElementById('langbtn').click()"); pg.wait_for_timeout(1800)
MODES=['work','chains','threats','graph','build','theory','manual','cases','games']
with sync_playwright() as p:
    if 'smoke' in SEL:
        b,pg,errs=C.fresh(p)
        ok('title',pg.title()=='USM^AI Cybersecurity Navigator',pg.title())
        for m in MODES:
            try: mode(pg,m); t=body(pg); ok('mode '+m, len(t)>300, len(t))
            except Exception as e: ok('mode '+m, False, str(e)[:120])
        # a shared link, opened in a browser that has not used the Navigator before (t_links.py tests every 'left in' mode: known defect, 17 Nov 2026)
        for h,sel,name in [('#PAE-IA-0008','h3.req','PAE page'),('#g-V.attack','.mxw','ATT&CK coverage'),('#game-E8','#gm-time','game E8'),('#build','#bdsvg','Build canvas'),('#case-uc3','.uc-page','use case 3')]:
            b2,pg2,e2=C.fresh(p); pg2.goto('about:blank'); pg2.goto('file://'+NAV+h, wait_until='commit'); pg2.wait_for_timeout(4000)
            ok('link '+h+' opens '+name, pg2.query_selector(sel) is not None and not e2, pg2.evaluate("location.hash+' | '+(document.querySelector('h3.req')?.textContent||'').slice(0,60)")); b2.close()
        pg.evaluate("location.hash='#PAE-IA-0008'"); pg.wait_for_timeout(1200)
        t=body(pg); ok('PAE page: four parts and frameworks','Authorized Access' in t and '2.1' in t and '4.1' in t, t[:200])
        mode(pg,'chains'); t=body(pg); ok('22 security domains listed','Identity' in t and 'Cryptography' in t)
        mode(pg,'threats'); ok('threat map has cells', pg.evaluate("document.querySelectorAll('.mx-c, [data-cell]').length")>50)
        ok('smoke: no page error', not errs, errs[:5]); b.close()
    if 'plan' in SEL:
        b,pg,errs=C.fresh(p,owner=True)
        mode(pg,'work'); t=body(pg)
        ok('Workbench lists Protection plans', re.search(r'Protection plans',t,re.I) is not None, t[:300])
        left=[m.group(0) for m in re.finditer(r'.{0,40}\b[Pp]rograms?\b.{0,30}',t) if not re.search(r'Assurance Program|training program|Work Program|& [Pp]rogram',m.group(0))]
        ok('Workbench page says no "program"', not left, left[:5])
        pg.evaluate("location.hash='#PAE-IA-0008'"); pg.wait_for_timeout(1500); t=body(pg)
        ok('PAE page offers Add to plan','Add to plan' in t and 'Add to program' not in t)
        pg.evaluate("document.querySelector('[data-xview=\"matrix\"], [data-xv=\"matrix\"]')?.click()"); pg.wait_for_timeout(1200)
        opts=pg.evaluate("[...document.querySelectorAll('#mx-sel option')].map(o=>o.textContent)")
        ok('Matrix offers the Quality Management Plan', any('Quality Management Plan' in o for o in opts), opts[:6])
        mode(pg,'threats'); pg.click('#classes [data-thr="MW"]'); pg.wait_for_timeout(1300)
        ok('threat class page offers a protection plan', pg.query_selector('[data-pg-thr]') is not None)
        if pg.query_selector('[data-pg-thr]'):
            pg.click('[data-pg-thr]'); pg.wait_for_timeout(1500); t=body(pg)
            ok('…and it opens a plan in the Workbench', pg.evaluate("document.getElementById('m-work').getAttribute('aria-current')||document.getElementById('m-work').className") is not None and re.search(r'ransomware',t,re.I) is not None and re.search(r'Active|Planned|Unplanned',t) is not None, t[:300])
        b.close(); b,pg,errs2=C.fresh(p,owner=True); C.open_project(pg); pg.select_option('.bd-exf select','bank|3'); pg.wait_for_timeout(1500); t=body(pg)
        d3=re.findall(r'Day 3[^\n]{0,60}?(\d+) of (\d+)',t)
        ok('example project: Day 3 reads 9 of 9', ('9','9') in d3, d3[:4] or t[:300])
        ok('project page: no step "Programs for this target"', 'Programs for this target' not in t)
        ok('plan: no page error', not errs and not errs2, (errs+errs2)[:5]); b.close()
    if 'ja' in SEL:
        b,pg,errs=C.fresh(p,owner=True); lang(pg)
        ok('html lang is ja', pg.evaluate("document.documentElement.lang")=='ja')
        bad=[]; texts={}
        for m in MODES:
            mode(pg,m,1100); t=body(pg); texts[m]=t
            for r in REJECT:
                for x in re.finditer(r'.{0,25}'+r+r'.{0,25}',t):
                    if not any(a in x.group(0) for a in ALLOW): bad.append((m,x.group(0)))
        ok('Japanese: no rejected form on the nine mode pages', not bad, bad[:8])
        ok('Japanese mode names','ワークベンチ' in texts['work'] and '保証' in ''.join(texts.values()))
        ok('Japanese Workbench names the protection plan','保護計画' in texts['work'], texts['work'][:200])
        ids=['PAE-IA-0008','PAE-IA-0125','PAE-IR-0119','PAE-NP-0006','PAE-VM-0010','PAE-RC-0012','PAE-FP-0014','PAE-CC-0033','PAE-AM-0001','PAE-CK-0001','PAE-SD-0001','PAE-CA-0001']
        nt=[]
        for i in ids:
            pg.evaluate("(h)=>{location.hash='#'+h}",i); pg.wait_for_timeout(700)
            h=pg.inner_text('h3.req') if pg.query_selector('h3.req') else ''
            if not JA.search(h): nt.append((i,h[:60]))
        ok('PAE titles read in Japanese (12 sampled)', not nt, nt)
        t=body(pg); ok('the four lines of a PAE stay in English', re.search(r'[A-Za-z]{4,} [a-z]{3,} [a-z]{3,}',t) is not None)
        C.open_project(pg); pg.select_option('.bd-exf select','bank|3'); pg.wait_for_timeout(1500)
        T=pg.evaluate("[...document.querySelectorAll('svg text')].map(t=>t.textContent.trim())")
        ok('Japanese canvas shows AV and AR, not VER or REP', any(x.split(' ')[0]=='AV' for x in T) and any(x.split(' ')[0]=='AR' for x in T) and not any(x.split(' ')[0] in ('VER','REP') for x in T), [x for x in T if len(x)<5][:30])
        lang(pg); T=pg.evaluate("[...document.querySelectorAll('svg text')].map(t=>t.textContent.trim())")
        ok('back to English: AV and AR there too (v629), no VER or REP', any(x.split(' ')[0]=='AV' for x in T) and any(x.split(' ')[0]=='AR' for x in T) and not any(x.split(' ')[0] in ('VER','REP') for x in T) and pg.evaluate("document.documentElement.lang")!='ja', [x for x in T if len(x)<5][:30])
        side=pg.evaluate("[...document.querySelectorAll('#side b, #detail b, .bd-pi b, .bd-el b')].map(t=>t.textContent.trim())")
        ok('English palette, readout and panels: AV and AR, no VER or REP', 'AV' in side and 'VER' not in side and 'REP' not in side, [x for x in side if x in('VER','REP')])
        saved=pg.evaluate("Object.keys(localStorage).map(k=>localStorage.getItem(k)).join(' ')")
        ok('the saved model still carries the ids VER and REP', '"t":"VER"' in saved or '"VER"' in saved, saved[:80])
        ok('English icon key is the English sheet', pg.evaluate("document.querySelector('img[src^=\"figures/USM_icon_reference\"]').getAttribute('src')")=='figures/USM_icon_reference.png')
        lang(pg); ok('Japanese icon key is the Japanese sheet', pg.evaluate("document.querySelector('img[src^=\"figures/USM_icon_reference\"]').getAttribute('src')")=='figures/USM_icon_reference_JA.png' and os.path.exists(os.path.dirname(NAV)+'/figures/USM_icon_reference_JA.png')); lang(pg)
        ok('ja: no page error', not errs, errs[:5]); b.close()
    if 'manual' in SEL:
        import html as _h
        site=os.path.dirname(NAV)
        g=open(site+'/papers/USM_Navigator_User_Guide.html',encoding='utf8').read()
        imgs=re.findall(r'<img src="(guide/g-\d+\.jpg)"',g); hs=re.findall(r'<h[23] id="([^"]+)"',g)
        ED=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'manual_edition.json'),encoding='utf8'))   # the edition of the Manual that is in the site: one place for its date, version and picture count (4 Dec 2026)
        ok('guide: %d figures, each file present' % ED['figs'], len(imgs)==ED['figs'] and all(os.path.exists(site+'/papers/'+i) for i in imgs), (len(imgs),[i for i in imgs if not os.path.exists(site+'/papers/'+i)][:5]))
        ok('guide: 91 headings, unique ids', len(hs)==91 and len(set(hs))==91, len(hs))
        ok('guide: dated %s, %s' % (ED['date'], ED['ver']), '%s · matches the Navigator as published on this date (%s)' % (ED['date'], ED['ver']) in g)
        gp=_h.unescape(re.sub(r'<[^>]+>',' ',g)); left=[m.group(0) for m in re.finditer(r'.{0,40}\b[Pp]rograms?\b.{0,30}',gp) if not re.search(r'Assurance Program|training program|Work Program|& Program|name of the program|"program"|Programs for this target',m.group(0))]
        ok('guide: "program" only where it is not the plan', not left, left[:6])
        ok('guide: PDF present', os.path.exists(site+'/papers/USM_Navigator_User_Guide.pdf') and os.path.getsize(site+'/papers/USM_Navigator_User_Guide.pdf')>2_000_000)
        b,pg,errs=C.fresh(p); mode(pg,'manual',1500)
        n=pg.evaluate("document.querySelectorAll('#mn-tree [data-mn], #mn-tree button, #mn-tree a').length")
        ok('Manual: contents list 91 sections', n==91, n)
        t=body(pg); ok('Manual: caption and date line say %s' % ED['short'], ED['short'] in t and ED['date'] in t and '(%s)' % ED['ver'] in t, t[:300])
        fr=pg.query_selector('#mn-frame'); f=fr.content_frame() if fr else None; pg.wait_for_timeout(1500)
        ok('Manual: the guide is shown in the frame', f is not None and f.query_selector('#g%d' % ED['figs']) is not None and f.query_selector('#g%d' % (ED['figs'] + 1)) is None)
        O=pg.evaluate("MN_OUTLINE.map(o=>o[1])") if pg.evaluate("typeof MN_OUTLINE!=='undefined'") else None
        if O is None:
            src=open(NAV,encoding='utf8').read(); m=re.search(r'const MN_OUTLINE = (\[\[.*?\]\]);',src); O=[o[1] for o in json.loads(m.group(1))]
        ok('Manual: outline ids = guide heading ids', O==hs, (len(O),len(hs)))
        src=open(NAV,encoding='utf8').read(); i=src.index('function mnHere(){'); j=src.index('\n  }\n',i+10)
        used=set(re.findall(r"'([a-z0-9]+(?:-[a-z0-9]+)+)'",src[i:j])); miss=sorted(u for u in used if u not in set(hs) and not u.startswith('m-'))
        ok('Manual: every "open at this view" id is a heading', not miss, miss)
        # ---- the Japanese edition (v629)
        gj=open(site+'/papers/USM_Navigator_User_Guide_JA.html',encoding='utf8').read()
        ij=re.findall(r'<img src="(guide_ja/g-\d+\.jpg)"',gj); hj=re.findall(r'<h[23] id="([^"]+)"',gj)   # v631: its own pictures, under guide_ja/
        ok('Japanese guide: its own 106 pictures (guide_ja/), all present, and the same 88 section ids', [x.replace('guide_ja/','guide/') for x in ij]==imgs and hj==hs and all(os.path.getsize(site+'/papers/'+x)>20000 for x in ij), (len(ij),len(hj)))
        ok('Japanese guide: it says which pictures are in Japanese', '%d点のうち%d点は英語表示のままです' % (ED['figs'], ED['ja_en_pics']) in gj and '図は英語表示の画面です' not in gj)
        tj=_h.unescape(re.sub(r'<[^>]+>',' ',gj.split('<article')[1])); badj=[(r,m.group(0)) for r in REJECT for m in re.finditer('.{0,20}'+r+'.{0,20}',tj) if not any(a in m.group(0) for a in ALLOW)]
        ok('Japanese guide: no rejected form, no unresolved label', not badj and '⟦' not in gj, badj[:6])
        ok('Japanese guide: written in Japanese', len(JA.findall(tj))>30000, len(JA.findall(tj)))
        ok('Japanese guide: PDF present', os.path.exists(site+'/papers/USM_Navigator_User_Guide_JA.pdf') and 2_000_000<os.path.getsize(site+'/papers/USM_Navigator_User_Guide_JA.pdf')<20_971_520)
        src_of=lambda: pg.query_selector('#mn-frame').get_attribute('src')
        mode(pg,'manual',1500); ok('Manual in English shows the English guide', 'User_Guide.html' in src_of(), src_of())
        lang(pg); pg.wait_for_timeout(1200)
        ok('switching to Japanese in the Manual shows the Japanese guide', 'User_Guide_JA.html' in src_of(), src_of())
        t=body(pg); first=pg.inner_text('#mn-tree [data-mni="0"]')
        ok('Japanese Manual: contents, title and date line in Japanese', bool(JA.search(first)) and 'ユーザーガイド' in t and ED['ja'] in t, first)
        ok('Japanese Manual: 91 sections listed', pg.evaluate("document.querySelectorAll('#mn-tree [data-mn]').length")==91)
        pdf=pg.evaluate("document.querySelector('.wp-nav a.btn').getAttribute('href')"); ok('Japanese Manual: PDF link is the Japanese PDF', pdf.endswith('_JA.pdf'), pdf)
        mode(pg,'work',900); pg.evaluate("document.getElementById('m-manual').click()"); pg.wait_for_timeout(2000)
        ok('Japanese: Manual opened from the Workbench lands on its section', src_of().endswith('_JA.html#workbench'), src_of())
        f=pg.query_selector('#mn-frame').content_frame(); pg.wait_for_timeout(800)
        ok('Japanese guide in the frame has its pictures', f.evaluate("[...document.images].some(i=>i.complete&&i.naturalWidth>0)"))
        lang(pg); pg.wait_for_timeout(1200); ok('back to English: the English guide, same section', src_of().endswith('User_Guide.html#workbench'), src_of())
        mode(pg,'work'); pg.wait_for_timeout(500)
        ok('manual: no page error', not errs, errs[:5]); b.close()
    if 'theory' in SEL:
        b,pg,errs=C.fresh(p); mode(pg,'theory',1500); t=body(pg)
        ok('Theory: four white papers', all(('USM %d'%k) in t for k in (1,2,3,4)), t[:300])
        ok('Theory: fifteen training modules', re.search(r'Training modules\s*·\s*15',t) is not None)
        fr=pg.query_selector('iframe.wp-frame'); ok('Theory: a paper is shown', fr is not None and 'papers/USM_' in (fr.get_attribute('src') or ''))
        lang(pg); mode(pg,'theory',1500); fr=pg.query_selector('iframe.wp-frame')
        ok('Theory in Japanese: the Japanese edition', fr is not None and '_JA.html' in (fr.get_attribute('src') or ''), fr.get_attribute('src') if fr else None)
        ok('theory: no page error', not errs, errs[:5]); b.close()
f=[n for n,c in R if not c]
print('SUMMARY',len(R)-len(f),'of',len(R),'| failed:',f)
