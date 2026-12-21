#!/usr/bin/env python3
"""v702 (Jacques, Sunday 6 Dec 2026, 19:14 to 19:27, before the lockdown of midnight: "whatever the result is, I can't post it anywhere" ·
   "I'd like to post the 50 result" · on the Threat Registry: "if I put the word encryption, I'd want to see all targets and threats that
   use that word, and then post that" · to the three things offered, 1 Expressions, 2 Threat Registry, 3 Graph: "A", that is 1 and 2 now,
   the Graph page after the course).
   usage: p702.py IN OUT      IN = the published v701 page (proj/v701.html), OUT = proj/v702.html

   WHY. "Post to Workbench" posts the one thing open in the main panel (a PAE, a target, a threat class, a cell ...). The result of a search
   is never that one thing, so it had no Post: the 50 PAEs that contain "encryption" could be read, one at a time, and not kept.

   1. EXPRESSIONS. When the left panel lists the result of a search or of a filter (the words of the search box; a statement, a framework,
      a value, a scope, a property picked in it), a line under the count carries "Post to Workbench". It posts ONE List block that holds
      exactly the PAEs of that list (narrowed by "Find, or ask in these results" when that box narrows it), titled with the words in
      quotes, or with the filter (and the security domain and the stage, when the filter is read inside an open one, as the list is).
      A security domain or a stage that is simply open (no search, no filter) has no such line: as before.
   2. THREAT REGISTRY, the map (no target and no threat class picked). When a refinement is on (words, source, property, framework,
      security domain, value, tactic: the line "Refined to N"):
        - the N threats are listed under the map, grouped by target, with the piece that already lists them on a target page or a
          threat class page (threat, protection, verification, value; a row opens its PAE; "Show all N" in a long group);
        - the line "Refined to N" carries "See the list" (goes down to it) and "Post to Workbench" (one List block with those N PAEs,
          titled with the refinements).
      With a target or a threat class picked the page is as before: its own Post is in the path line and posts that target or class.
      In the map view WITH a refinement, the arrows of a PAE opened from the registry (previous, next "in this view") follow the order
      of that list (by target); before they followed the values. Without a refinement they follow the values, as before.
   3. ONE CORRECTION that comes with the list: where the registry's list is grouped by target (the new list, and the list of a threat
      class page, which is the same piece), the name of each target is written in its USM colour, gold, or blue for a security element.
      On a threat class page these names were written in red.
   4. ONE PROTECTION that comes with the list (not asked for; needed): the notebooks of a seat in a team are saved together in one
      stored document of 256 KiB at most. A posted list costs about 14 bytes a PAE (50 PAEs 0.7 KB, 806 PAEs 11 KB), and it is the one
      post that could fill that document; the save of the team would then be refused. For a seat in a team, a list that would take
      its notebooks and plans past 200,000 bytes is not posted: the menu reads "This list does not fit in your notebooks" and says
      what to do. The trainer (in no team) has no such document and no limit. Every other post is as before.
   5. JAPANESE: four new texts. Nothing else in the dictionary changes.

   NOT IN v702: the Graph (a page of results there is a new page: after the course, his choice "A"); the Workbench's Ask line, which
   reads fewer fields than the search box (40 PAEs for "encryption", the search box 50): seen, not changed.
   A List block is read through the lens of the Workbench, like every List block: with an industry lens it shows the PAEs of the list
   that are in the lens. With the lens "every industry" it shows them all.
   No new stored value, no database call. One listener gets one more case (the registry's own click handler)."""
import sys, json, re
IN, OUT = sys.argv[1], sys.argv[2]
s = open(IN, encoding='utf8').read(); assert '<!-- build v701 -->' in s and 'postXList' not in s and 'id="plact"' not in s
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, f'{c} != {n} :: {a[:100]}'; s = s.replace(a, b)

# ---- styles -----------------------------------------------------------------------------------------------------------------------
rep(".vp-btn{display:inline-flex;align-items:center;gap:5px}",
    ".vp-btn{display:inline-flex;align-items:center;gap:5px}"
    " /* v702: the Post line of a result list (Expressions); in the registry's list the targets take their USM colour */"
    " .plact{display:flex;justify-content:flex-end;margin:6px 0 2px;font-size:12.5px} .plact[hidden]{display:none} #rg-h{scroll-margin-top:64px}")
rep(".rg-h h5{color:var(--red-t)} .rg-h .fam{color:var(--red-t)}",
    ".rg-h h5{color:var(--red-t)} .rg-h .fam{color:var(--red-t)}"
    " .rg-h h5.c-gold,.rg-h h5.c-gold~.fam{color:var(--gold-ink)} .rg-h h5.c-blue,.rg-h h5.c-blue~.fam{color:var(--blue-t)}")

# ---- 1. Expressions: the line under the count -------------------------------------------------------------------------------------
rep('<span id="pcount"></span></h2><div class="list" id="list"',
    '<span id="pcount"></span></h2><div class="plact" id="plact" hidden></div><div class="list" id="list"')
rep("  function renderList(){\n    const L = currentList();\n",
    "  function renderList(){\n    const L = currentList();\n"
    "    /* v702 (Jacques, 6 Dec 2026: \"I'd like to post the 50 result\"): the result of a search or of a filter can be posted as one list */\n"
    "    try { const pa = $('plact'); if (pa) { const on = !!(state.q || state.f) && L.length > 0; pa.hidden = !on; pa.innerHTML = on ? postBtn('xlist', 'lnk') : ''; } } catch(e) {}\n")

# ---- 2. Threat Registry: the list under the refined map, by target ----------------------------------------------------------------
rep("    else { key = p => p.gold.trim(); label = k => k; meta = () => ''; }",
    "    else if (!q.tgt && !q.thr && (q.src.length || q.prop.length || q.fw || (q.chain && chainBy[q.chain]) || q.gold || q.tac || q.w)) { key = p => p.tgt; label = k => TG[k].name; meta = k => TG[k].group; ord = TGORDER; } /* v702: the map view with a refinement (the line \"Refined to N\") lists its threats by target; without one nothing is listed and the order is as before */\n"
    "    else { key = p => p.gold.trim(); label = k => k; meta = () => ''; }")
rep("const head = q.tgt && !q.thr ? 'Threat Registry · grouped by threat class' : (q.thr && !q.tgt ? 'Threat Registry · grouped by target' : 'Threat Registry · grouped by Gold value');",
    "const byT = !q.tgt, head = q.tgt && !q.thr ? 'Threat Registry · grouped by threat class' : (byT ? 'Threat Registry · grouped by target' : 'Threat Registry · grouped by Gold value'); /* v702: by target also in the map view; a target's name takes its USM colour, gold, or blue for a security element */")
rep('<div class="rg"><div class="rg-h"><h5>${esc(g.label)}</h5>',
    '<div class="rg"><div class="rg-h"><h5${byT && TG[g.key] ? ` class="${SECGRP.has(TG[g.key].gcode) ? \'c-blue\' : \'c-gold\'}"` : \'\'}>${esc(g.label)}</h5>')
rep("  function selHtml(L){\n", "  function selHtml(L, map){\n")
rep('<button class="lnk" data-clear="1" type="button">Clear all</button></div>`;',
    '<button class="lnk" data-clear="1" type="button">Clear all</button>${map ? `<button class="lnk" type="button" data-tqlist>See the list ↓</button>${postBtn(\'tqset\', \'lnk\')}` : \'\'}</div>`; /* v702: in the map view the refined threats are listed under the map and can be posted */')
rep("    const L = tqSet();\n    const crumbs = q.tgt||q.thr ?", "    const L = tqSet(), sel = selHtml(L, !q.tgt && !q.thr && L.length > 0);\n    const crumbs = q.tgt||q.thr ?")
rep("${selHtml(L)}", "${sel}")
rep("mapHtml(L).replace('<!--TQBAR-->', '') : barsHtml(L)", "mapHtml(L).replace('<!--TQBAR-->', '') + (sel && L.length ? registerHtml(L) : '') : barsHtml(L)")
rep("const t = e.target.closest('[data-open],[data-cell],[data-pick-thr],[data-pick-tgt],[data-src],[data-prop],[data-more],[data-clear],[data-rm],[data-go],[data-cellgo],[data-cellclose]');",
    "const t = e.target.closest('[data-open],[data-cell],[data-pick-thr],[data-pick-tgt],[data-src],[data-prop],[data-more],[data-clear],[data-rm],[data-go],[data-cellgo],[data-cellclose],[data-tqlist]');")
rep("    if (d.more !== undefined) { q.more[d.more] = true; renderThreats(); return; }",
    "    if (d.tqlist !== undefined) { const go = () => { const h = $('rg-h'); if (h) h.scrollIntoView({ block:'start' }); }; go(); setTimeout(go, 90); return; } /* v702: twice, because the head of the page folds when the page scrolls and the list moves up with it */\n"
    "    if (d.more !== undefined) { q.more[d.more] = true; renderThreats(); return; }")

# ---- the two new things to post ---------------------------------------------------------------------------------------------------
rep("  function postSpec(spec){ if (!spec) return postWhat(); const [k, a, b2] = spec.split('|'), L = (q) => ({ k:'list', q, title: wbTitle(q) });\n",
    "  /* v702 (Jacques, 6 Dec 2026): the result of a search is a thing to post. One List block that holds exactly the PAEs on screen: the list a search or a filter leaves in the left panel of Expressions (xlist); the threats a refinement leaves on the map of the Threat Registry (tqset) */\n"
    "  /* v702, the one protection that comes with it: the notebooks of a seat in a team are saved together in ONE stored document, and the platform refuses a document over 256 KiB. A list of thousands of PAEs is the one post that could fill it, and the team's save would then be refused. So, for a seat in a team, a list that would take its notebooks and plans past 200,000 bytes is not posted and the menu says why. A seat in no team (the trainer) has no such document: no limit. */\n"
    "  function postFits(blocks){ try { if (!bTeam) return true; const n = (o) => new Blob([JSON.stringify(o)]).size; return n(tmStrip(WB.books)) + n(PG.list) + n(blocks) <= 200000; } catch(e) { return true; } }\n"
    "  function postIdsOf(L, title, name){ const ids = L.map(p => p.id); if (!ids.length) return null; const blocks = [{ k:'list', q:{ ids }, title }]; return postFits(blocks) ? { title: name || title, what: 'this list', blocks } : { full:true }; } /* title: of the block, the words in quotation marks; name: of a new notebook, without them */\n"
    "  function postXList(){ if (!state.q && !state.f) return null; const v = VQ.chains, w = v.ids && (v.q || '').trim() ? v.q.trim() : '', c = state.f && state.chain && chainBy[state.chain] ? ' · ' + chainBy[state.chain].name + (state.stage !== 'ALL' ? ' · ' + state.stage : '') : '', f = state.f ? state.f.kind + ': ' + state.f.label + c : '', q0 = state.f ? '' : (state.q || '').trim(); return postIdsOf(currentList(), (f || '“' + q0 + '”') + (w ? ' · “' + w + '”' : ''), (f || q0) + (w ? ' · ' + w : '')); } /* a filter is read inside the security domain and the stage that are open, as the list is: the title says so */\n"
    "  function postTqSet(){ const q = state.tq, x = []; if (q.tgt && TG[q.tgt]) x.push(TG[q.tgt].name); if (q.thr && TC[q.thr]) x.push(TC[q.thr].name); q.src.forEach(c => { const y = D.threatSources.find(z => z.code === c); x.push(y ? y.name : c); }); q.prop.forEach(p => x.push(p)); if (q.fw) x.push(shortFw(q.fw)); if (q.chain && chainBy[q.chain]) x.push(chainBy[q.chain].num + ' ' + chainBy[q.chain].name); if (q.gold) x.push(q.gold); if (q.tac) x.push(tacName(q.tac)); const w = (q.w || '').trim(), v = VQ.threats, w2 = v.ids && (v.q || '').trim() ? v.q.trim() : ''; return x.length || w ? postIdsOf(tqSet(), x.concat(w ? ['“' + w + '”'] : [], w2 ? ['“' + w2 + '”'] : []).join(' · '), x.concat(w ? [w] : [], w2 ? [w2] : []).join(' · ')) : null; } /* the box of the left panel narrows the set too: its words are in the title, as in Expressions */\n"
    "  function postSpec(spec){ if (!spec) return postWhat(); const [k, a, b2] = spec.split('|'), L = (q) => ({ k:'list', q, title: wbTitle(q) });\n"
    "    if (k === 'xlist') return postXList(); if (k === 'tqset') return postTqSet();\n")
rep("else { menu.innerHTML = `<p class=\"vp-h\">Post ${esc(P.what)} to the Workbench</p>",
    "else if (P.full) { menu.innerHTML = '<p class=\"vp-h\">This list does not fit in your notebooks</p><p class=\"vp-n\">The notebooks of a team are saved together, and yours are nearly full. In the Workbench, delete a list or a notebook you no longer need, or narrow this list. Then post again.</p>'; menu._p = null; } /* v702: see postFits */\n"
    "          else { menu.innerHTML = `<p class=\"vp-h\">Post ${esc(P.what)} to the Workbench</p>")

# ---- 4. Japanese ------------------------------------------------------------------------------------------------------------------
ls = s.split('\n'); j = [k for k, l in enumerate(ls) if l.startswith('  const J = {')]; assert len(j) == 1; j = j[0]
PT = '.map(([r, t]) => [new RegExp(r), t]);'; assert ls[j + 1].startswith('  const P = [') and ls[j + 1].endswith(PT)
J = json.loads(ls[j][len('  const J = '):-1]); P = json.loads(ls[j + 1][len('  const P = '):-len(PT)]); nJ, nP = len(J), len(P)
assert J['Post this PAE to the Workbench'] == 'このPAEをワークベンチに投稿' and J['List'] == 'リスト' and J['Find, or ask in this list…'].startswith('このリスト')
NEW = {
 'Post this list to the Workbench': 'このリストをワークベンチに投稿',
 'See the list ↓': 'リストを見る ↓',
 'This list does not fit in your notebooks': 'このリストはノートブックに入りきりません',
 'The notebooks of a team are saved together, and yours are nearly full. In the Workbench, delete a list or a notebook you no longer need, or narrow this list. Then post again.':
     'チームのノートブックはまとめて保存されます。あなたのノートブックはほぼいっぱいです。ワークベンチで不要になったリストまたはノートブックを削除するか、このリストを絞り込んでから、もう一度投稿してください。',
}
for k, v in NEW.items(): assert k not in J, k; J[k] = v
ls[j] = '  const J = ' + json.dumps(J, ensure_ascii=False) + ';'
s = '\n'.join(ls); print('J', nJ, '->', len(J), '(new', len(NEW), ') · P', nP, '->', len(P))

# ---- the number -------------------------------------------------------------------------------------------------------------------
rep('>v701</span>', '>v702</span>'); rep('<!-- build v701 -->', '<!-- build v702 -->')
open(OUT, 'w', encoding='utf8').write(s); print('written', OUT, len(s.encode('utf8')), 'bytes')
