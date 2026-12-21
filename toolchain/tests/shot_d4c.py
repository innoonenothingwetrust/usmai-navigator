"""shot_d4c.py: v695 Day 4 views on the white background and in Japanese (own check before publishing; read-only; simulated store)."""
import sys, random, json; sys.path.insert(0,'/home/claude/tests')
from win_lib import *
OUT=sys.argv[1] if len(sys.argv)>1 else '/tmp/'
random.seed(4)
def sheet(fr,to,lo,hi,t):
    s=[random.randint(lo,hi) for _ in range(15)]; i='D4-P__%s__%s'%(fr,to)
    return ('reviews/'+i,{'id':i,'game':'D4-P','from':fr,'to':to,'by':'lead','scores':s,'total':sum(s),'max':75,'finding':'The asset that enables the payment process has no security asset supporting it.','why':[],'t':t,'ok':None})
ASCII="""(sel)=>{const out=[];document.querySelectorAll(sel).forEach(root=>{const w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT);let n;while((n=w.nextNode())){const t=n.textContent.replace(/\\s+/g,' ').trim();if(t&&/[A-Za-z]{3,}/.test(t)&&!/[\\u3040-\\u30ff\\u4e00-\\u9fff]/.test(t))out.push(t.slice(0,110))}});return [...new Set(out)]}"""
with sync_playwright() as p:
    R=Room(p); tr=R.seat('trainer',owner=True,uid='u_owner',w=1600,h=1000)
    order=['T3','T7','T1','T5','T8','T2','T6','T4']; done=['T3','T7','T1']; docs={}
    for k,(to,lo,hi) in enumerate((('T3',2,5),('T7',3,5),('T1',1,4))):
        for fr in TEAMS:
            if fr!=to: a,b=sheet(fr,to,lo,hi,'2026-12-16T0%d:1%d:00Z'%(k+1,TEAMS.index(fr))); docs[a]=b
    for fr in ('T1','T2','T6','T8'): a,b=sheet(fr,'T5',2,5,'2026-12-16T04:2%d:00Z'%TEAMS.index(fr)); docs[a]=b
    def raw(fr,sc,why,fi,ok=None):
        i='D4-P__%s__T5'%fr; docs['reviews/'+i]={'id':i,'game':'D4-P','from':fr,'to':'T5','by':'lead','scores':sc,'total':sum(sc),'max':75,'finding':fi,'why':why,'t':'2026-12-16T04:30:00Z','ok':ok}
    raw('T1',[4,3,4,3,2,3,5,4,4,3,3,2,4,4,3],['The payment process is right; the asset is too broad.','','Every security act is linked to a threat.','',''],'The asset that enables the payment process has no security asset supporting it.')
    raw('T3',[5]*15,[],'' )
    raw('T4',[0]*15,[],'', False)
    docs['wb/_round']={'id':'_round','game':'D4-P','perf':['T5'],'order':order,'done':done,'locked':False,'t':'2026-12-16T04:00:00Z'}
    put(R,tr,docs)
    def theme(t): tr.evaluate("(t)=>document.documentElement.setAttribute('data-theme',t)",t); tr.wait_for_timeout(200)
    def scores_open():
        tr.evaluate("document.getElementById('m-games').click()"); tr.wait_for_timeout(700)
        tr.evaluate("document.querySelector('[data-gm-pick=\"D4-P\"]').click()"); tr.wait_for_timeout(900)
        tr.evaluate("(()=>{const b=document.querySelector('[data-gm-build]')||[...document.querySelectorAll('button')].find(x=>/Team canvas|チーム/.test(x.innerText)); b&&b.click()})()"); tr.wait_for_timeout(1200)
        tr.evaluate("document.querySelector('[data-bd-view=\"dash\"]')?.click()"); tr.wait_for_timeout(1200)
        tr.evaluate("(()=>{const b=document.querySelector('[data-bd-rv=\"open\"][data-team=\"T5\"]'); if(b && !document.querySelector('.rv-det')) b.click()})()"); tr.wait_for_timeout(600)
    # 1. white, English
    theme('light'); 
    tr.evaluate("document.getElementById('m-games').click()"); tr.wait_for_timeout(700)
    tr.evaluate("document.querySelector('[data-gm-pick=\"D4-P\"]').click()"); tr.wait_for_timeout(900)
    print('D4-P buttons', tr.evaluate("[...document.querySelectorAll('#detail button')].map(b=>b.innerText.trim()+'|'+Object.keys(b.dataset).join(',')).slice(0,14)"))
    tr.evaluate("(()=>{const b=[...document.querySelectorAll('button')].find(x=>x.innerText.trim()=='Team canvas'); b&&b.click()})()"); tr.wait_for_timeout(1200)
    tr.evaluate("document.querySelector('[data-bd-view=\"dash\"]')?.click()"); tr.wait_for_timeout(1200)
    tr.evaluate("document.querySelector('[data-bd-rv=\"open\"][data-team=\"T5\"]').click()"); tr.wait_for_timeout(600)
    tr.screenshot(path=OUT+'c_scores_open_white_en.png',clip={'x':0,'y':0,'width':1600,'height':900})
    print('det?',tr.evaluate("!!document.querySelector('.rv-det')"), 'theme',tr.evaluate("document.documentElement.getAttribute('data-theme')"))
    # 2. black, Japanese (switch with the page's own button)
    theme('dark'); tr.evaluate("document.getElementById('langbtn').click()"); tr.wait_for_timeout(1500)
    print('lang',tr.evaluate("window.USM_LANG"),'det still open?',tr.evaluate("!!document.querySelector('.rv-det')"))
    if not tr.evaluate("!!document.querySelector('.rv-det')"):
        tr.evaluate("(()=>{const b=document.querySelector('[data-bd-rv=\"open\"][data-team=\"T5\"]'); b&&b.click()})()"); tr.wait_for_timeout(700)
    tr.screenshot(path=OUT+'c_scores_open_black_ja.png',clip={'x':0,'y':0,'width':1600,'height':900})
    print('EN left in Scores view (ja):'); [print('   ',x) for x in tr.evaluate(ASCII,'.rv-round, .rv-tab, .rv-det, .rv-dash, .rv-perf')]
    print('round text ja:',(tr.evaluate("(document.querySelector('.rv-round')||{}).innerText") or '')[:700])
    # 3. white, Japanese
    theme('light'); tr.wait_for_timeout(300); tr.screenshot(path=OUT+'c_scores_open_white_ja.png',clip={'x':0,'y':0,'width':1600,'height':900})
    # 4. Scoreboard with the Day 4 board, Japanese, black then white
    theme('dark'); tr.evaluate("document.getElementById('m-games').click()"); tr.wait_for_timeout(700)
    tr.evaluate("(()=>{const b=document.querySelector('[data-gm-pick=BOARD]'); b&&b.click()})()"); tr.wait_for_timeout(900)
    print('board?',tr.evaluate("!!document.getElementById('d4-board')"))
    tr.evaluate("document.getElementById('d4-board')?.scrollIntoView()"); tr.wait_for_timeout(300)
    tr.screenshot(path=OUT+'c_board_black_ja.png')
    print('EN left on the Day 4 board (ja):'); [print('   ',x) for x in tr.evaluate(ASCII,'#d4-board')]
    print('board text ja:',(tr.evaluate("(document.getElementById('d4-board')||{}).innerText") or '')[:900])
    theme('light'); tr.wait_for_timeout(300); tr.screenshot(path=OUT+'c_board_white_ja.png')
    # 5. back to English, D4-P page button, white
    tr.evaluate("document.getElementById('langbtn').click()"); tr.wait_for_timeout(1200)
    tr.evaluate("document.getElementById('d4-board')?.scrollIntoView()"); tr.wait_for_timeout(300)
    tr.screenshot(path=OUT+'c_board_white_en.png')
    print('errs',tr.errs[:3]); R.close()
