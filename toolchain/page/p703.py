#!/usr/bin/env python3
"""v703 (Jacques, Sunday 6 Dec 2026, 21:32 to 21:40; the lockdown moved to Monday 07:00: "it could be up to 7am tomorrow").
   usage: p703.py IN OUT      IN = proj/v702.html (tested 6 Dec, never published by itself), OUT = proj/v703.html

   A. THE MEMBER FIX (a bug, in every version since the roles exist; found while testing v702; "do it").
      The Manual's rule (Roles, 9 Nov 2026): a member writes "its own sandbox, backed up for the team, never over the team's".
      The page's own comment in tmSub: "a member's Workbench is a sandbox: the team's notebooks do not overwrite it".
      What happened: when a page starts (a team is joined, or the page is reloaded) it does not know yet whether it is the lead or a
      member; it asked for the team's notebooks at once, and when they arrived before the page knew its role they REPLACED what the
      Workbench held. On the course copy, read on 6 Dec through the owner's account: in every team that has notebooks (T2, T3, T6, T7)
      the member machines hold the team's notebooks, 12 member documents of 21. So a notebook made by a member was gone from its
      Workbench at that member's next reload (it stayed in the member's stored document until that member's next change).
      Now (his "ok" asked on rule 1 to 4, 21:50):
        1. a member keeps everything in its own Workbench: nothing of its own is replaced or removed by the team's notebooks;
        2. at each start it still receives the team's notebooks and protection plans that it does not have yet (by their id), and the
           team's industry, as on real machines today;
        3. a notebook it already holds stays as the member has it;
        4. the lead's machine is unchanged: it loads the team's notebooks as before, once the page knows it is the lead.
      A machine of a team with no lead ("no lead ⚠") is treated as a member for this.
      How: (a) the listener on the team's notebooks does nothing while the role is not known, or is member or no-lead (when the role
      becomes known the existing code subscribes again for a lead, as before); (b) when the role becomes member or no-lead, ONE read
      of the team's document (tmFromTeam), merged by tmApply(d, true): the notebooks and plans whose id the seat does not hold are
      added, nothing is removed; nothing is written to the database by this step.
   B. "POST TO WORKBENCH" FOR THE BOX OF THE LEFT PANEL TOO (the gap listed under "Not in v702"; told to him 21:45).
      Expressions: a list narrowed only with the box "Find, or ask in this list…" (a security domain open, nothing in the search box)
      gets the Post line; the list is titled with the security domain (and the stage) and the words of the box.
      Threat Registry: what the box of the left panel narrows is now named on the line "Refined to N" as one more refinement
      ("Find · the words ×"; × empties the box; "Clear all" empties it too). So that line, the list under the map, "See the list"
      and "Post to Workbench" come also when only that box narrows the map.
   C. JAPANESE: one new text ("Find"). The version."""
import sys, json, re
IN, OUT = sys.argv[1], sys.argv[2]
s = open(IN, encoding='utf8').read(); assert '<!-- build v702 -->' in s and 'tmFromTeam' not in s and 'postFits' in s
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, f'{c} != {n} :: {a[:110]}'; s = s.replace(a, b)

# ---- A. the member fix ------------------------------------------------------------------------------------------------------------
rep("  function tmApply(d){ const u = undoNote.s; if (u) u.busy = true;", "  function tmApply(d, keep){ const u = undoNote.s; if (u) u.busy = true;")
rep("WB.books.splice(0, WB.books.length, ...((d && d.books) || [])); PG.list.splice(0, PG.list.length, ...((d && d.pl) || [])); if (!WB.books.some(b => b.id === WB.cur))",
    "if (keep) { /* v703: a member (or a machine of a team with no lead) keeps what it has; only the team's notebooks and plans it does not hold yet are added */ ((d && d.books) || []).forEach(b => { if (b && b.id && !WB.books.some(x => x.id === b.id)) WB.books.push(JSON.parse(JSON.stringify(b))); }); ((d && d.pl) || []).forEach(p => { if (p && p.id && !pgById(p.id)) PG.list.push(JSON.parse(JSON.stringify(p))); }); } else { WB.books.splice(0, WB.books.length, ...((d && d.books) || [])); PG.list.splice(0, PG.list.length, ...((d && d.pl) || [])); } if (!WB.books.some(b => b.id === WB.cur))")
rep("      if (!d) { if (WB.books.length || PG.list.length) tmPush(); return; }\n      if (d.updated === TM.last || (TM.seen && d.updated <= TM.seen)) return; TM.seen = d.updated; tmApply(d);",
    "      if (!d) { if (WB.books.length || PG.list.length) tmPush(); return; }\n"
    "      { const r0 = tmRole(); if (r0 === 'pending' || r0 === 'member' || r0 === 'open') return; } /* v703 (the member fix, 6 Dec 2026): the team's notebooks replace a Workbench only on the lead's machine. While the role is not known yet, nothing is loaded: when it becomes known, the lead subscribes again (the lead handler calls tmSub) and a member or a no-lead machine takes what it lacks with tmFromTeam. Before, a page that received the team's notebooks before it knew it was a member lost its own. */\n"
    "      if (d.updated === TM.last || (TM.seen && d.updated <= TM.seen)) return; TM.seen = d.updated; tmApply(d);")
rep("  function tmLensFromTeam(){",
    "  /* v703: a member (or a machine of a team with no lead) takes from the team's document, ONCE each time its role becomes known, what it does not hold yet: the team's notebooks and protection plans it lacks (by id) and the team's industry. Nothing of its own is replaced or removed; nothing is written to the database. */\n"
    "  function tmFromTeam(){ if (!BDB || !bTeam) return; const t = bTeam; BDB.doc('wb/' + t).get().then(snap => { const d = snap && typeof snap.data === 'function' ? (snap.exists === false ? null : snap.data()) : snap, r = tmRole(); if (!d || bTeam !== t || TM.view || TM.actas || (r !== 'member' && r !== 'open')) return;"
    " const nb = (d.books || []).some(b => b && b.id && !WB.books.some(x => x.id === b.id)), np = (d.pl || []).some(p => p && p.id && !pgById(p.id)), nc = typeof d.ctx === 'string' && d.ctx !== (WB.lens.ctx || ''), take = nb || np || nc;"
    " let kept = WB.lens.ctx || ''; try { kept = ((JSON.parse(localStorage.getItem('usm-wb') || '{}').lens) || {}).ctx || ''; } catch(e) {} if (!take && kept === (WB.lens.ctx || '')) return; /* the industry the page shows (tmLensFromTeam may have set it a moment ago) is also the one this browser keeps */"
    " if (take) tmApply(d, true); try { localStorage.setItem('usm-wb', JSON.stringify({ lens:WB.lens, cur:WB.cur, books:WB.books, src:WB.src, x:WB.x || {} })); localStorage.setItem('usm-prog2', JSON.stringify(PG)); } catch(e) {}"
    " if (take) { if (state.mode === 'work') wbRender(); else if (state.mode === 'chains') renderDetail(); } }).catch(() => {}); }\n"
    "  function tmLensFromTeam(){")
rep("if (now === 'member') { tmLensFromTeam(); try { bBoardSub(); } catch(e) {} } bStatus(); tmHud();",
    "if (now === 'member') { tmLensFromTeam(); try { bBoardSub(); } catch(e) {} } if (now === 'member' || now === 'open') tmFromTeam(); /* v703 */ bStatus(); tmHud();")

# ---- B. Post to Workbench for the box of the left panel ---------------------------------------------------------------------------
# Expressions
rep("const on = !!(state.q || state.f) && L.length > 0; pa.hidden = !on;",
    "const on = !!(state.q || state.f || (VQ.chains.ids && (VQ.chains.q || '').trim())) && L.length > 0; /* v703: also a list narrowed only with the box of the left panel */ pa.hidden = !on;")
a = s.index("  function postXList(){"); b = s.index("\n", a)
assert s[a:b].startswith("  function postXList(){ if (!state.q && !state.f) return null; const v = VQ.chains, w = v.ids && (v.q || '').trim() ? v.q.trim() : '', c = state.f && state.chain")
s = s[:a] + ("  function postXList(){ const v = VQ.chains, w = v.ids && (v.q || '').trim() ? v.q.trim() : ''; if (!state.q && !state.f && !w) return null;"
             " const dom = state.chain && chainBy[state.chain] ? chainBy[state.chain].name + (state.stage !== 'ALL' ? ' · ' + state.stage : '') : '',"
             " f = state.f ? state.f.kind + ': ' + state.f.label + (dom ? ' · ' + dom : '') : '', q0 = state.f ? '' : (state.q || '').trim(),"
             " head = f || (q0 ? '“' + q0 + '”' : dom), name = f || q0 || dom;"
             " return postIdsOf(currentList(), head + (w ? (head ? ' · ' : '') + '“' + w + '”' : ''), name + (w ? (name ? ' · ' : '') + w : '')); }"
             " /* the words of the search box, or the filter; a filter, and (v703) a list narrowed only with the box of the left panel, are read inside the security domain and the stage that are open: the title says so; then the words of that box */") + s[b:]
# Threat Registry
rep("    if (q.w) ch.push(chip('Words', q.w, 'data-rm=\"w\"'));",
    "    if (q.w) ch.push(chip('Words', q.w, 'data-rm=\"w\"'));\n"
    "    { const v = VQ.threats; if (v.ids && (v.q || '').trim()) ch.push(chip('Find', v.q.trim(), 'data-rm=\"vq\"')); } /* v703: what the box of the left panel narrows is a refinement too: it is named on the line, and × empties the box */")
rep("|| q.gold || q.tac || q.w)) { key = p => p.tgt;", "|| q.gold || q.tac || q.w || (VQ.threats.ids && (VQ.threats.q || '').trim()))) { key = p => p.tgt;")
rep("    if (d.clear) { Object.assign(q, {src:[], prop:[], fw:'', gold:'', chain:'', tac:'', w:''}); refreshTQ(); return; }",
    "    if (d.clear) { Object.assign(q, {src:[], prop:[], fw:'', gold:'', chain:'', tac:'', w:''}); if (VQ.threats.ids || VQ.threats.q) { const i = $('vq-in'); if (i) i.value = ''; vqApply(''); } else refreshTQ(); return; } /* v703: 'Clear all' empties the box of the left panel too, now that the line names it */")
rep("    if (d.rm) { q[d.rm] = ''; refreshTQ(); return; }",
    "    if (d.rm === 'vq') { const i = $('vq-in'); if (i) i.value = ''; vqApply(''); return; } /* v703 */\n"
    "    if (d.rm) { q[d.rm] = ''; refreshTQ(); return; }")
rep("return x.length || w ? postIdsOf(tqSet(), x.concat(", "return x.length || w || w2 ? postIdsOf(tqSet(), x.concat(")

# ---- C. Japanese -------------------------------------------------------------------------------------------------------------------
ls = s.split('\n'); j = [k for k, l in enumerate(ls) if l.startswith('  const J = {')]; assert len(j) == 1; j = j[0]
PT = '.map(([r, t]) => [new RegExp(r), t]);'; assert ls[j + 1].startswith('  const P = [') and ls[j + 1].endswith(PT)
J = json.loads(ls[j][len('  const J = '):-1]); P = json.loads(ls[j + 1][len('  const P = '):-len(PT)]); nJ, nP = len(J), len(P)
assert J['Find, or ask in this selection…'] == 'この選択内を検索、または質問…' and J['Words'] == '語句'
NEW = {'Find': '検索'}
for k, v in NEW.items(): assert k not in J, k; J[k] = v
ls[j] = '  const J = ' + json.dumps(J, ensure_ascii=False) + ';'
s = '\n'.join(ls); print('J', nJ, '->', len(J), '(new', len(NEW), ') · P', nP, '->', len(P))

# ---- the number -------------------------------------------------------------------------------------------------------------------
rep('>v702</span>', '>v703</span>'); rep('<!-- build v702 -->', '<!-- build v703 -->')
open(OUT, 'w', encoding='utf8').write(s); print('written', OUT, len(s.encode('utf8')), 'bytes')
