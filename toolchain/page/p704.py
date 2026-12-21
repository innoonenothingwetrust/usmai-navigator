#!/usr/bin/env python3
"""v704 (Jacques, Sunday 6 Dec 2026). 19:14: "And graph, encryption, left panel, again forces me to select something. I'd like to see the
   result of all potential in that search term from which I can pick one, but I'd like to be able to save or post that result."
   19:24: "Then in grep [Graph], I put the word encryption. I want to see everything that has that word, target, thread [threat], anything,
   in fact, protection. No, is that not possible?" · 21:40, to "One optional word now: graph too": "yes".
   usage: p704.py IN OUT      IN = proj/v703.html, OUT = proj/v704.html      A separate build: to take or to leave.

   THE GRAPH GETS A RESULTS PAGE.
   Until now the search box, in the Graph, proposed nodes by their NAME and Enter opened the first one.
   Now: 1. the list under the search box starts with "Everything that contains: <the words>" and the number of PAEs whose text
           contains them (the same reading as the search box of Expressions: 50 for "encryption");
        2. Enter (or that line) opens a page "Everything with “<the words>”": the PAEs, each with its Value, its Threat and its
           Protection (the words marked), ten at a time; then what those PAEs touch, by kind: targets, values, threat classes, ATT&CK
           techniques, security domains, stages, frameworks, requirements, each with the number of PAEs of the result that touch it;
        3. a row opens its node; the back arrow of the Graph returns to the page (it is in the trail like every node);
        4. "Post to Workbench" on the page posts ONE List block with the PAEs of the result (the same block as from Expressions).
   Kept: a name or an identifier typed exactly (CK-0001, T1486 …) and Enter still opens that node; the nodes proposed by name are
   still listed under the new line and open as before; words that no PAE contains and that name one node open that node.
   The page is one more overview of the Graph (key V:find:<words>, made when asked for); it reads the registry and stores nothing.
   JAPANESE: 5 texts and 3 patterns."""
import sys, json, re
IN, OUT = sys.argv[1], sys.argv[2]
s = open(IN, encoding='utf8').read(); assert '<!-- build v703 -->' in s and 'renderFind' not in s and 'tmFromTeam' in s
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, f'{c} != {n} :: {a[:110]}'; s = s.replace(a, b)

# ---- styles -----------------------------------------------------------------------------------------------------------------------
rep(".plact[hidden]{display:none} #rg-h{scroll-margin-top:64px}",
    ".plact[hidden]{display:none} #rg-h{scroll-margin-top:64px}"
    " /* v704: the results page of the Graph: the PAEs of a result, one row each, Value, Threat and Protection in their USM colour */"
    " .gfp{margin:6px 0 16px} .gfh,.gfr{display:grid;grid-template-columns:minmax(0,1.6fr) minmax(0,1fr) minmax(0,1.15fr) minmax(0,1.15fr);gap:2px 16px;align-items:start}"
    " .gfh{font-size:10.5px;font-weight:600;letter-spacing:.07em;text-transform:uppercase;color:var(--muted);padding:6px;border-bottom:1px solid var(--line)}"
    " .gfr{width:100%;text-align:left;border:0;border-bottom:1px solid var(--line);background:transparent;padding:7px 6px;cursor:pointer;font-size:13px;line-height:1.35;color:var(--ink)} .gfr:hover{background:var(--hover)}"
    " .gfr .gf-t{font-weight:500} .gfr .gf-v,.gfh .gf-v{color:var(--gold-ink)} .gfr .gf-r,.gfh .gf-r{color:var(--red-t)} .gfr .gf-b,.gfh .gf-b{color:var(--blue-t)}"
    " .gfr .gf-via{grid-column:1/-1;color:var(--muted);font-size:12px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap} .gfr .gf-o{color:var(--orange-t)} .gfp .gmore{margin-top:8px} .gf-cap{color:var(--muted);font-size:12.5px;margin:0 0 8px}"
    " @container (max-width:780px){.gfh{display:none}.gfr{grid-template-columns:minmax(0,1fr)}}")

# ---- the page ---------------------------------------------------------------------------------------------------------------------
rep("  function renderOverview(k){ vizStop(); if (k === 'V:attack') renderAttack();",
    "  /* v704 (Jacques, 6 Dec 2026: 'I want to see everything that has that word, target, threat, anything, in fact, protection'): the results page of the Graph.\n"
    "     gFindNode makes the overview node of a search (key V:find:<words>) when it is asked for; gFindSet is its result, the PAEs whose text contains every word (the reading of the search box of Expressions);\n"
    "     renderFind draws it: the PAEs with their Value, Threat and Protection, then what they touch by kind, each row opening its node. Nothing is stored. */\n"
    "  function gFindNode(q){ const ws = words(q); if (!ws.length) return null; const k = gAdd('V', 'find:' + ws.join(' '), '', 'Search', ''), n = GN.get(k); if (!n.q) n.q = String(q).replace(/\\s+/g, ' ').trim(); n.label = 'Everything with “' + n.q + '”'; n._s = ' '; return k; }\n"
    "  function gFind(q){ buildGraph(); const k = gFindNode(q); if (k) gGo(k); }\n"
    "  function gFindSet(k){ const n = GN.get(k), ws = words((n && n.q) || ''); return ws.length ? wordMatch(ws).sort((a, b) => a.chain.localeCompare(b.chain) || sortP(a, b)) : []; }\n"
    "  function gEnter(q){ const gs = gSuggest(q), ql = q.trim().toLowerCase(), top = gs.length ? gs[0][1][0] : null, ws = words(q); return { top, exact: !!top && (top.id.toLowerCase() === ql || top.label.toLowerCase() === ql), any: ws.length > 0 && (wordMatch(ws).length > 0 || gs.reduce((a, x) => a + x[2], 0) > 1) }; }\n"
    "  function renderFind(k){ const n = GN.get(k), ws = words((n && n.q) || ''), R = gFindSet(k), PK = R.map(p => 'P:' + p.id).filter(x => GN.has(x)), more = state.g.more;\n"
    "    const KINDS = [['T', 'Targets', toT], ['G', 'Values', pk => gNb(pk, 'Protects').map(x => x.k)], ['TC', 'Threat classes', toTC], ['AT', 'ATT&CK techniques', toAT], ['C', 'Security Domains', toC], ['S', 'Stages', pk => gNb(pk, 'Stage').map(x => x.k)], ['F', 'Frameworks', gFws], ['R', 'Requirements', pk => gNb(pk, 'Traces to').map(x => x.k)]];\n"
    "    const groups = KINDS.map(([t, label, f]) => ({ t, label, items: gAgg(PK, f).filter(it => GN.has(it.k)) })).filter(gr => gr.items.length), cnt = (t) => { const gr = groups.find(x => x.t === t); return gr ? gr.items.length : 0; }, att = groups.some(gr => gr.t === 'F' && gr.items.some(it => it.k === 'F:MITRE ATT&CK'));\n"
    "    /* when none of the words is in what the row shows, one line under it says where the word is: the verification, the full requirement, a framework statement, a technique, the evidence (as the list of Expressions does with 'via') */\n"
    "    /* in Japanese a text stays whole, so that the dictionary can translate it (as usmColor does since v416): the words are then not marked in the title, the Value, the Threat, the Protection and the Verification */\n"
    "    const ja = window.USM_LANG === 'ja', H = (t) => ja ? esc(t) : hlw(t, ws);\n"
    "    const any = (t) => !!t && ws.some(w => String(t).toLowerCase().includes(w)), snip = (t) => { const l = String(t).toLowerCase(); let i = -1; ws.forEach(w => { const j = l.indexOf(w); if (j >= 0 && (i < 0 || j < i)) i = j; }); const a = Math.max(0, i - 60); return (a ? '…' : '') + String(t).slice(a, a + 220); };\n"
    "    const via = (p) => { if (any([p.id, p.title, p.gold, p.red, p.blue].join(' '))) return ''; if (any(p.orange)) return `<span class=\"gf-via\"><span class=\"gf-o\">Verification</span> ${ja ? esc(p.orange) : hlw(snip(p.orange), ws)}</span>`; if (any(p.req)) return `<span class=\"gf-via\">${hlw(snip(p.req), ws)}</span>`;"
    " const a = (p.alt || []).find(x => any(x[2])); if (a) return `<span class=\"gf-via\">via ${esc(a[0])}: ${hlw(snip(a[2]), ws)}</span>`; const t = (p.att || []).find(x => any(x + ' ' + (ATT[x] ? ATT[x][0] : ''))); if (t) return `<span class=\"gf-via\">ATT&amp;CK ${hlw(t + ' ' + (ATT[t] ? ATT[t][0] : ''), ws)}</span>`; return any(p.ev) ? `<span class=\"gf-via\">${hlw(snip(p.ev), ws)}</span>` : ''; };\n"
    "    const lim = more.p || 10, rows = R.slice(0, lim).map(p => `<button class=\"gfr\" type=\"button\" data-gk=\"P:${p.id}\"><span class=\"gf-t\">${pid4(p.id)} ${H(p.title)}</span><span class=\"gf-v\">${H(p.gold)}</span><span class=\"gf-r\">${H(p.red)}</span><span class=\"gf-b\">${H(p.blue)}</span>${via(p)}</button>`).join('');\n"
    "    $('detail').innerHTML = `<nav class=\"crumbs\" aria-label=\"Location\"><span>Graph</span><span>›</span><span>Search</span></nav>\n"
    "      <div class=\"gtype\"><i style=\"background:var(--muted)\"></i>Search</div>\n"
    "      <h3 class=\"req\">${esc(n.label)}</h3>\n"
    "      <p class=\"lede\">Every PAE whose text contains these words, and what those PAEs touch. A row opens its node; the back arrow of the Graph returns here.</p>\n"
    "      ${R.length ? `<p class=\"stats\"><span><b>${R.length.toLocaleString('en')}</b> <span>PAEs</span></span><span><b>${cnt('T')}</b> <span class=\"c-gold\">targets</span></span><span><b>${cnt('TC')}</b> <span class=\"c-red\">threat classes</span></span><span><b>${cnt('C')}</b> <span class=\"c-blue\">security domains</span></span><span><b>${cnt('F') - (att ? 1 : 0)}</b> frameworks${att ? ' + ATT&CK' : ''}</span></p>\n"
    "      <p class=\"gacts\">${postBtn('gfind', 'btn')}</p>\n"
    "      <section class=\"gfp\" id=\"gfp\"><div class=\"gfh\"><span>PAE</span><span class=\"gf-v\">Value</span><span class=\"gf-r\">Threat</span><span class=\"gf-b\">Protection</span></div>${rows}${R.length > lim ? `<button class=\"btn gmore\" data-gfmore=\"p\" type=\"button\">Show ${Math.min(R.length - lim, 40)} more of ${R.length}</button>` : ''}</section>\n"
    "      <p class=\"gf-cap\">The figure on a row counts the PAEs of this result that touch it.</p>\n"
    "      <div class=\"ggs\">${groups.map((gr, i) => { const l2 = more['k' + gr.t] || GSHOW, n0 = GN.get(gr.items[0].k), col = NC(n0); return `<section class=\"gg\" id=\"gg-${i}\"><h4 class=\"ggh\" style=\"color:${tcol(col)}\">${GLYN(n0)}${esc(gr.label)} <span class=\"cnt\">${gr.items.length}</span></h4><div class=\"glst\">${gr.items.slice(0, l2).map(gRow).join('')}</div>${gr.items.length > l2 ? `<button class=\"btn gmore\" data-gfmore=\"k${gr.t}\" type=\"button\">Show ${Math.min(gr.items.length - l2, 40)} more of ${gr.items.length}</button>` : ''}</section>`; }).join('')}</div>` : `<p class=\"empty\">Nothing in the registry contains all of: ${esc(ws.join(', '))}.</p>`}`; }\n"
    "  function renderOverview(k){ vizStop(); if (String(k).startsWith('V:find:')) renderFind(k); else if (k === 'V:attack') renderAttack();")

# ---- the search box, in the Graph ---------------------------------------------------------------------------------------------------
rep("    if (state.mode==='graph') { buildGraph(); return gSuggest(q).slice(0, 7).map(([h, items, tot]) =>",
    "    if (state.mode==='graph') { buildGraph(); const ws0 = words(q), n0 = ws0.length ? wordMatch(ws0).length : 0, e0 = gEnter(q); /* v704: first, everything that contains the words; then the nodes named with them, as before */\n"
    "      return (e0.any ? [['Words', [{act:'gfind', q, k:'', lb: ws0.length > 1 ? 'Everything with all words: ' + ws0.join(' + ') : 'Everything that contains: ' + ws0[0], ct:`${n0} PAE${n0===1?'':'s'}`}]]] : []).concat(gSuggest(q).slice(0, 7).map(([h, items, tot]) =>")
rep("ct:(GA.get(n.k) || []).length + ' links'}))]); }", "ct:(GA.get(n.k) || []).length + ' links'}))])); }")
rep("(state.mode==='graph' ? (groups.length ? '<div class=\"hint\">Enter opens the first match</div>' :",
    "(state.mode==='graph' ? (groups.length ? (sugItems[0] && sugItems[0].act === 'gfind' && !gEnter(q).exact ? `<div class=\"hint\">Enter shows everything that contains: ${esc(words(q).join(', '))}</div>` : '<div class=\"hint\">Enter opens the first match</div>') :")
rep("    if (it.act==='words' && state.mode==='graph') { const gs = gSuggest(it.q); $('q').value=''; state.q=''; if (gs.length) gGo(gs[0][1][0].k); return; }",
    "    if ((it.act==='words' || it.act==='gfind') && state.mode==='graph') { const e0 = gEnter(it.q); $('q').value=''; state.q=''; /* v704: Enter shows the results page; a name or an identifier typed exactly still opens its node, and so do words that no PAE contains and that name one node */\n"
    "      if (it.act==='gfind' || (e0.any && !e0.exact)) gFind(it.q); else if (e0.top) gGo(e0.top.k); return; }")
rep("const t = e.target.closest('[data-gk],[data-gmore],[data-gg],[data-groute],[data-gpae],[data-rtk],[data-vback],[data-rmk],.rm-lane'); if (!t) return; const d = t.dataset, g = state.g;",
    "const t = e.target.closest('[data-gk],[data-gmore],[data-gfmore],[data-gg],[data-groute],[data-gpae],[data-rtk],[data-vback],[data-rmk],.rm-lane'); if (!t) return; const d = t.dataset, g = state.g;\n"
    "    if (d.gfmore !== undefined) { g.more[d.gfmore] = (g.more[d.gfmore] || (d.gfmore === 'p' ? 10 : GSHOW)) + 40; const y = $('detail').scrollTop; renderGraph(); $('detail').scrollTop = y; return; } /* v704: more rows on the results page */")
rep("      g.trail = g.trail.filter(k => GN.has(k)); if (!g.key || !GN.has(g.key)) g.key =",
    "      [g.key].concat(g.trail).forEach(x => { if (typeof x === 'string' && x.startsWith('V:find:') && !GN.has(x)) gFindNode(x.slice(7)); }); /* v704: a results page left open comes back after a reload */\n"
    "      g.trail = g.trail.filter(k => GN.has(k)); if (!g.key || !GN.has(g.key)) g.key =")
rep("    if (k === 'xlist') return postXList(); if (k === 'tqset') return postTqSet();",
    "    if (k === 'xlist') return postXList(); if (k === 'tqset') return postTqSet();\n"
    "    if (k === 'gfind') { const fk = String(state.g.key || ''), fn = fk.startsWith('V:find:') ? GN.get(fk) : null; return fn ? postIdsOf(gFindSet(fk), '“' + fn.q + '”', fn.q) : null; } /* v704: the result shown by the Graph's results page */")

# ---- Japanese ----------------------------------------------------------------------------------------------------------------------
ls = s.split('\n'); j = [k for k, l in enumerate(ls) if l.startswith('  const J = {')]; assert len(j) == 1; j = j[0]
PT = '.map(([r, t]) => [new RegExp(r), t]);'; assert ls[j + 1].startswith('  const P = [') and ls[j + 1].endswith(PT)
J = json.loads(ls[j][len('  const J = '):-1]); P = json.loads(ls[j + 1][len('  const P = '):-len(PT)]); nJ, nP = len(J), len(P)
assert J['targets'] == '対象' and J['threat classes'] == '脅威クラス' and J['security domains'] == 'セキュリティドメイン' and J['frameworks'] == 'フレームワーク' and J['Graph'] == 'グラフ' and J['Find'] == '検索'
NEW = {
 'Search': '検索',
 'Everything that contains:': '次を含むすべて：',
 'Everything with all words:': '次のすべての語を含むすべて：',
 'Every PAE whose text contains these words, and what those PAEs touch. A row opens its node; the back arrow of the Graph returns here.':
     'これらの語をテキストに含むすべてのPAEと、それらのPAEが関わるもの。行をクリックするとそのノードが開き、グラフの戻る矢印でここに戻ります。',
 'The figure on a row counts the PAEs of this result that touch it.': '行の数字は、この結果のPAEのうち、それに関わるPAEの数です。',
}
for k, v in NEW.items(): assert k not in J, k; J[k] = v
NEWP = [
 ['^Everything with “(.+)”$', '「$1」を含むすべて'],
 ['^Enter shows everything that contains: (.+)$', 'Enterキーで「$1」を含むすべてを表示'],
 ['^Nothing in the registry contains all of: (.+)\\.$', '次のすべてを含むものはレジストリにありません：$1。'],
]
for r, t in NEWP: assert not any(x[0] == r for x in P); re.compile(r); P.append([r, t])
ls[j] = '  const J = ' + json.dumps(J, ensure_ascii=False) + ';'
ls[j + 1] = '  const P = ' + json.dumps(P, ensure_ascii=False) + PT
s = '\n'.join(ls); print('J', nJ, '->', len(J), '(new', len(NEW), ') · P', nP, '->', len(P))

# ---- the number -------------------------------------------------------------------------------------------------------------------
rep('>v703</span>', '>v704</span>'); rep('<!-- build v703 -->', '<!-- build v704 -->')
open(OUT, 'w', encoding='utf8').write(s); print('written', OUT, len(s.encode('utf8')), 'bytes')
