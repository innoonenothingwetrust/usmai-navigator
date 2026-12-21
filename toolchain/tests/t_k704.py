"""t_k704.py (v704, Jacques 6 Dec 2026 19:24 "I want to see everything that has that word, target, threat, anything, in fact, protection" ·
   21:40 "yes" to "graph too"): the results page of the Graph.
   1. the search box in the Graph: the line "Everything that contains: …" first, the nodes by name under it, the hint;
   2. Enter opens the page: its title, its counts (the same as the Threat Registry gives for the same word), the PAEs with Value,
      Threat and Protection in their colours, ten at a time; the eight groups of what the PAEs touch, with their counts;
   3. a row opens its node and the back arrow returns to the page; the page is in the trail; it comes back after a reload;
   4. "Post to Workbench" posts the same List block as Expressions does;
   5. two words; a name or identifier typed exactly still opens its node; no match;
   6. Japanese; 7. Expressions and the Threat Registry answer Enter as before.
   usage: [NAV_HTML=/path/page.html] python3 t_k704.py      (on v703 the checks marked NEW fail)"""
import sys, json, re, os; sys.path.insert(0, '/home/claude/tests')
from seats import *
W = 'encryption'; res = []
def ok(name, cond, info=''):
    res.append((name, bool(cond))); print(('PASS  ' if cond else 'FAIL  ') + name + ('' if cond else '   <<< ' + str(info)[:700]), flush=True)
TX = "(s)=>{const e=document.querySelector(s); return e?e.innerText.replace(/\\s+/g,' ').trim():null}"
with sync_playwright() as p:
    R = Room(p); pg = R.seat('trainer', owner=True, uid='u_owner', w=1440, h=900)
    T = lambda sel: pg.evaluate(TX, sel)
    mode = lambda m: (pg.evaluate("(b)=>document.getElementById(b).click()", {'x': 'm-chains', 't': 'm-threats', 'g': 'm-graph', 'w': 'm-work'}[m]), pg.wait_for_timeout(900))
    def typeq(word): pg.click('#q'); pg.fill('#q', ''); pg.keyboard.type(word, delay=12); pg.wait_for_timeout(550)
    sug = lambda: pg.evaluate("[...document.getElementById('sug').children].map(e=>[e.tagName, e.className, e.innerText.replace(/\\s+/g,' ').trim()])")
    page = lambda: pg.evaluate("""(()=>{const d=document.getElementById('detail'), c=(e)=>e?getComputedStyle(e).color:null, q=(s)=>d.querySelector(s);
      return {h3:(q('h3.req')||{innerText:''}).innerText.trim(), crumbs:(q('.crumbs')||{innerText:''}).innerText.replace(/\\s+/g,' ').trim(), kind:(q('.gtype')||{innerText:''}).innerText.trim(), lede:(q('.lede')||{innerText:''}).innerText.trim(),
        stats:(q('.stats')||{innerText:''}).innerText.replace(/\\s+/g,' ').trim(), head:[...d.querySelectorAll('.gfh span')].map(e=>e.innerText.trim()), rows:[...d.querySelectorAll('.gfr')].map(r=>r.dataset.gk),
        cells:[...d.querySelectorAll('.gfr')].map(r=>[...r.children].map(x=>x.innerText.trim().length>0)), marks:[...d.querySelectorAll('.gfr')].filter(r=>r.querySelector('mark')).length,
        more:(q('#gfp .gmore')||{innerText:''}).innerText.trim(), cap:(q('.gf-cap')||{innerText:''}).innerText.trim(), post:[...d.querySelectorAll('[data-vpost]')].map(b=>b.dataset.vpost),
        col:{v:c(q('.gfr .gf-v')), r:c(q('.gfr .gf-r')), b:c(q('.gfr .gf-b')), hv:c(q('.gfh .gf-v')), hr:c(q('.gfh .gf-r')), hb:c(q('.gfh .gf-b'))},
        groups:[...d.querySelectorAll('.ggs .gg')].map(g=>({label:g.querySelector('.ggh').childNodes.length?[...g.querySelector('.ggh').childNodes].filter(n=>n.nodeType===3).map(n=>n.nodeValue.trim()).join(''):'' , n:+g.querySelector('.ggh .cnt').innerText, rows:g.querySelectorAll('.gi').length, sum:[...g.querySelectorAll('.gi .gn')].reduce((a,e)=>a+(+e.innerText||0),0), more:(g.querySelector('.gmore')||{innerText:''}).innerText.trim(), key:(g.querySelector('.gmore')||{dataset:{}}).dataset.gfmore||''})),
        empty:(q('.empty')||{innerText:''}).innerText.trim()}})()""")
    col = lambda cls: pg.evaluate("(c)=>{const e=document.createElement('span'); e.className=c; document.body.appendChild(e); const v=getComputedStyle(e).color; e.remove(); return v}", cls)
    trail = lambda: pg.evaluate("[...document.querySelectorAll('#gtrail .gtr')].map(b=>b.innerText.replace(/\\s+/g,' ').trim())")
    build = pg.evaluate("(document.documentElement.innerHTML.match(/build (v\\d+)/)||[])[1]"); print('build', build, flush=True)

    # what Expressions and the Threat Registry give for the same word
    mode('x'); typeq(W); pg.keyboard.press('Enter'); pg.wait_for_timeout(900); LX = pg.evaluate("[...document.querySelectorAll('#list .row[data-p]')].map(r=>r.dataset.p)")
    ok('Expressions: Enter on "%s" still lists the PAEs that contain it (50)' % W, len(LX) == 50 and (T('#pcount') or '').lower().startswith('50 matches'), (len(LX), T('#pcount')))
    mode('t'); typeq(W); pg.keyboard.press('Enter'); pg.wait_for_timeout(1000); reg = T('#detail .stats') or ''
    ok('Threat Registry: Enter on "%s" still refines the map ("Refined to 50")' % W, (T('#detail .tqsel') or '').lower().startswith('refined to 50'), T('#detail .tqsel'))
    m = re.search(r'(\d+) threats (\d+) threat classes (\d+) targets protected in (\d+) security domains cited by (\d+) frameworks( \+ ATT&CK)?', reg); RG = m.groups() if m else None
    pg.evaluate("document.querySelector('#detail .tqsel [data-clear]').click()"); pg.wait_for_timeout(600)

    # ================= 1. the search box in the Graph =================
    mode('g'); pg.wait_for_timeout(900); typeq(W); S = sug()
    ok('NEW · Graph: the list under the search box starts with "Words" and the line "Everything that contains: %s · 50 PAEs"' % W, len(S) > 2 and S[0][2].lower() == 'words' and S[1][2] == 'Everything that contains: %s 50 PAEs' % W, S[:3])
    ok('… the nodes named with the word are still proposed under it (ATT&CK techniques, PAEs …)', any(x[0] == 'H5' and 'technique' in x[2].lower() for x in S[2:]) and any(x[0] == 'BUTTON' and x[2].startswith('T1600 ') for x in S), [x[2] for x in S[2:6]])
    ok('NEW · the hint reads "Enter shows everything that contains: %s"' % W, S[-1][2] == 'Enter shows everything that contains: %s' % W, S[-1])
    # ================= 2. the page =================
    pg.keyboard.press('Enter'); pg.wait_for_timeout(1300); P = page()
    cells4 = lambda: pg.evaluate("""[...document.querySelectorAll('#detail .gfr')].map(r=>['.gf-t','.gf-v','.gf-r','.gf-b'].map(q=>{const e=r.querySelector(q), c=e.cloneNode(true), f=c.querySelector('.pid4'); if(f) f.remove(); return [c.textContent.replace(/\\s+/g,' ').trim(), !!e.querySelector('mark')]}))""")
    EN10 = cells4()
    ok('NEW · Enter opens the page "Everything with “%s”" (Graph › Search)' % W, P['h3'] == 'Everything with “%s”' % W and P['crumbs'] == 'Graph › Search' and P['kind'].lower() == 'search' and pg.evaluate("document.getElementById('q').value") == '', (P['h3'], P['crumbs'], P['kind']))
    ok('NEW · its counts: "%s"; the Threat Registry gives the same for this word (%s)' % (P['stats'], RG), RG and P['stats'] == '50 PAEs %s targets %s threat classes %s security domains %s frameworks%s' % (RG[2], RG[1], RG[3], RG[4], RG[5] or ''), (P['stats'], reg))
    ok('NEW · the PAEs: a head "PAE · Value · Threat · Protection" and the first 10 of the 50, in the order of the list of Expressions; every cell is filled', [h.lower() for h in P['head']] == ['pae', 'value', 'threat', 'protection'] and P['rows'] == ['P:' + x for x in LX[:10]] and all(all(c[:4]) and len(c) in (4, 5) for c in P['cells']), (P['head'], P['rows'][:3], LX[:3]))
    ok('NEW · Value, Threat and Protection are written in the colour of their notion (gold, red, blue as the page writes them in this theme), head and rows', P['col']['v'] == P['col']['hv'] == col('c-gold') and P['col']['r'] == P['col']['hr'] == col('c-red') and P['col']['b'] == P['col']['hb'] == col('c-blue'), (P['col'], col('c-gold'), col('c-red'), col('c-blue')))
    ok('NEW · one "Post to Workbench" on the page, and the line under the list: "Show 40 more of 50"', P['post'] == ['gfind'] and P['more'] == 'Show 40 more of 50', (P['post'], P['more']))
    pg.evaluate("document.querySelector('#gfp [data-gfmore]').click()"); pg.wait_for_timeout(700); P2 = page()
    nvia = pg.evaluate("document.querySelectorAll('#detail .gfr .gf-via').length"); cellsok = all(c[:4] == [True] * 4 for c in P2['cells'])
    ok('NEW · "Show 40 more of 50": the 50 PAEs, the same as Expressions lists; the word is marked in every row: in a cell, or (%d rows) in one line under the row that says where it is' % nvia, P2['rows'] == ['P:' + x for x in LX] and P2['more'] == '' and P2['marks'] == 50 and 0 < nvia < 50 and cellsok, (len(P2['rows']), P2['more'], P2['marks'], nvia))
    G = {g['label']: g for g in P2['groups']}
    ok('NEW · under them, what these PAEs touch, in eight groups: %s' % ', '.join('%s %d' % (g['label'], g['n']) for g in P2['groups']), [g['label'].lower() for g in P2['groups']] == ['targets', 'values', 'threat classes', 'att&ck techniques', 'security domains', 'stages', 'frameworks', 'requirements'] and P2['cap'] == 'The figure on a row counts the PAEs of this result that touch it.', ([g['label'] for g in P2['groups']], P2['cap']))
    ok('NEW · a group shows its first 8 rows and "Show N more of M"', all((g['rows'] == 8 and g['more'] == 'Show %d more of %d' % (min(g['n'] - 8, 40), g['n'])) if g['n'] > 8 else (g['rows'] == g['n'] and not g['more']) for g in P2['groups']), [(g['label'], g['n'], g['rows'], g['more']) for g in P2['groups']])
    for key in [g['key'] for g in P2['groups'] if g['label'].lower() in ('targets', 'threat classes', 'security domains')]:
        pg.evaluate("(k)=>document.querySelector('#detail [data-gfmore=\"'+k+'\"]').click()", key); pg.wait_for_timeout(500)
    P3 = page(); G = {g['label'].lower(): g for g in P3['groups']}
    ok('NEW · every PAE has one target, one threat class and one security domain: the figures of the 17 targets add up to 50, of the 13 threat classes to 50, of the 10 security domains to 50', G['targets']['rows'] == G['targets']['n'] and G['targets']['sum'] == 50 and G['threat classes']['sum'] == 50 and G['security domains']['sum'] == 50 and len(P3['rows']) == 50, [(k, G[k]['n'], G[k]['rows'], G[k]['sum']) for k in ('targets', 'threat classes', 'security domains')])
    # ================= 3. a row opens its node; back =================
    tr0 = trail(); pg.evaluate("document.querySelector('#detail .gfr').click()"); pg.wait_for_timeout(1000)
    nd = pg.evaluate("(()=>{const d=document.getElementById('detail'); return {h3:(d.querySelector('h3.req')||{innerText:''}).innerText.trim(), crumb:(d.querySelector('.crumbs')||{innerText:''}).innerText.trim(), gfr:d.querySelectorAll('.gfr').length}})()")
    ok('NEW · a row of the PAEs opens the node of that PAE (%s)' % LX[0], nd['crumb'].lower().startswith('canonical pae') and nd['gfr'] == 0 and len(nd['h3']) > 10, nd)
    ok('NEW · the trail holds the page, then the PAE', len(trail()) == len(tr0) + 1 and trail()[-2] == 'Everything with “%s”' % W, trail()[-3:])
    pg.evaluate("document.getElementById('gback').click()"); pg.wait_for_timeout(900); P4 = page()
    ok('NEW · the back arrow of the Graph returns to the page', P4['h3'] == 'Everything with “%s”' % W and len(P4['rows']) == 10, (P4['h3'], len(P4['rows'])))
    tname = pg.evaluate("(()=>{const r=document.querySelector('#detail .ggs .gg .gi'); const t=r.querySelector('.gl').innerText.trim(); r.click(); return t})()"); pg.wait_for_timeout(1000)
    nd2 = pg.evaluate("(()=>{const d=document.getElementById('detail'); return {h3:(d.querySelector('h3.req')||{innerText:''}).innerText.trim(), crumb:(d.querySelector('.crumbs')||{innerText:''}).innerText.trim()}})()")
    ok('NEW · a row of "Targets" opens the node of that target (%s), and the back arrow returns' % tname, nd2['h3'] == tname and nd2['crumb'].lower().startswith('target'), nd2)
    pg.evaluate("document.getElementById('gback').click()"); pg.wait_for_timeout(900)
    R.reload(pg); pg.wait_for_timeout(1500); P5 = page()
    ok('NEW · the page is reloaded: the Graph comes back on "Everything with “%s”"' % W, P5['h3'] == 'Everything with “%s”' % W and len(P5['rows']) == 10 and P5['stats'].startswith('50 PAEs'), (P5['h3'], P5['stats']))
    # ================= 4. Post =================
    pg.evaluate("document.querySelector('#detail [data-vpost=\"gfind\"]').click()"); pg.wait_for_timeout(400); head = T('#vpmenu .vp-h'); nn = T('#vpmenu [data-vp=\"new\"]')
    pg.evaluate("document.querySelector('#vpmenu [data-vp=\"new\"]').click()"); pg.wait_for_timeout(600); toast = T('.vp-toast')
    B = pg.evaluate("JSON.parse(localStorage.getItem('usm-wb')||'{}').books||[]"); blk = B[0]['blocks'][0] if B else {}
    ok('NEW · "Post to Workbench": the menu reads "Post this list to the Workbench", a new notebook "%s"' % W, head == 'Post this list to the Workbench' and (nn or '').endswith(W), (head, nn))
    ok('NEW · it posts ONE List block titled “%s” with the 50 PAEs, the same block as from Expressions' % W, blk.get('k') == 'list' and blk.get('title') == '“%s”' % W and sorted(blk['q']['ids']) == sorted(LX) and B[0]['title'] == W and (toast or '').startswith('Posted to “%s”' % W), (json.dumps(blk)[:160], toast))
    pg.evaluate("document.querySelectorAll('.vp-toast').forEach(e=>e.remove())")
    # ================= 5. two words; exact; no match =================
    mode('x'); typeq(W + ' key'); pg.keyboard.press('Enter'); pg.wait_for_timeout(900); L2 = pg.evaluate("[...document.querySelectorAll('#list .row[data-p]')].map(r=>r.dataset.p)")
    mode('g'); typeq(W + ' key'); S2 = sug(); pg.keyboard.press('Enter'); pg.wait_for_timeout(1200); P6 = page()
    ok('NEW · two words: the line reads "Everything with all words: %s + key · %d PAEs", the page "Everything with “%s key”" with the same %d PAEs as Expressions' % (W, len(L2), W, len(L2)), len(L2) > 0 and S2[1][2] == 'Everything with all words: %s + key %d PAEs' % (W, len(L2)) and P6['h3'] == 'Everything with “%s key”' % W and P6['stats'].startswith('%d PAEs' % len(L2)) and P6['rows'] == ['P:' + x for x in L2[:10]], (S2[1], P6['h3'], P6['stats']))
    typeq('CK-0001'); S3 = sug(); pg.keyboard.press('Enter'); pg.wait_for_timeout(1100)
    nd3 = pg.evaluate("(()=>{const d=document.getElementById('detail'); return {crumb:(d.querySelector('.crumbs')||{innerText:''}).innerText.trim(), gfr:d.querySelectorAll('.gfr').length, pid:(d.querySelector('.ghead .pid4, h3.req .pid4, .pid4')||{innerText:''}).innerText.replace(/\\s+/g,'')}})()")
    ok('an identifier typed exactly (CK-0001): the hint stays "Enter opens the first match" and Enter opens the node of that PAE, as before', S3[-1][2] == 'Enter opens the first match' and nd3['crumb'].lower().startswith('canonical pae') and nd3['gfr'] == 0 and 'CK-0001' in nd3['pid'], (S3[-1], nd3))
    typeq('T1600'); S4 = sug(); pg.keyboard.press('Enter'); pg.wait_for_timeout(1100); nd4 = pg.evaluate("(document.querySelector('#detail .crumbs')||{innerText:''}).innerText.trim() + ' | ' + (document.querySelector('#detail h3.req')||{innerText:''}).innerText.trim()")
    ok('the identifier of a technique (T1600): Enter opens its node, as before', nd4.lower().startswith('att&ck technique') and 'T1600' in nd4, (S4[-1], nd4))
    typeq('zzqqxx'); S5 = sug(); h_before = T('#detail h3.req'); pg.keyboard.press('Enter'); pg.wait_for_timeout(700)
    ok('a word that nothing contains: "No node matches all of: zzqqxx." and Enter changes nothing, as before', S5[-1][2] == 'No node matches all of: zzqqxx.' and T('#detail h3.req') == h_before, (S5, T('#detail h3.req')))
    typeq(W); pg.evaluate("(()=>{const b=[...document.querySelectorAll('#sug .opt')].find(x=>x.innerText.trim().startsWith('T1600 ')); b.dispatchEvent(new MouseEvent('mousedown',{bubbles:true,cancelable:true}))})()"); pg.wait_for_timeout(1000)
    nd5 = pg.evaluate("(document.querySelector('#detail .crumbs')||{innerText:''}).innerText.trim() + ' | ' + (document.querySelector('#detail h3.req')||{innerText:''}).innerText.trim()")
    ok('a node picked in the list under the new line (T1600 Weaken Encryption) opens that node, as before', nd5.lower().startswith('att&ck technique') and 'Weaken Encryption' in nd5, nd5)
    typeq(W); pg.evaluate("document.querySelector('#sug .opt').dispatchEvent(new MouseEvent('mousedown',{bubbles:true,cancelable:true}))"); pg.wait_for_timeout(1100)
    ok('NEW · the line "Everything that contains: …" picked with the mouse opens the page too', page()['h3'] == 'Everything with “%s”' % W, page()['h3'])
    ok('no page error in the English run', not pg.errs, pg.errs[:3])
    # black theme: the colours follow the page's own
    pg.evaluate("document.getElementById('themebtn').click()"); pg.wait_for_timeout(500); P7 = page()
    ok('NEW · black theme: Value, Threat and Protection take the colours the page gives these notions on black', P7['col']['v'] == col('c-gold') and P7['col']['r'] == col('c-red') and P7['col']['b'] == col('c-blue'), (P7['col'], col('c-gold'), col('c-red'), col('c-blue')))
    pg.evaluate("document.getElementById('themebtn').click()"); pg.wait_for_timeout(400)
    # ================= 6. Japanese =================
    pg.evaluate("document.getElementById('langbtn').click()"); pg.wait_for_timeout(2300); mode('g'); typeq(W); S6 = sug()
    ok('NEW · Japanese · the line reads 次を含むすべて： %s, the hint Enterキーで「%s」を含むすべてを表示' % (W, W), S6[1][2].startswith('次を含むすべて：') and W in S6[1][2] and S6[-1][2] == 'Enterキーで「%s」を含むすべてを表示' % W, (S6[1], S6[-1]))
    pg.keyboard.press('Enter'); pg.wait_for_timeout(1500); P8 = page()
    ok('NEW · Japanese · the page: 「%s」を含むすべて, グラフ › 検索, the head PAE · 価値 · 脅威 · 保護' % W, P8['h3'] == '「%s」を含むすべて' % W and P8['crumbs'] == 'グラフ › 検索' and P8['head'] == ['PAE', '価値', '脅威', '保護'], (P8['h3'], P8['crumbs'], P8['head']))
    JA10 = cells4(); DJ = pg.evaluate("(L)=>L.map(r=>r.map(c=>(window.USM_J||{})[c[0]]||null))", EN10)
    ok('NEW · Japanese · every row is whole in Japanese: the title, the Value, the Threat and the Protection of the first 10 rows are the Japanese texts of the dictionary (40 of 40), and no word is marked inside them (in English the words are marked)', len(JA10) == 10 and len(EN10) == 10 and all(DJ[i][k] and JA10[i][k][0] == DJ[i][k] and not JA10[i][k][1] for i in range(10) for k in range(4)) and any(c[1] for r in EN10 for c in r), [(JA10[i][k][0], DJ[i][k]) for i in range(len(JA10)) for k in range(4) if not (DJ[i][k] and JA10[i][k][0] == DJ[i][k])][:3])
    ok('NEW · Japanese · no English left in its fixed texts (the sentence under the title, the counts, the line under the list, the names of the groups)', not re.search(r'[A-Za-z]{4,}', P8['lede']) and not re.search(r'[A-Za-z]{4,}', P8['stats'].replace('ATT&CK', '')) and not re.search(r'[A-Za-z]{4,}', P8['cap']) and all(not re.search(r'[A-Za-z]{4,}', g['label'].replace('ATT&CK', '')) for g in P8['groups']), (P8['lede'], P8['stats'], P8['cap'], [g['label'] for g in P8['groups']]))
    ok('NEW · Japanese · the trail names the page 「%s」を含むすべて' % W, trail() and trail()[-1] == '「%s」を含むすべて' % W, trail()[-2:])
    ok('no page error in the Japanese run', not pg.errs, pg.errs[:3])
    R.close()
bad = [n for n, c in res if not c]
print('%d of %d passed' % (len(res) - len(bad), len(res)) + (' · FAILED: ' + ' | '.join(x[:90] for x in bad) if bad else ''))
sys.exit(1 if bad else 0)
