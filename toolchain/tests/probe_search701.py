"""probe_search701.py OUTDIR [WORD]: what the header search does with one word in Expressions, Threat Registry and Graph on the published page (v701), as the trainer at 1440 x 900.
   For each mode: the suggestions, what Enter does, the counts shown, and whether anything on screen posts the whole result.
   usage: [NAV_HTML=/path/page.html] python3 probe_search701.py OUTDIR [encryption]"""
import sys,json,re,os; sys.path.insert(0,'/home/claude/tests')
OUT=sys.argv[1]; W=sys.argv[2] if len(sys.argv)>2 else 'encryption'; sys.argv=sys.argv[:1]; os.makedirs(OUT,exist_ok=True)
from seats import *
T=lambda pg,sel: pg.evaluate("(s)=>{const e=document.querySelector(s); return e?e.innerText.replace(/\\n+/g,' | ').trim():null}",sel)
with sync_playwright() as p:
    R=Room(p); pg=R.seat('trainer',owner=True,uid='u_owner',w=1440,h=900)
    print('build', pg.evaluate("(document.documentElement.innerHTML.match(/build (v\\d+)/)||[])[1]"))
    print('word match count in the registry for',W,':',pg.evaluate("(w)=>{try{return wordMatch(words(w)).length}catch(e){return String(e)}}",W))
    for mode,btn in (('expressions','m-chains'),('threats','m-threats'),('graph','m-graph')):
        pg.evaluate("(b)=>document.getElementById(b).click()",btn); pg.wait_for_timeout(900)
        pg.click('#q'); pg.fill('#q',''); pg.keyboard.type(W,delay=25); pg.wait_for_timeout(500)
        print('\n=====',mode,'· suggestions:'); print(' ',T(pg,'#sug'))
        pg.screenshot(path=f'{OUT}/{mode}_1_suggestions.png')
        pg.keyboard.press('Enter'); pg.wait_for_timeout(1200)
        pg.screenshot(path=f'{OUT}/{mode}_2_after_enter.png')
        st=pg.evaluate("(()=>{try{return {mode:state.mode,q:state.q,pae:state.pae,tq:state.tq?{w:state.tq.w,tgt:state.tq.tgt,thr:state.tq.thr,open:state.tq.open}:null,g:state.g?{key:state.g.key,q:state.g.q}:null}}catch(e){return String(e)}})()")
        print('  state after Enter:',st)
        print('  header search box now holds:',repr(pg.evaluate("document.getElementById('q').value")))
        print('  count line (#pcount):',T(pg,'#pcount'))
        print('  rows in the left list:',pg.evaluate("document.querySelectorAll('#list .row').length"))
        vis=pg.evaluate("[...document.querySelectorAll('[data-vpost]')].filter(e=>e.offsetParent!==null).map(e=>[e.dataset.vpost,e.textContent.trim(),e.closest('aside')?'left panel':'main'])")
        print('  Post to Workbench buttons on screen:',vis)
        pw=pg.evaluate("(()=>{try{const P=postWhat(); return P?{title:P.title,what:P.what,blocks:P.blocks.map(b=>[b.k,b.q?Object.keys(b.q).join('+'):b.id2||''])}:null}catch(e){return String(e)}})()")
        print('  what the view itself would post:',pw)
    print('page errors:',pg.errs[:5]); R.close()
