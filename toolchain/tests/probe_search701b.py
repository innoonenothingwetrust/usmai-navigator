"""probe_search701b.py OUTDIR [WORD]: ways that exist in v701 to keep a whole word-search result:
   (1) Workbench > Ask the lens with the plain word, then keep the answer in a notebook and export it;
   (2) Threat Registry with the word filter: what 'All threat classes' and the cells give, and what Post posts there;
   (3) 'Find, or ask in these results' in Expressions with 'list' and 'group by security domain'."""
import sys,json,re,os; sys.path.insert(0,'/home/claude/tests')
OUT=sys.argv[1]; W=sys.argv[2] if len(sys.argv)>2 else 'encryption'; sys.argv=sys.argv[:1]; os.makedirs(OUT,exist_ok=True)
from seats import *
T=lambda pg,sel: pg.evaluate("(s)=>{const e=document.querySelector(s); return e?e.innerText.replace(/\\n+/g,' | ').trim():null}",sel)
with sync_playwright() as p:
    R=Room(p); pg=R.seat('trainer',owner=True,uid='u_owner',w=1440,h=900)
    # ---- (1) Workbench
    pg.evaluate("document.getElementById('m-work').click()"); pg.wait_for_timeout(1200)
    pg.screenshot(path=f'{OUT}/wb_0_landing.png')
    print('ask box present:',pg.evaluate("!!document.getElementById('wb-ask')"),'| placeholder:',pg.evaluate("(document.getElementById('wb-ask')||{}).placeholder"))
    print('lens line:',T(pg,'.wb-lens, [data-wb-fold=\"lens\"]'))
    if pg.evaluate("!!document.getElementById('wb-ask')"):
        pg.click('#wb-ask'); pg.keyboard.type(W,delay=20); pg.keyboard.press('Enter'); pg.wait_for_timeout(1200)
        pg.screenshot(path=f'{OUT}/wb_1_answer.png')
        print('answer sheet:',(T(pg,'#askpop') or '')[:700])
        acts=pg.evaluate("[...document.querySelectorAll('#askpop [data-wb-act], #askpop button')].map(b=>[b.dataset.wbAct||'',b.textContent.trim().slice(0,50),b.title||''])")
        print('buttons on the answer sheet:',acts[:14])
        pin=pg.evaluate("(()=>{const b=document.querySelector('#askpop [data-wb-act=\"pin-ask\"]'); if(b){b.click(); return b.textContent.trim()} return null})()"); pg.wait_for_timeout(1200)
        print('clicked:',pin); pg.screenshot(path=f'{OUT}/wb_2_after_pin.png')
        books=pg.evaluate("(()=>{try{const s=JSON.parse(localStorage.getItem('usm-wb')); return s.books.map(b=>[b.title,b.blocks.map(x=>[x.k,x.q||'',(x.r&&x.r.ids?x.r.ids.length:(x.r&&x.r.n))])])}catch(e){return String(e)}})()")
        print('notebooks now:',json.dumps(books)[:600])
        ex=pg.evaluate("(()=>{const b=document.querySelector('[data-wb-act=\"export\"]'); if(b){b.click(); return true} return false})()"); pg.wait_for_timeout(700)
        dl=pg.evaluate("window.__DL?{filename:window.__DL.filename,len:window.__DL.data.length,head:window.__DL.data.slice(0,900),n:(window.__DL.data.match(/PAE-[A-Z]{2}-\\d{4}/g)||[]).length,uniq:new Set(window.__DL.data.match(/PAE-[A-Z]{2}-\\d{4}/g)||[]).size}:null")
        print('export clicked:',ex,'| file:',json.dumps(dl,ensure_ascii=False)[:1500] if dl else None)
    # ---- (2) Threat Registry with the word
    pg.evaluate("document.getElementById('m-threats').click()"); pg.wait_for_timeout(900)
    pg.click('#q'); pg.fill('#q',''); pg.keyboard.type(W,delay=20); pg.wait_for_timeout(400); pg.keyboard.press('Enter'); pg.wait_for_timeout(1200)
    print('\nThreat Registry head:',(T(pg,'#detail') or '')[:330])
    allb=pg.evaluate("(()=>{const b=[...document.querySelectorAll('aside button')].find(x=>/All threat classes/.test(x.textContent)&&x.offsetParent); if(b){b.click(); return b.textContent.replace(/\\s+/g,' ').trim()} return null})()"); pg.wait_for_timeout(1200)
    print('clicked in the left panel:',allb); pg.screenshot(path=f'{OUT}/tr_1_all_threat_classes.png'); print('  main now:',(T(pg,'#detail') or '')[:260])
    cell=pg.evaluate("(()=>{const c=[...document.querySelectorAll('[data-cell]')].find(x=>x.textContent.trim()==='9'); if(c){c.click(); return c.dataset.cell} return null})()"); pg.wait_for_timeout(1500)
    print('clicked the cell with 9:',cell); pg.screenshot(path=f'{OUT}/tr_2_cell.png'); print('  main now:',(T(pg,'#detail') or '')[:420])
    vis=pg.evaluate("[...document.querySelectorAll('[data-vpost]')].filter(e=>e.offsetParent!==null).map(e=>[e.dataset.vpost,e.textContent.trim()])"); print('  Post buttons on screen:',vis)
    print('  PAE rows listed in the main panel:',pg.evaluate("document.querySelectorAll('#detail [data-open], #detail .tq-row, #detail .prow').length"))
    # ---- (3) ask in these results
    pg.evaluate("document.getElementById('m-chains').click()"); pg.wait_for_timeout(900)
    pg.click('#q'); pg.fill('#q',''); pg.keyboard.type(W,delay=20); pg.wait_for_timeout(400); pg.keyboard.press('Enter'); pg.wait_for_timeout(1000)
    for ask in ('list','group by security domain'):
        pg.click('#vq-in'); pg.fill('#vq-in',''); pg.keyboard.type(ask,delay=15); pg.keyboard.press('Enter'); pg.wait_for_timeout(1200)
        print('\nask in these results:',repr(ask),'->',(T(pg,'#vq-ans') or '')[:420]); pg.screenshot(path=f"{OUT}/vq_{ask.split()[0]}.png")
        print('  buttons in the answer:',pg.evaluate("[...document.querySelectorAll('#vq-ans button')].slice(0,40).map(b=>(b.dataset.wbAct||b.dataset.wbPin||b.dataset.vpost||'')+':'+b.textContent.trim().slice(0,24)).filter(x=>x.length>1).slice(0,12)"))
    print('page errors:',pg.errs[:5]); R.close()
