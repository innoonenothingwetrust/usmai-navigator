"""t_k699.py (v699, Jacques 3 Dec 2026 15:09: 'black' for Optimize in the BIA map, 'translate' for the Graph in Japanese; and the English
   that the second pass of the review found in the team views in Japanese mode).
   The lettering of the orange quadrant of the BIA map is black, the three others white; in Japanese mode the team views, the Graph (kinds of
   connection, Network picture, ATT&CK coverage) and the PAE page read in Japanese; back in English every line reads as before.
   usage: [NAV_HTML=/path/page.html] python3 t_k699.py"""
import sys,json,re; sys.path.insert(0,'/home/claude/tests')
src=open('/home/claude/tests/t_lead690.py').read(); sys.argv=sys.argv[:1]; exec(src[:src.index("CASES=[")])
def theme(pg,t):
    if pg.evaluate("document.documentElement.dataset.theme")!=t: pg.evaluate("document.getElementById('themebtn').click()"); pg.wait_for_timeout(450)
def lang(pg,l):
    if pg.evaluate("document.documentElement.lang")!=l: pg.evaluate("document.getElementById('langbtn').click()"); pg.wait_for_timeout(1000)
T=lambda pg,sel: pg.evaluate("(s)=>{const e=document.querySelector(s); return e?e.innerText.replace(/\\s+/g,' ').trim():''}",sel)
EN=re.compile(r'[A-Za-z]{4,}')
def left(t,allow=''):
    """English words left in a Japanese line, names allowed"""
    return EN.findall(re.sub(r'ATT&CK|MITRE|Enterprise|PAEs?|NIST|CRI Profile|Ctrl|Team|Ben|Aiko|Chen|Quin|more|USM|'+(allow or 'zzzz'),'',t))
with sync_playwright() as p:
    R=Room(p); S=R.store; tr=R.seat('trainer',owner=True,uid='u_owner')
    def pick(pg,t): pop(pg); pg.select_option('#wb-team',t); pg.wait_for_timeout(900); R.sync(); R.sync(); unpop(pg)
    a=R.seat('A',uid='u_t1',who='Ben'); pick(a,'T1'); a.evaluate("(w)=>{localStorage.setItem('usm-work',JSON.stringify(w))}",M3); R.reload(a); work(a); a.wait_for_timeout(1500); R.sync(1200)
    m=R.seat('M',uid='u_t1',who='Aiko'); pick(m,'T1'); R.reload(m); work(m); m.wait_for_timeout(1200); R.sync(1200)
    b=R.seat('B',uid='u_t2',who='Chen'); pick(b,'T2'); b.evaluate("(w)=>{localStorage.setItem('usm-work',JSON.stringify(w))}",M1); R.reload(b); work(b); b.wait_for_timeout(1500); R.sync(1200)
    ok('the room: Team 1 lead and member, Team 2 lead', 'lead' in hud(a) and 'member' in hud(m) and 'lead' in hud(b), [hud(s) for s in (a,m,b)])
    # ---- 1. the line under the tabs and the two bands, English then Japanese then English again
    # the line under the tabs shows the state at rest just after a redraw, then 'Saved for the judges' / 'Backed up as your sandbox' once the save is done: both are read
    def rest(pg): pg.evaluate("document.querySelector('[data-bd-view=\"canvas\"]').click()"); pg.wait_for_timeout(350); return T(pg,'#bd-sync')
    def later(pg):
        for _ in range(12):
            t=T(pg,'#bd-sync')
            if not re.match(r'Saved and shared as|Your sandbox ·|チーム .+ として保存|あなたのサンドボックス ·',t): return t
            pg.wait_for_timeout(400)
        return T(pg,'#bd-sync')
    e1=rest(a); e2=rest(m); e1b=later(a); e2b=later(m); e3=T(a,'#detail .tm-band'); e4=T(m,'#detail .tm-band')
    ok('English, as before: "Saved and shared as Team 1 · work period · lead" then "Saved for the judges"; "Your sandbox · backed up for Team 1"; the two lines Lead and Member sandbox', e1=='Saved and shared as Team 1 · work period · lead' and e1b=='Saved for the judges' and e2=='Your sandbox · backed up for Team 1' and e3.startswith('Lead — this machine holds the team project.') and e4.startswith('Member sandbox — the team project lives on the lead’s machine (Ben); your work here is yours and is backed up for the team.'), (e1,e1b,e2,e2b,e3[:60],e4[:80]))
    lang(a,'ja'); lang(m,'ja'); j1=rest(a); j2=rest(m); j1b=later(a); j3=T(a,'#detail .tm-band'); j4=T(m,'#detail .tm-band')
    ok('Japanese, the lead: チーム 1 として保存・共有済み · 作業時間 · リード, then 審査員向けに保存しました; the line Lead says このマシンがチームのプロジェクトを保持しています', j1=='チーム 1 として保存・共有済み · 作業時間 · リード' and j1b=='審査員向けに保存しました' and 'このマシンがチームのプロジェクトを保持しています。' in j3 and not left(j3), (j1,j1b,j3))
    ok('Japanese, the member: あなたのサンドボックス · チーム 1 のためにバックアップ済み; the line Member sandbox names the lead (Ben) and has no English left', j2=='あなたのサンドボックス · チーム 1 のためにバックアップ済み' and 'リードのマシン（Ben）' in j4 and not left(j4), (j2,j4))
    # the member proposes: its line, and the lead's list
    lang(m,'en'); m.evaluate("(()=>{document.getElementById('pr-note').focus()})()"); m.keyboard.type('one more act'); m.evaluate("document.querySelector('[data-bd-act=\"propose\"]').click()"); m.wait_for_timeout(1800); R.sync(); R.sync(900)
    lang(m,'ja'); j5=T(m,'#detail .tm-pst')
    ok('Japanese, the member after "Propose to team": … に提案 · リードの確認待ち', bool(re.fullmatch(r'.+ に提案 · リードの確認待ち',j5)), j5)
    a.evaluate("document.querySelector('[data-bd-view=\"props\"]').click()"); a.wait_for_timeout(900); R.sync(500); j6=T(a,'#detail .bd-upd')
    ok('Japanese, the lead\'s Proposals list: アイコン n · リンク n · the time · the note as typed', bool(re.match(r'アイコン \d+ · リンク \d+ · .+ · one more act$',j6)), j6)
    lang(a,'en'); lang(m,'en'); e5=T(m,'#detail .tm-pst')
    ok('back in English the member reads "Proposed … · waiting for the lead"', bool(re.fullmatch(r'Proposed .+ · waiting for the lead',e5)), e5)
    a.evaluate("document.querySelector('[data-bd-view=\"canvas\"]')?.click()")
    # ---- 2. the Judge board of the trainer
    work(tr); tr.evaluate("document.querySelector('[data-bd-view=\"board\"]').click()"); tr.wait_for_timeout(900); lang(tr,'ja')
    cards=tr.evaluate("[...document.querySelectorAll('#detail .bd-card')].map(c=>c.innerText.replace(/\\s+/g,' ').trim())")
    c1=[c for c in cards if 'チーム 1' in c or 'Team 1' in c][:1]; c0=[c for c in cards if 'モデルはまだありません' in c][:1]
    ok('Japanese, the board of all teams: a team with a project reads 未完了のチェック n 件 (or the tick) and アイコン n · リンク n · 更新 …; a team without reads モデルはまだありません', bool(c1) and ('未完了のチェック' in c1[0] or '✓' in c1[0]) and bool(re.search(r'アイコン \d+ · リンク \d+ · 更新 ',c1[0])) and bool(c0) and 'open check' not in ' '.join(cards) and 'No model yet' not in ' '.join(cards), (c1,c0))
    lang(tr,'en')
    # ---- 3. Day 4: the sheet in Japanese
    tr.evaluate("location.hash='#game-D4-P'"); tr.wait_for_timeout(1200); tr.evaluate("document.querySelector('[data-gm-act=\"canvas\"]').click()"); tr.wait_for_timeout(1200); tr.evaluate("document.querySelector('[data-bd-view=\"dash\"]').click()"); tr.wait_for_timeout(1000)
    tr.evaluate("document.querySelector('[data-bd-rv=\"draw\"]').click()"); tr.wait_for_timeout(700); tr.evaluate("document.querySelector('[data-bd-rv=\"perf\"][data-team=\"T1\"]').click()"); tr.wait_for_timeout(900); R.sync(); R.sync()
    b.evaluate("location.hash='#game-D4-P'"); b.wait_for_timeout(1500); b.evaluate("document.querySelector('[data-gm-act=\"canvas\"]')?.click()"); b.wait_for_timeout(1300); b.evaluate("document.querySelector('[data-bd-view=\"review\"]')?.click()"); b.wait_for_timeout(1200); R.sync(); b.wait_for_timeout(400)
    b.evaluate("document.querySelector('[data-bd-team=\"T1\"]').click()"); b.wait_for_timeout(1200); b.evaluate("document.querySelector('[data-rv-present]').click()"); b.wait_for_timeout(1600); lang(b,'ja')
    sh=T(b,'.rvs'); ph=b.evaluate("(document.querySelector('textarea[data-bia-why]')||{}).placeholder||''")
    ok('Japanese, the Day 4 sheet: ツールの検出では … 件のルール違反, このリードマシンで入力します, the hint in the reasons box; no "the tool finds"', 'ツールの検出では' in sh and 'the tool finds' not in sh and 'このリードマシンで入力します' in sh and ph=='正しかった点、欠けていた点、説明されなかった点', (sh[:200],ph))
    b.evaluate("document.querySelector('[data-bia-act=\"pass\"][data-bia-pass=\"4\"]').click()"); b.wait_for_timeout(900); sh2=T(b,'.rvs'); ph2=b.evaluate("(document.querySelector('textarea[data-bia-find]')||{}).placeholder||''"); pj=T(b,'#detail')
    ok('... on the Close pass: 指摘を 1 つ：…, the hint of that box, and このチームは、プロジェクトを規制に射影していません。', '指摘を 1 つ：ノード、関係性、前提、証跡の不足、または網羅性の問題' in sh2 and ph2.startswith('正確に示してください') and 'このチームは、プロジェクトを規制に射影していません。' in pj, (sh2[-200:],ph2))
    lang(b,'en'); she=T(b,'.rvs')
    ok('... and back in English: "One finding: a node, relationship, assumption, evidence gap or coverage issue"', 'One finding: a node, relationship, assumption, evidence gap or coverage issue' in she, she[-160:])
    # ---- 4. the BIA map: Optimize black, the three others white, on both backgrounds
    work(tr); tr.select_option('.bd-exf select','bank|3'); tr.wait_for_timeout(1500); tr.evaluate("document.getElementById('m-bia').click()"); tr.wait_for_timeout(1200)
    tr.evaluate("(()=>{const e=[...document.querySelectorAll('[data-bia-step]')].find(x=>x.dataset.biaStep==='b'); e.click()})()"); tr.wait_for_timeout(900)
    QL="[...document.querySelectorAll('svg.bia-map text.bia-ql, svg.bia-map text.bia-qs')].map(t=>[t.textContent.trim(), getComputedStyle(t).fill])"
    q={}
    for th in ('light','dark'): theme(tr,th); q[th]=tr.evaluate(QL)
    theme(tr,'light')
    BL='rgb(0, 0, 0)'; WH='rgb(255, 255, 255)'
    good=all(len(v)>=8 and all((f==BL) == (t in ('Optimize','release over-protection')) for t,f in v) and all(f in (BL,WH) for t,f in v) for v in q.values())
    ok('BIA map: "Optimize" and "release over-protection" are black on the orange quadrant; Urgent, Maintain and Accept stay white; on white and on black', good, q)
    # ---- 5. the Graph in Japanese
    lang(tr,'en'); tr.evaluate("document.getElementById('m-graph').click()"); tr.wait_for_timeout(1500); tr.evaluate("document.querySelector('.gsi[data-gk=\"C:CA\"]').click()"); tr.wait_for_timeout(1800)
    ge=T(tr,'#detail'); lang(tr,'ja'); gj=T(tr,'#detail')
    ok('Graph, a security domain, English as before: Frameworks contributing, Targets protected, Receives hand-offs from, See which frameworks feed it', all(x.upper() in ge.upper() for x in ('Frameworks contributing','Targets protected','See which frameworks feed it')), ge[:300])
    ok('... in Japanese: 寄与するフレームワーク, 保護される対象, どのフレームワークが寄与しているかを見る; none of the English names left', all(x in gj for x in ('寄与するフレームワーク','保護される対象','どのフレームワークが寄与しているかを見る')) and not any(x.upper() in gj.upper() for x in ('Frameworks contributing','Targets protected','Receives hand-offs from','See which frameworks feed it')), gj[:300])
    lang(tr,'en'); tr.evaluate("document.querySelector('[data-gview=\"net\"]').click()"); tr.wait_for_timeout(2600); lang(tr,'ja')
    nc=T(tr,'#nwcard'); nb=tr.evaluate("(document.querySelector('[data-nwz=\"undo\"]')||{}).textContent||''"); nh=T(tr,'.nwhint')
    ok('Graph, the Network picture in Japanese: the card (とその直接リンク, the three hints, キャンバス上にノード n · リンク n), the button ↶ 最後に追加したものを取り除く, the line under the picture', 'とその直接リンク' in nc and 'ノードをクリックするとつながりが見えます' in nc and bool(re.search(r'キャンバス上にノード \d+ · リンク \d+',nc)) and not left(nc) and nb.strip()=='↶ 最後に追加したものを取り除く' and nh=='ドラッグで固定 · ダブルクリックで展開 · Ctrl + スクロールで拡大縮小', (nc,nb,nh))
    lang(tr,'en'); nce=T(tr,'#nwcard')
    ok('... and back in English: "… and its direct links", "nodes · … links on the canvas"', 'and its direct links' in nce and bool(re.search(r'\d+ nodes · \d+ links on the canvas',nce)), nce[:200])
    tr.evaluate("document.querySelector('.gsi[data-gk=\"V:attack\"]').click()"); tr.wait_for_timeout(1800); lang(tr,'ja'); at=T(tr,'#detail')
    ok('Graph, ATT&CK coverage in Japanese: the title, the explanation, 色分け, 対抗するPAE, フレームワークの裏付け, n 手法, すべてのサブ手法を展開 (no サブテクニック); the names of the tactics stay MITRE\'s', all(x in at for x in ('ATT&CKの網羅性','各セルは ATT&CK の手法 1 つで','色分け','対抗するPAE','フレームワークの裏付け','それに対抗する原則的なPAE')) and bool(re.search(r'\d+ 手法',at)) and 'サブ手法を展開' in at and 'サブテクニック' not in at and 'Initial Access' in at and 'Each cell is' not in at and 'Colour by' not in at, at[:400])
    lang(tr,'en')
    # ---- 6. a PAE page in Japanese
    tr.evaluate("location.hash='#PAE-IA-0002'"); tr.wait_for_timeout(1500); lang(tr,'ja'); pa=T(tr,'#detail')
    ok('a PAE page in Japanese: 支えるもの, 対抗するATT&CK手法 or このPAEが対抗する MITRE ATT&CK 手法, ユニバーサルコア …; no "Enabled by", no "Universal core"', ('支えるもの' in pa) and ('このPAEが対抗する MITRE ATT&CK 手法' in pa) and ('ユニバーサルコア：6 つ以上のフレームワークが要求。' in pa) and 'Enabled by' not in pa and 'Universal core' not in pa and 'techniques this PAE counters' not in pa, [l for l in re.split(r'(?<=。)|  ',pa) if re.search(r'支えるもの|ユニバーサル|MITRE',l)][:4])
    lang(tr,'en'); pe=T(tr,'#detail')
    ok('... and back in English: "Enabled by", "Universal core: six or more frameworks require it."', 'ENABLED BY' in pe.upper() and 'Universal core: six or more frameworks require it.' in pe, '')
    # ---- 7. the four cards of a PAE: on black no ground, a border and the lettering in the USM colour at 20 px; on white as before
    CARD="[...document.querySelectorAll('#detail .flow > .el')].map(e=>{const c=getComputedStyle(e), l=getComputedStyle(e.querySelector('.lab')), v=getComputedStyle(e.querySelector('.val')); return [e.className.split(' ').pop(), c.backgroundColor, c.borderTopWidth, c.borderTopColor, l.color, v.color, v.fontSize]})"
    tr.evaluate("location.hash='#PAE-CA-0105'"); tr.wait_for_timeout(1500)
    cl=tr.evaluate(CARD); theme(tr,'dark'); cd=tr.evaluate(CARD)
    mr=tr.evaluate("[...document.querySelectorAll('#detail .mr-row')].map(r=>[r.className.split(' ').pop(), getComputedStyle(r.querySelector('.mr-el')).color])"); pv=tr.evaluate("[...document.querySelectorAll('#detail svg.pv text.pv-h')].map(t=>[t.textContent.trim(), getComputedStyle(t).fill])")
    COL={'g':'rgb(255, 192, 0)','r':'rgb(192, 0, 0)','b':'rgb(0, 0, 255)','o':'rgb(255, 153, 0)'}; TINT={'g':'rgb(255, 244, 214)','r':'rgb(251, 228, 226)','b':'rgb(228, 232, 255)','o':'rgb(255, 235, 210)'}
    ok('a PAE on black: each of the four cards has no ground, a 2 px border, its name and its statement in its USM colour; the statement keeps its size (16 px, as on white)', len(cd)==4 and all(x[1]=='rgba(0, 0, 0, 0)' and x[2]=='2px' and x[3]==COL[x[0]] and x[4]==COL[x[0]] and x[5]==COL[x[0]] and x[6]=='16px' for x in cd), cd)
    ok('... the table under the cards: Threat red, Security blue; above the diagram THREAT red, SECURITY blue', dict(mr).get('r')==COL['r'] and dict(mr).get('b')==COL['b'] and dict(pv).get('THREAT')==COL['r'] and dict(pv).get('SECURITY')==COL['b'], (mr,pv))
    ok('the same PAE on white is as before: the light shade as ground, no border, the statement in black at 16 px', len(cl)==4 and all(x[1]==TINT[x[0]] and x[2]=='0px' and x[4]==COL[x[0]] and x[5]=='rgb(17, 17, 17)' and x[6]=='16px' for x in cl), cl)
    # the four other places that show the same four cards: the reading panel beside the PAE page, the Graph's page of a PAE, the Step card of a route, the Details panel of the Network picture
    CARDS="(sel)=>[...document.querySelectorAll(sel)].map(e=>{const c=getComputedStyle(e), l=getComputedStyle(e.querySelector('.lab')), v=getComputedStyle(e.querySelector('.val')); return [e.className.split(' ').pop(), c.backgroundColor, c.borderTopWidth, c.borderTopColor, l.color, v.color, v.fontSize]})"
    # for a row of cards: the number of columns, the width of the cards, and the lettering that runs past its own card
    FIT="""(sel)=>{const f=document.querySelector(sel+' .flow'); if(!f) return null; const cols=getComputedStyle(f).gridTemplateColumns.split(' ').length; let w=0, out=[];
      for(const e of f.querySelectorAll(':scope > .el')){ const r=e.getBoundingClientRect(); w=Math.round(r.width); const t=document.createTreeWalker(e,NodeFilter.SHOW_TEXT); let n;
        while(n=t.nextNode()){ if(!n.nodeValue.trim()) continue; const g=document.createRange(); g.selectNodeContents(n); for(const q of g.getClientRects()){ if(q.width<1) continue; if(q.right>r.right+0.5||q.left<r.left-0.5||q.bottom>r.bottom+0.5){ out.push(n.nodeValue.trim().slice(0,30)); break; } } } }
      return {cols, w, out}}"""
    def places(pg):
        out={}; fit={}
        pg.evaluate("location.hash='#PAE-CA-0105'"); pg.wait_for_timeout(1500)
        if not pg.evaluate("!!document.querySelector('#detail [data-ggo]')"): pg.evaluate("document.querySelector('#detail [data-gpae]').click()"); pg.wait_for_timeout(1500)   # already in the Graph: back to the PAE page first
        fit['page']=pg.evaluate(FIT,'#detail .xmain')
        k=pg.evaluate("([...document.querySelectorAll('#xcard [data-gk]')].map(e=>e.dataset.gk).find(k=>k.startsWith('P:')))||''")
        pg.evaluate("(k)=>document.querySelector('#xcard [data-gk=\"'+k+'\"]').click()",k); pg.wait_for_timeout(1200); out['reading']=pg.evaluate(CARDS,'#xcard .flow > .el'); fit['reading']=pg.evaluate(FIT,'#xcard')
        fit['reading_table']=pg.evaluate("[...document.querySelectorAll('#xcard .mr-row')].map(r=>getComputedStyle(r).gridTemplateColumns.split(' ').length)")
        pg.evaluate("document.querySelector('#xcard [data-x=\"root\"]').click()"); pg.wait_for_timeout(500)
        pg.evaluate("document.querySelector('#detail [data-ggo]').click()"); pg.wait_for_timeout(1800)
        if pg.evaluate("!!document.querySelector('[data-gview=\"map\"]') && !document.querySelector('#detail .flow')"): pg.evaluate("document.querySelector('[data-gview=\"map\"]').click()"); pg.wait_for_timeout(1500)
        out['graph']=pg.evaluate(CARDS,'#detail .flow > .el'); fit['graph']=pg.evaluate(FIT,'#detail')
        pg.fill('#gto','payment'); pg.wait_for_timeout(700); pg.evaluate("document.querySelector('#gsug [data-gi]').dispatchEvent(new MouseEvent('mousedown',{bubbles:true,cancelable:true}))"); pg.wait_for_timeout(1800)
        pg.evaluate("[...document.querySelectorAll('.rnode')].find(e=>e.dataset.rtk.startsWith('P:')).click()"); pg.wait_for_timeout(900); out['route']=pg.evaluate(CARDS,'#rtcard .flow > .el'); fit['route']=pg.evaluate(FIT,'#rtcard')
        pg.evaluate("document.querySelector('#detail .gacts [data-gk^=\"P:\"]').click()"); pg.wait_for_timeout(1800)
        pg.evaluate("document.querySelector('[data-gview=\"net\"]').click()"); pg.wait_for_timeout(2800)
        pg.evaluate("(document.querySelector('#nwsvg g.nwn.ctr')||document.querySelector('#nwsvg g.nwn')).focus()"); pg.keyboard.press('Enter'); pg.wait_for_timeout(900)
        pg.evaluate("document.querySelector('[data-nwa=\"peek\"]').click()"); pg.wait_for_timeout(900); out['details']=pg.evaluate(CARDS,'#peek .flow > .el'); fit['details']=pg.evaluate(FIT,'#peek')
        pg.evaluate("document.querySelector('[data-peek=\"close\"]').click()"); pg.wait_for_timeout(300); pg.evaluate("document.querySelector('[data-gview=\"map\"]').click()"); pg.wait_for_timeout(1200)
        return out, fit
    pd,fd=places(tr)
    new=lambda rows,size: len(rows)==4 and all(x[1]=='rgba(0, 0, 0, 0)' and x[2]=='2px' and x[3]==COL[x[0]] and x[4]==COL[x[0]] and x[5]==COL[x[0]] and x[6]==size for x in rows)
    ok('on black, the reading panel beside the PAE page with another PAE read in it: the same look, the statement at 16 px', new(pd['reading'],'16px'), pd['reading'])
    ok('on black, the Graph\'s page of the same PAE: the same look, the statement at 16 px', new(pd['graph'],'16px'), pd['graph'])
    ok('on black, the Step card of a route (Graph, "Connect"): the same look, the statement at 16 px', new(pd['route'],'16px'), pd['route'])
    ok('on black, the Details panel of the Network picture: the same look, the statement at its size of before (13.5 px)', new(pd['details'],'13.5px'), pd['details'])
    theme(tr,'light'); pl,fl=places(tr)
    old=lambda rows,size: len(rows)==4 and all(x[1]==TINT[x[0]] and x[2]=='0px' and x[4]==COL[x[0]] and x[5]=='rgb(17, 17, 17)' and x[6]==size for x in rows)
    ok('on white the four places keep the light shade as ground, no border, the statement in black (16, 16, 16 and 13.5 px)', old(pl['reading'],'16px') and old(pl['graph'],'16px') and old(pl['route'],'16px') and old(pl['details'],'13.5px'), pl)
    # ---- 8. the lettering stays inside its card (window of 1440 x 900: the size of the machines of this test)
    for nm,f in (('black',fd),('white',fl)):
        ok('window 1440 px, '+nm+': the four cards of the PAE page stand two by two beside the reading panel (cards wider than 250 px) and no lettering runs out of a card', f['page'] and f['page']['cols']==2 and f['page']['w']>250 and not f['page']['out'], f['page'])
        ok('... '+nm+': a PAE read in the reading panel has its four cards in one column (wider than 250 px), the table under them in one column, no lettering out of a card', f['reading'] and f['reading']['cols']==1 and f['reading']['w']>250 and not f['reading']['out'] and f['reading_table'] and all(c==1 for c in f['reading_table']), (f['reading'],f['reading_table']))
        ok('... '+nm+': Graph page (four in a row), Step card (one column), Details panel (four in a row): no lettering out of a card', all(f[k] and not f[k]['out'] for k in ('graph','route','details')) and f['graph']['cols']==4 and f['route']['cols']==1 and f['details']['cols']==4, {k:f[k] for k in ('graph','route','details')})
    # a sample of PAE pages at 1440 px, then the same PAE in a wide window and in a window of 1680 px
    ids=tr.evaluate("JSON.parse(document.getElementById('data').textContent).paes.map(p=>p.id)"); S=ids[::max(1,len(ids)//60)][:60]; bad=[]
    tr.evaluate("document.getElementById('m-expr')?.click()"); tr.wait_for_timeout(600)
    for i in S:
        tr.evaluate("(h)=>{location.hash=h}",'#'+i); tr.wait_for_timeout(140); f=tr.evaluate(FIT,'#detail .xmain')
        if not f or f['out'] or f['cols']!=2: bad.append((i,f))
    ok('window 1440 px, white: on %d PAE pages across the model, none has lettering that runs out of a card (v698: about 4 in 10)'%len(S), len(S)>=50 and not bad, bad[:4])
    tr.set_viewport_size({'width':1900,'height':1000}); tr.wait_for_timeout(700); tr.evaluate("location.hash='#PAE-CA-0105'"); tr.wait_for_timeout(1200); f19=tr.evaluate(FIT,'#detail .xmain')
    tr.set_viewport_size({'width':1680,'height':1000}); tr.wait_for_timeout(700); f16=tr.evaluate(FIT,'#detail .xmain')
    tr.set_viewport_size({'width':1440,'height':900}); tr.wait_for_timeout(700)
    ok('window 1900 px: the four cards stay in one row, as before (cards wider than 230 px); window 1680 px: one row (cards wider than 185 px); no lettering out of a card', f19 and f19['cols']==4 and f19['w']>230 and not f19['out'] and f16 and f16['cols']==4 and f16['w']>185 and not f16['out'], (f19,f16))
    theme(tr,'light')
    errs=[(s.name,x) for s in R.seats for x in s.errs]; ok('no page error on any machine', not errs, errs[:4])
    R.close()
print(f'\n{sum(OKS)} of {len(OKS)} passed'); sys.exit(0 if all(OKS) else 1)
