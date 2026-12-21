"""t_k698.py (v698, Jacques 3 Dec 2026 11:08, the full review): what the review found is put right, and nothing else moved.
   'Take the lead' and 'Actual size' can be read on both backgrounds; no empty band above the Day 4 Review and Scores views;
   LEAD is not cut in the trainer's Team window; the Day 4 sheet and the view of a team's project are in Japanese in Japanese mode.
   usage: [NAV_HTML=/path/page.html] python3 t_k698.py"""
import sys,json,re; sys.path.insert(0,'/home/claude/tests')
src=open('/home/claude/tests/t_lead690.py').read(); sys.argv=sys.argv[:1]; exec(src[:src.index("CASES=[")])
CON="""(sel)=>{const e=typeof sel==='string'?document.querySelector(sel):sel; if(!e) return null; const P=c=>{const m=String(c).match(/[\\d.]+/g)||[];return [+m[0]||0,+m[1]||0,+m[2]||0,m.length>3?+m[3]:1]};
 const L=c=>{const f=v=>{v/=255;return v<=0.03928?v/12.92:Math.pow((v+0.055)/1.055,2.4)};return 0.2126*f(c[0])+0.7152*f(c[1])+0.0722*f(c[2])};
 let a=e,bg=null; while(a&&a.nodeType===1){const b=P(getComputedStyle(a).backgroundColor); if(b[3]>=1){bg=b;break} a=a.parentElement} bg=bg||[255,255,255,1];
 const c=P(getComputedStyle(e).color), la=L(c), lb=L(bg); return {r:Math.round((Math.max(la,lb)+0.05)/(Math.min(la,lb)+0.05)*100)/100, text:e.textContent.trim(), color:getComputedStyle(e).color, bg:getComputedStyle(a||e).backgroundColor}}"""
def theme(pg,t):
    if pg.evaluate("document.documentElement.dataset.theme")!=t: pg.evaluate("document.getElementById('themebtn').click()"); pg.wait_for_timeout(450)
def lang(pg,l):
    if pg.evaluate("document.documentElement.lang")!=l: pg.evaluate("document.getElementById('langbtn').click()"); pg.wait_for_timeout(1000)
def four(pg,sel):
    """contrast of one element on white and black, in English and Japanese"""
    out={}
    for t in ('light','dark'):
        theme(pg,t)
        for l in ('en','ja'): lang(pg,l); out[t+'/'+l]=pg.evaluate(CON,sel)
    lang(pg,'en'); theme(pg,'light'); return out
TOP="(()=>{const h=document.querySelector('header.top').getBoundingClientRect(), m=document.querySelector('main').getBoundingClientRect(), s=document.getElementById('appsplit'), a=document.querySelector('.app>aside'); return {gap:Math.round(m.top-h.bottom), split:s?getComputedStyle(s).display:'', aside:a?getComputedStyle(a).display:'', noleft:document.body.classList.contains('bd-noleft')}})()"
with sync_playwright() as p:
    R=Room(p); S=R.store; tr=R.seat('trainer',owner=True,uid='u_owner')
    def pick(pg,t): pop(pg); pg.select_option('#wb-team',t); pg.wait_for_timeout(900); R.sync(); R.sync(); unpop(pg)
    a=R.seat('A',uid='u_t1',who='Ben'); pick(a,'T1'); a.evaluate("(w)=>{localStorage.setItem('usm-work',JSON.stringify(w))}",M3); R.reload(a); work(a); a.wait_for_timeout(1500); R.sync(1200)
    m=R.seat('M',uid='u_t1',who='Aiko'); pick(m,'T1'); R.reload(m); work(m); m.wait_for_timeout(1200); R.sync(1200)
    b=R.seat('B',uid='u_t2',who='Chen'); pick(b,'T2'); b.evaluate("(w)=>{localStorage.setItem('usm-work',JSON.stringify(w))}",M1); R.reload(b); work(b); b.wait_for_timeout(1500); R.sync(1200)
    o=R.seat('O',uid='u_t3',who='Dai'); pick(o,'T3'); R.reload(o); work(o); o.wait_for_timeout(1200); R.sync(1200)
    tpop(tr)
    for _ in range(2): tr.evaluate("document.querySelector('#tmpop [data-tm-release=\"T3\"]').click()"); tr.wait_for_timeout(500); R.sync()
    unpop(tr); R.sync(1500)
    ok('the room: Team 1 lead and member, Team 2 lead, Team 3 with no lead', 'lead' in hud(a) and 'member' in hud(m) and 'lead' in hud(b) and 'no lead' in hud(o), [hud(s) for s in (a,m,b,o)])
    # ---- 1. Take the lead
    c=four(o,'[data-bd-act="takelead"]')
    ok('"Take the lead" can be read on white and on black, in English and in Japanese (contrast 4.5 or more)', all(v and v['r']>=4.5 and v['text'] for v in c.values()), c)
    ok('... the line itself is still red with white lettering', o.evaluate("(()=>{const b=document.querySelector('#detail .tm-band'); const c=getComputedStyle(b); return [c.backgroundColor,c.color]})()")==['rgb(192, 0, 0)','rgb(255, 255, 255)'], o.evaluate("(()=>{const b=document.querySelector('#detail .tm-band'); const c=getComputedStyle(b); return [c.backgroundColor,c.color]})()"))
    o.evaluate("document.querySelector('[data-bd-act=\"takelead\"]').click()"); o.wait_for_timeout(1500); R.sync(); R.sync(1500)
    ok('... and it still does its work: the machine is the lead of its team', 'lead' in hud(o) and 'no lead' not in hud(o) and (S.get('lead/T3') or {}).get('dev')==dev(o), (hud(o),S.get('lead/T3')))
    # ---- 2. Actual size
    a.evaluate("document.querySelector('[data-bd-grow=\"all\"]').click()"); a.wait_for_timeout(700)
    c=four(a,'.bd-fits .bd-fit.on')
    ok('"Actual size" can be read on white and on black, in English and in Japanese', all(v and v['r']>=4.5 and v['text'] for v in c.values()), c)
    a.evaluate("document.querySelector('[data-bd-grow=\"actual\"]').click()"); a.wait_for_timeout(600)
    ok('... and it still does its work: back to the normal scale, "See everything" is offered again', a.evaluate("!!document.querySelector('[data-bd-grow=\"all\"]') && !document.querySelector('.bd-fits .bd-fit.on')"), '')
    # ---- 3. no empty band above the Day 4 views
    tr.evaluate("location.hash='#game-D4-P'"); tr.wait_for_timeout(1200); tr.evaluate("document.querySelector('[data-gm-act=\"canvas\"]').click()"); tr.wait_for_timeout(1200)
    g0=tr.evaluate(TOP); tr.evaluate("document.querySelector('[data-bd-view=\"dash\"]').click()"); tr.wait_for_timeout(1000); g1=tr.evaluate(TOP)
    ok('trainer, Day 4: on the canvas the icon panel and its divider are there; on Scores both are gone and the view starts under the header', g0['aside']!='none' and g0['split']!='none' and abs(g0['gap'])<=2 and g1['noleft'] and g1['aside']=='none' and g1['split']=='none' and abs(g1['gap'])<=2, (g0,g1))
    tr.evaluate("document.querySelector('[data-bd-rv=\"draw\"]').click()"); tr.wait_for_timeout(700); tr.evaluate("document.querySelector('[data-bd-rv=\"perf\"][data-team=\"T1\"]').click()"); tr.wait_for_timeout(900); R.sync(); R.sync()
    def review(s): s.evaluate("location.hash='#game-D4-P'"); s.wait_for_timeout(1500); s.evaluate("document.querySelector('[data-gm-act=\"canvas\"]')?.click()"); s.wait_for_timeout(1300); s.evaluate("document.querySelector('[data-bd-view=\"review\"]')?.click()"); s.wait_for_timeout(1200); R.sync(); s.wait_for_timeout(400)
    review(b); g2=b.evaluate(TOP); review(a); g3=a.evaluate(TOP)
    ok('a team machine, Day 4 Review (another team\'s lead, and the presenting lead): the view starts under the header, no empty band', all(g['noleft'] and g['split']=='none' and abs(g['gap'])<=2 for g in (g2,g3)), (g2,g3))
    b.evaluate("document.querySelector('[data-bd-view=\"canvas\"]').click()"); b.wait_for_timeout(900); g4=b.evaluate(TOP)
    ok('... back on its own canvas the icon panel and the divider are there again', (not g4['noleft']) and g4['aside']!='none' and g4['split']!='none' and abs(g4['gap'])<=2, g4)
    # ---- 4. LEAD is not cut
    def cut(l):
        lang(tr,l); tpop(tr); tr.wait_for_timeout(900); r=tr.evaluate("[...document.querySelectorAll('#tmpop .tm-rmach .tm-c1')].filter(e=>/lead|リード/i.test(e.textContent)).map(e=>[e.textContent.replace(/\\s+/g,' ').trim(), e.scrollWidth, e.clientWidth])"); unpop(tr); return r
    ce=cut('en'); cj=cut('ja'); lang(tr,'en')
    ok('trainer\'s Team window: the label of a lead machine with no colour ("Machine 1-1 LEAD") is whole, in English and in Japanese', len(ce)>=2 and len(cj)>=2 and all(x[1]<=x[2]+1 for x in ce+cj) and any(x[0].startswith('Machine') for x in ce), (ce,cj))
    # ---- 4b. the lead's name is the same in the heading, in the line 'Lead' and in the machine's own line
    q=R.seat('Q',uid='u_t4',who=''); pick(q,'T4'); pop(q); q.fill('#tm-me','Quin'); q.dispatch_event('#tm-me','change'); q.wait_for_timeout(500); unpop(q); R.sync(); R.sync(900)
    def names(team):
        tpop(tr); tr.wait_for_timeout(900)
        r=tr.evaluate("(n)=>{const d=[...document.querySelectorAll('#tmpop details.tm-grp')].find(d=>d.querySelector('summary').textContent.includes(n)); if(!d) return null; const T=e=>e?e.innerText.replace(/\\s+/g,' ').trim():''; return {head:T(d.querySelector('summary .tm-g5')), lead:T(d.querySelector('.tm-leadrow .tm-c2')), mach:T(d.querySelector('.tm-rmach .tm-c2'))}}",team); unpop(tr); return r
    r=names('Team 4')
    ok('trainer\'s Team window: a lead that typed its name AFTER joining: the heading, the line Lead and the machine\'s own line all read that name', bool(r) and r['head'].endswith('Quin') and r['lead']=='Quin' and r['mach']=='Quin', (r,(S.get('lead/T4') or {}).get('who')))
    # ---- 4c. the other way round (Jacques's screenshot of 10:52: heading 'lead <a name>', line 'Lead <another name>'): the record of the lead holds the name, the machine's own line holds none
    D={'seat/T5__zz11aa22':{'team':'T5','dev':'zz11aa22','who':'','uid':'u_t5','col':'','at':'2026-12-03T09:04:00.000Z','since':'2026-12-03T09:04:00.000Z'},'lead/T5':{'team':'T5','dev':'zz11aa22','who':'Zed','since':'2026-12-03T09:04:00.000Z','from':'take'}}
    for k,v in D.items():
        R.store[k]=v
        for s_ in R.seats: s_.evaluate("([p,j])=>window.__dbrecv&&window.__dbrecv(p,j)",[k,json.dumps(v)])
    tr.wait_for_timeout(600); r=names('Team 5')
    ok('trainer\'s Team window: a lead whose record holds the name while its machine\'s line holds none: the heading and the line Lead read the name, not the machine\'s code', bool(r) and r['head'].endswith('Zed') and r['lead']=='Zed' and 'zz11' not in r['head'], r)
    # ---- 5. Japanese
    b.evaluate("document.querySelector('[data-bd-view=\"review\"]').click()"); b.wait_for_timeout(900); b.evaluate("document.querySelector('[data-bd-team=\"T1\"]').click()"); b.wait_for_timeout(1200); b.evaluate("document.querySelector('[data-rv-present]').click()"); b.wait_for_timeout(1600)
    lang(b,'ja'); h=b.evaluate("(document.querySelector('.rvs h4.sec')||{}).innerText||''").replace('\n',' '); nav=b.evaluate("(document.querySelector('.bia-pnav')||{}).innerText||''").replace('\n',' ')
    ok('Japanese, the Day 4 sheet: the heading reads 私たちのシート · 価値 and the button to the next pass 脅威 →', h.startswith('私たちのシート · 価値') and '脅威 →' in nav and 'Our sheet' not in h and 'Threat' not in nav, (h,nav))
    b.evaluate("document.querySelector('[data-bia-act=\"pass\"][data-bia-pass=\"4\"]').click()"); b.wait_for_timeout(900)
    h=b.evaluate("(document.querySelector('.rvs h4.sec')||{}).innerText||''").replace('\n',' '); nav=b.evaluate("(document.querySelector('.bia-pnav')||{}).innerText||''").replace('\n',' '); pj=b.evaluate("[...document.querySelectorAll('#detail h4.sec')].map(e=>e.innerText.trim())")
    ok('... on the Close pass: 私たちのシート · まとめ, the button back ← 検証, the heading 規制への射影', h.startswith('私たちのシート · まとめ') and '← 検証' in nav and any(x.startswith('規制への射影') for x in pj), (h,nav,pj))
    lang(b,'en'); h=b.evaluate("(document.querySelector('.rvs h4.sec')||{}).innerText||''").replace('\n',' ')
    ok('... and back in English it reads Our sheet · Close', h.upper().startswith('OUR SHEET · CLOSE'), h)
    work(tr); tr.select_option('#bd-team','T1'); tr.wait_for_timeout(900); lang(tr,'ja')
    tv=tr.evaluate("document.getElementById('detail').innerText")
    ok('Japanese, the trainer views a team\'s project: 相手のPAE（順に読む）, ← 全チーム, チーム 1 として作業, 相手のプロジェクトを消去', all(x in tv for x in ('相手のPAE（順に読む）','← 全チーム','チーム 1 として作業','相手のプロジェクトを消去')) and 'Their PAE' not in tv and 'Work as' not in tv, [l for l in tv.split('\n') if re.search(r'Their|Work as|All teams|Clear their|相手|全チーム|として作業',l)][:8])
    lang(tr,'en')
    lang(m,'ja'); hw=m.evaluate("(()=>{const e=document.getElementById('tmhud'); return [e.textContent.trim(), e.scrollWidth, e.clientWidth]})()"); lang(m,'en')
    ok('Japanese, a member machine: its status button is whole', 'メンバー' in hw[0] and hw[1]<=hw[2]+1, hw)
    # ---- 6. Day 4 after the lock (second part of the review): the feedback a team reads, the line of the round, no steps, no waiting line
    RVD={'id':'D4-P__T2__T1','game':'D4-P','from':'T2','to':'T1','by':'lead','scores':[5,5,5,4,4,4,3,3,3,4,4,4,5,5,5],'total':63,'max':75,'finding':'','why':['why one','why two','why three','why four','why five'],'t':'2026-12-04T09:00:00Z','ok':None}
    R.store['reviews/D4-P__T2__T1']=RVD
    for s_ in R.seats: s_.evaluate("([p,j])=>window.__dbrecv&&window.__dbrecv(p,j)",['reviews/D4-P__T2__T1',json.dumps(RVD)])
    game(tr,'D4-P'); tr.wait_for_timeout(500); canvas(tr); tr.wait_for_timeout(600); tr.evaluate("document.querySelector('[data-bd-view=\"dash\"]').click()"); tr.wait_for_timeout(1000)
    if 'T1' in ((S.get('wb/_round') or {}).get('perf') or []): tr.evaluate("document.querySelector('[data-bd-rv=\"perf\"][data-team=\"T1\"]').click()"); tr.wait_for_timeout(800); R.sync(); R.sync()
    VIEW="(()=>{const s=document.querySelector('#detail .rv-fb'), d=document.getElementById('detail'); return {h:s?s.querySelector('h4').innerText.replace(/\\s+/g,' ').trim():'', th:s?[...s.querySelectorAll('tbody th')].map(e=>{const x=e.querySelector('span')||e; return [x.textContent.trim(), getComputedStyle(x).color]}):[], steps:!!d.querySelector('.pg-steps'), round:(d.querySelector('.rv-round .gm-muted')||{}).innerText||'', all:d.innerText}})()"
    def review2(s_): game(s_,'D4-P'); s_.wait_for_timeout(400); canvas(s_); s_.wait_for_timeout(400); s_.evaluate("document.querySelector('[data-bd-view=\"review\"]').click()"); s_.wait_for_timeout(1200); R.sync(); s_.wait_for_timeout(400)   # from anywhere: through the games list (machine B is inside the presenting team's BIA)
    review2(b); v0=b.evaluate(VIEW)
    ok('before the lock, with nobody presenting, a team reads as before: the three steps, the waiting line, "The trainer has not named the performing team yet"', v0['steps'] and 'Waiting for the trainer to name the presenting team.' in v0['all'] and v0['round'].strip()=='The trainer has not named the performing team yet', (v0['steps'],v0['round']))
    tr.evaluate("document.querySelector('[data-bd-rv=\"lock\"]').click()"); tr.wait_for_timeout(900); R.sync(); R.sync()
    ok('the trainer locks the round', (S.get('wb/_round') or {}).get('locked') is True and not (S.get('wb/_round') or {}).get('perf'), S.get('wb/_round'))
    review(a); va=a.evaluate(VIEW); ink=a.evaluate("getComputedStyle(document.body).color")
    WANT=[['Value','rgb(255, 192, 0)'],['Threat','rgb(192, 0, 0)'],['Security','rgb(0, 0, 255)'],['Validation','rgb(255, 153, 0)'],['Close',ink]]
    ok('after the lock, the team that presented: the five pass names in their colours (Validation orange, Close in the ink of the page)', va['th']==WANT, va['th'])
    ok('... the heading says "1 sheet", not "1 sheets"', '· 1 SHEET ·' in va['h'].upper() and 'SHEETS' not in va['h'].upper(), va['h'])
    ok('... "The round is locked"; no steps, no waiting line', va['round'].strip()=='The round is locked' and not va['steps'] and 'Waiting for the trainer' not in va['all'] and 'has not named' not in va['all'], (va['round'],va['steps']))
    lang(a,'ja'); vj=a.evaluate(VIEW); lang(a,'en')
    ok('... in Japanese: the same colours on 価値 脅威 セキュリティ 検証 まとめ, "1 シート", ラウンドは締め切り済み', [x[0] for x in vj['th']]==['価値','脅威','セキュリティ','検証','まとめ'] and [x[1] for x in vj['th']]==[x[1] for x in WANT] and '1 シート' in vj['h'] and vj['round'].strip()=='ラウンドは締め切り済み', (vj['th'],vj['h'],vj['round']))
    review2(b); vb=b.evaluate(VIEW)
    ok('after the lock, a team nobody wrote about: "No sheet was sent about your team.", "The round is locked", no steps, no waiting line', 'No sheet was sent about your team.' in vb['all'] and vb['round'].strip()=='The round is locked' and not vb['steps'] and 'Waiting for the trainer' not in vb['all'], (vb['round'],vb['steps'],vb['all'][:200]))
    # ---- 7. the icon key on the black background
    theme(tr,'dark'); tr.evaluate("document.getElementById('uk-legend').click()"); tr.wait_for_timeout(600)
    k1=tr.evaluate(CON,'.lbx .lbx-h a'); k2=tr.evaluate(CON,'.lbx .lbx-h .gm-muted'); tr.evaluate("document.getElementById('lbx-x').click()"); tr.wait_for_timeout(300); theme(tr,'light')
    ok('the icon key on the black background: "Open full size" and the sub-title can be read on the white card of the legend (contrast 4.5 or more)', bool(k1) and k1['r']>=4.5 and bool(k2) and k2['r']>=4.5 and k1['bg']=='rgb(255, 255, 255)', (k1,k2))
    # ---- 8. Japanese, a notebook of the Workbench
    tr.evaluate("document.getElementById('m-work').click()"); tr.wait_for_timeout(900); tr.evaluate("document.querySelector('[data-wb-act=\"new\"]').click()"); tr.wait_for_timeout(900)
    lang(tr,'ja'); e1=tr.evaluate("(document.querySelector('.wb-empty b')||{}).textContent||''"); lang(tr,'en')
    tr.fill('#wb-ask','which threats for payment data'); tr.press('#wb-ask','Enter'); tr.wait_for_timeout(1500)
    lang(tr,'ja'); e2=tr.evaluate("[...document.querySelectorAll('.wb-rh h4.sec')].map(e=>e.textContent.trim())"); lang(tr,'en')
    ok('Japanese, a notebook of the Workbench: 空のテーブルです。 and the heading 回答', e1.strip()=='空のテーブルです。' and '回答' in e2, (e1,e2))
    errs=[(s.name,x) for s in R.seats for x in s.errs]; ok('no page error on any machine', not errs, errs[:4])
    R.close()
print(f'\n{sum(OKS)} of {len(OKS)} passed'); sys.exit(0 if all(OKS) else 1)
# Copy made for Navigator_v712_source on 19 Dec 2026: in one comment (section 4c) two names quoted from a screenshot were replaced by <a name> and <another name>.
