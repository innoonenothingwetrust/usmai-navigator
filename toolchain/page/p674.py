#!/usr/bin/env python3
"""v674 (Jacques, 26 Nov 2026; handoff from the Training Modules chat): E1, E2, E3 become timed Build races.
   E1 Digital System race · E2 Security System race · E3 Protect it.
   - a check set per race (E1 = the Day 1 checks; E2 = their mirror on the security side; E3 = both + the PAE checks)
   - the team canvas shows the race: clock, checks, COMPLETE (accepted only when every check is green; the lead machine calls it)
   - Judge board: the race view (check count, COMPLETE time, finishing order); the trainer starts and ends the race; the clock is shared
   - Training > Games text for E1-E3, English and Japanese
   Built on v672 (v673, the icon numbers, is held). usage: p674.py v672.html v674.html"""
import sys, json
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf8').read()

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, f'{c} != {n} :: {a[:100]}'
    s = s.replace(a, b)

# ---------------------------------------------------------------- 1. the games list
i = s.index("    { id:'E1', t:'Living USM — Guided Level 1'"); j = s.index("    { id:'E4', t:'Risk State Placement'")
NEW_GMS = """    { id:'E1', t:'Digital System race', day:1, slot:'12:30–12:45', mod:'D1AM2 The USM PAE Module · Level 1', col:'gold', tool:'after', kind:'race',
      goal:'A Build race. Each team builds a complete Digital System on its team canvas. The first team to call COMPLETE with every check green wins.', def:'Why did you stop decomposing where you did?' },
    { id:'E2', t:'Security System race', day:1, slot:'14:30–14:45', mod:'D1AM2 The USM PAE Module · Digital and Security System', col:'blue', tool:'after', kind:'race',
      goal:'A Build race. Each team builds a complete Security System on its team canvas: the mirror of the Digital System, on the security side. The first team to call COMPLETE with every check green wins.', def:'Who operates each security process, and who controls each security asset?' },
    { id:'E3', t:'Protect it', day:1, slot:'15:30–15:45', mod:'D1AM2 The USM PAE Module · Protection Assurance Expressions', col:'blue', tool:'after', kind:'race',
      goal:'A Build race. Each team puts both systems on one canvas and connects them: the Digital System, the Security System, and one end-to-end PAE between them. The first team to call COMPLETE with every check green wins.', def:'What exactly does this security do to this threat against this target?' },
"""
s = s[:i] + NEW_GMS + s[j:]

rep("const TOOLTXT = { after:['To be determined', 'How games E1 to E3 are played is to be determined; their time stays in the schedule.'],",
    "const TOOLTXT = { after:['Build race', 'Tool closed: no query. The team builds on its team canvas; the first team to call COMPLETE with every check green wins.'],")
rep("[['Launch',1],['Build',7],['Freeze',1],['Defend & review',5],['Reset',1]]", "[['Launch',1],['Build',7],['COMPLETE & freeze',1],['Defend & review',5],['Reset',1]]")
rep("${g.tool === 'open' ? 'Open' : 'After freeze'}</span></button>", "${g.tool === 'open' ? 'Open' : (g.kind === 'race' ? 'Build race' : 'After freeze')}</span></button>")
rep("'The team builds on its team canvas. From Day 2, a 2-minute query first. How games E1 to E3 are played is to be determined; their time stays in the schedule.'",
    "'The team builds on its team canvas. From Day 2, a 2-minute query first. E1 to E3 are timed Build races: the first team to call COMPLETE with every check green wins.'")
rep("`E1–E3: to be determined. E4–E11: ${clock(true)}.`", "`E1–E3: ${clock(false)}. E4–E11: ${clock(true)}.`")
rep("    switch (g.kind) {\n      case 'l1': return", "    switch (g.kind) {\n      case 'race': return racePanelHtml(g);\n      case 'l1': return")

# the Games clock follows the shared race clock while that race runs
rep("const gmElapsed = () => GM.timer.acc + (GM.timer.run ? Date.now() - GM.timer.t0 : 0);",
    "const gmElapsed = () => (raceOn() && RC.cur.game === GM.id) ? Math.max(0, Date.now() - Date.parse(RC.cur.at)) : GM.timer.acc + (GM.timer.run ? Date.now() - GM.timer.t0 : 0);")
rep("setInterval(() => { if (state.mode === 'games' && GM.timer.run) gmTick(); }, 250);",
    "setInterval(() => { if (state.mode === 'games' && (GM.timer.run || (raceOn() && RC.cur.game === GM.id))) gmTick(); }, 250);")


# race games have no reveal and no answer: the checks are the answer
rep("""      <button class="btn gm-rev" type="button" data-gm-act="reveal" ${GM.frozen ? '' : 'disabled'} title="Available after the freeze">${GM.revealed ? 'Hide reveal' : 'Reveal (TA)'}</button>
      <button class="btn gm-rev" type="button" data-gm-act="answer" ${GM.frozen ? '' : 'disabled'} title="The end state for this scenario, drawn by the Navigator (after the freeze)">${GM.answer ? 'Hide answer' : 'Answer (TA)'}</button></div></div>`;""",
    """      ${g.kind === 'race' ? '' : `<button class="btn gm-rev" type="button" data-gm-act="reveal" ${GM.frozen ? '' : 'disabled'} title="Available after the freeze">${GM.revealed ? 'Hide reveal' : 'Reveal (TA)'}</button>
      <button class="btn gm-rev" type="button" data-gm-act="answer" ${GM.frozen ? '' : 'disabled'} title="The end state for this scenario, drawn by the Navigator (after the freeze)">${GM.answer ? 'Hide answer' : 'Answer (TA)'}</button>`}</div></div>`;""")

# ---------------------------------------------------------------- 2. the race machinery
ANCH = "  function bBoardHtml(){\n"
JS = r"""  /* ===== v674 (Jacques, 26 Nov 2026): E1–E3 are timed Build races. The trainer starts a race (wb/_race); every team canvas opened from Training shows its clock and its checks; the lead machine calls COMPLETE, accepted only when every check is green; the Judge board lists check count, COMPLETE time and finishing order. Declared with var/function on purpose: the Games clock reads them early. ===== */
  var RACES = {
    E1:{ t:'Digital System race', c:'gold', rules:['One Digital System at the root, every Value Process composed in it', 'Two or more Value Processes', 'Every decomposed process has two or more sub-processes', 'Every lowest sub-process enabled by a Value Asset (1.1)', 'Every lowest process operated by a person (1.2)', 'Every lowest asset controlled by a person (1.3)', 'Every decomposed asset has its three components, one of each: Value Code, Value Data, Value Hardware'] },
    E2:{ t:'Security System race', c:'blue', rules:['One Security System at the root, every Security Process composed in it', 'Two or more Security Processes', 'Every decomposed security process has two or more sub-processes', 'Every lowest security sub-process enabled by a Security Asset (3.3)', 'Every lowest security process operated by a person (3.4)', 'Every lowest security asset controlled by a person (3.5)', 'Every decomposed security asset has its three components, one of each: Security Code, Security Data, Security Hardware'] },
    E3:{ t:'Protect it', c:'blue', rules:['Every check of E1 · Digital System race', 'Every check of E2 · Security System race', 'A Threat Vector threatens the target (2.1 or 2.2)', 'The Security Policy protects the target or resources the security (3.1 / 3.2)', 'A Security Process secures the target (3.6 / 3.7) or detects the threat (3.8)', 'The Verifier validates the security (4.1)', 'The Reporter reports to the Security Policy (4.2)'] } };
  var RC = { cur:null, unsub:null };
  var RACE_PH = [['Launch',1],['Build',7],['COMPLETE & freeze',1],['Defend & review',5],['Reset',1]];
  function raceOn(){ return !!(RC && RC.cur && RC.cur.on && RACES[RC.cur.game]); }
  function raceGame(){ return raceOn() ? RC.cur.game : (RACES[GM.id] ? GM.id : ''); }
  function raceMs(ms){ const x = Math.max(0, Math.floor(ms / 1000)); return Math.floor(x / 60) + ':' + String(x % 60).padStart(2, '0'); }
  /* the security side read like the value side: one Security System, its processes, their assets and people */
  function bShapeS(M){ M = bNormM(M || BD); const E = M.edges, N = M.nodes, isP = (n) => /^SPr/.test(n.t), isA = (n) => /^S[ACDH]$/.test(n.t);
    const kids = (id) => E.filter(e => e.n === '⊃' && e.f === id).map(e => bNode(e.t, M)).filter(Boolean).filter(isP);
    const under = new Set(E.filter(e => e.n === '⊂' && bNode(e.f, M) && bNode(e.f, M).t === 'SS').map(e => e.t));
    const parents = new Set(E.filter(e => e.n === '⊃').map(e => e.t));
    const procs = N.filter(isP), top = procs.filter(p => p.t === 'SPr' && !parents.has(p.id)), leaves = procs.filter(p => !kids(p.id).length), assets = N.filter(isA), ss = N.filter(n => n.t === 'SS');
    const enabled = (id) => E.some(e => e.n === '3.3' && e.t === id), operated = (id) => E.some(e => e.n === '3.4' && e.t === id), controlled = (id) => E.some(e => e.n === '3.5' && e.t === id);
    const parts = (id) => { const a = bNode(id, M); if (!a || a.t !== 'SA') return []; return [...new Map(E.filter(e => (e.f === id || e.t === id) && /^(3\.3|⊃|⊂)$/.test(e.n)).map(e => bNode(e.f === id ? e.t : e.f, M)).filter(n => n && /^S[CDH]$/.test(n.t)).map(n => [n.id, n])).values()]; }, lowAssets = assets.filter(a => !parts(a.id).length);
    return { M, kids, under, parents, procs, top, leaves, assets, lowAssets, parts, ss, enabled, operated, controlled }; }
  function raceE2(M){ const S = bShapeS(M), out = S.top.filter(p => !S.under.has(p.id));
    const dec = S.procs.filter(p => S.kids(p.id).length > 0), bad = dec.filter(p => S.kids(p.id).length === 1);
    const decA = S.assets.filter(a => a.t === 'SA' && S.parts(a.id).length), okA = (a) => { const P = S.parts(a.id); return ['SC', 'SD', 'SH'].every(t => P.filter(q => q.t === t).length === 1); }, badA = decA.filter(a => !okA(a));
    const over = S.assets.filter(a => a.t === 'SA' && S.parts(a.id).length && S.controlled(a.id));
    return [
      [S.ss.length === 1 && !out.length, S.ss.length === 1 ? (S.top.length && !out.length ? 'One Security System at the root, every Security Process composed in it' : `One Security System at the root · ${out.length} Security Process${out.length === 1 ? '' : 'es'} not yet composed in it`) : (S.ss.length ? `${S.ss.length} Security Systems · the root is one` : 'A Security System at the root (SS composed of SPr)'), S.ss.length === 1 ? out.map(p => p.id) : S.ss.map(d => d.id)],
      [S.top.length >= 2, `Two or more Security Processes (${S.top.length} on the canvas)`, S.top.map(p => p.id)],
      [S.procs.length > 0 && !bad.length, dec.length ? `Every decomposed security process has two or more sub-processes (${dec.length - bad.length} of ${dec.length})` : 'A security process may stop where its people and assets can be named; if decomposed, two or more sub-processes', bad.map(p => p.id)],
      [S.leaves.length > 0 && S.leaves.every(l => S.enabled(l.id)), S.leaves.length ? `Every lowest security sub-process enabled by a Security Asset (3.3) · ${S.leaves.filter(l => S.enabled(l.id)).length} of ${S.leaves.length}` : 'Every lowest security sub-process enabled by a Security Asset (3.3)', S.leaves.filter(l => !S.enabled(l.id)).map(p => p.id)],
      [S.leaves.length > 0 && S.leaves.every(p => S.operated(p.id)), S.leaves.length ? `Every lowest security process operated by a person (3.4) · ${S.leaves.filter(p => S.operated(p.id)).length} of ${S.leaves.length}` : 'Every lowest security process operated by a person (3.4)', S.leaves.filter(p => !S.operated(p.id)).map(p => p.id)],
      [S.lowAssets.length > 0 && S.lowAssets.every(a => S.controlled(a.id)) && !over.length, S.lowAssets.length ? `Every lowest security asset controlled by a person (3.5) · ${S.lowAssets.filter(a => S.controlled(a.id)).length} of ${S.lowAssets.length}` : 'Every lowest security asset controlled by a person (3.5)', S.lowAssets.filter(a => !S.controlled(a.id)).concat(over).map(a => a.id)],
      [S.assets.length > 0 && !badA.length, decA.length ? `Every decomposed security asset has its three components, one of each (${decA.length - badA.length} of ${decA.length})` : 'A security asset may stay whole; if decomposed, one Security Code, one Security Data, one Security Hardware', badA.map(a => a.id)]]; }
  function raceChecks(id, M){ M = (!M || M === BD) ? BD : { nodes:(M.nodes || []).map(n => Object.assign({}, n)), edges:M.edges || [] }; const E = M.edges, has = (n) => E.some(e => e.n === n);
    const d1 = () => WK_DAYS[0].checks(M, E, has);
    const pae = () => [[has('2.1') || has('2.2'), 'A Threat Vector threatens the target (2.1 or 2.2)'], [has('3.1') || has('3.2'), 'The Security Policy protects the target or resources the security (3.1 / 3.2)'], [E.some(e => isSecure(e.n) || /^3\.8/.test(e.n)), 'A Security Process secures the target (3.6 / 3.7) or detects the threat (3.8)'], [has('4.1'), 'The Verifier validates the security (4.1)'], [has('4.2'), 'The Reporter reports to the Security Policy (4.2)']];
    try { return id === 'E1' ? d1() : id === 'E2' ? raceE2(M) : id === 'E3' ? d1().concat(raceE2(M), pae()) : []; } catch(e) { return []; } }
  function raceSub(){ if (!BDB || RC.unsub) return; try { RC.unsub = BDB.doc('wb/_race').onSnapshot(snap => { const was = RC.cur && RC.cur.at; RC.cur = (snap.exists && snap.data()) || null; raceRefresh(!!(RC.cur && RC.cur.at !== was)); }, () => { RC.unsub = null; }); } catch(e) { RC.unsub = null; } }
  function raceRefresh(fresh){ try { if (state.mode === 'build' && bGame) { if (fresh && raceOn() && !bWork && BD.frozen) { BD.frozen = false; raceClear(); bSave(); if (bView === 'canvas') { renderBuild(); bToast('A new race has started: your model is unfrozen. What you built stays on the canvas.'); } } if (bView === 'canvas') { raceSync(); if (fresh && !bWork) bPush(); } else renderBuild(); } else if (state.mode === 'games' && RACES[GM.id]) gmTick(); } catch(e) {} }
  function raceMine(){ try { return JSON.parse(localStorage.getItem('usm-race-done') || 'null') || {}; } catch(e) { return {}; } }
  function raceClear(){ try { localStorage.removeItem('usm-race-done'); } catch(e) {} }
  function raceDone(){ if (!raceOn() || !BD.frozen) return ''; const m = raceMine(); return m.at === RC.cur.at ? (m.done || '') : ''; }
  function raceLead(){ return !!bTeam && !(typeof tmIsMember === 'function' && tmIsMember()) && !(typeof tmTA === 'function' && tmTA()) && !TM.owner; }
  /* what the lead machine adds to the model it saves for the judges while a race runs */
  function raceStamp(doc){ if (!raceOn() || !bGame || bWork) return; const L = raceChecks(RC.cur.game); doc.rg = RC.cur.game; doc.rat = RC.cur.at; doc.rn = L.filter(x => x[0]).length; doc.rN = L.length; doc.rdone = raceDone(); }
  function raceClockHtml(){ if (!raceOn()) return ''; const e = Math.max(0, Date.now() - Date.parse(RC.cur.at)); let acc = 0; for (const [n, m] of RACE_PH) { if (e < (acc + m) * 60000) return `<b>${esc(n)}</b> <span class="race-left">${raceMs((acc + m) * 60000 - e)}</span>`; acc += m; } return '<b>Time</b>'; }
  function raceBarHtml(){ const id = bGame && !bWork ? raceGame() : ''; if (!id) return '<div id="race-bar" hidden></div>';
    const R = RACES[id], on = raceOn(), L = raceChecks(id), n = L.filter(x => x[0]).length, all = L.length > 0 && n === L.length, done = raceDone(), lead = raceLead();
    const go = !on ? '<span class="gm-muted race-st">The race has not started: practice</span>' : done ? `<span class="race-done"><i class="ck">✓</i> <b>COMPLETE</b> <span class="race-left">${raceMs(Date.parse(done) - Date.parse(RC.cur.at))}</span></span>` : `<button class="btn race-go" type="button" data-bd-act="race-complete"${all && lead ? '' : ' disabled'} title="${all ? (lead ? 'Every check is green: call COMPLETE. The model is frozen and the time is recorded.' : 'Only the lead machine of the team calls COMPLETE') : 'Not complete: a red ✗ remains. Keep building.'}">COMPLETE</button>`;
    return `<div class="race" id="race-bar" style="--c:${GCOL[R.c]}"><div class="race-h"><span class="gm-badge" style="--c:${GCOL[R.c]}">${id}</span><b class="race-t">${esc(R.t)}</b>${on ? `<span class="race-clk" id="race-clk">${raceClockHtml()}</span>` : ''}<span class="race-n">${all ? '<i class="ck">✓</i>' : '<i class="nx">✗</i>'} <b>${n}</b> <span>of</span> <b>${L.length}</b></span>${go}</div>${on && done ? '<p class="gm-note race-msg">Your model is frozen. The TA confirms the freeze; then defend it.</p>' : on && !lead ? '<p class="gm-note race-msg">Only the lead machine of the team calls COMPLETE; its canvas is the one that counts.</p>' : ''}<ul class="bd-cl race-ck">${L.map(([ok, t]) => `<li class="${ok ? 'ok' : 'no'}">${ok ? '<i class="ck">✓</i>' : '<i class="nx">✗</i>'} ${usmColor(t)}</li>`).join('')}</ul></div>`; }
  function raceSync(){ const el = $('race-bar'); if (!el || state.mode !== 'build' || bView !== 'canvas') return; const h = raceBarHtml(); if (el.outerHTML !== h) el.outerHTML = h; }
  function raceComplete(){ if (!raceOn()) return; if (!raceLead()) { bToast('Only the lead machine of the team calls COMPLETE.', true); return; } const L = raceChecks(RC.cur.game); if (!L.length || !L.every(x => x[0])) { bToast('Not complete: a red ✗ remains. Keep building.', true); raceSync(); return; }
    BD.frozen = true; try { localStorage.setItem('usm-race-done', JSON.stringify({ at:RC.cur.at, done:new Date().toISOString() })); } catch(e) {} bSave(); renderBuild(); bToast('COMPLETE. Your model is frozen; the TA confirms the freeze.'); }
  function raceStart(){ if (!TM.owner || !BDB) return; const g = ($('race-game') || {}).value, o = { game:RACES[g] ? g : 'E1', at:new Date().toISOString(), on:true, fin:{} }; RC.cur = o; BDB.doc('wb/_race').set(o).catch(() => bToast('Could not start the race', true)); renderBuild(); }
  function raceEnd(){ if (!TM.owner || !BDB || !RC.cur) return; const o = Object.assign({}, RC.cur, { on:false, end:new Date().toISOString(), res:raceRows(RC.cur).map(r => ({ t:r.t, inr:r.inr, n:r.n, N:r.N, all:r.all, done:r.done })) }); RC.cur = o; BDB.doc('wb/_race').set(o).catch(() => bToast('Could not end the race', true)); renderBuild(); }
  /* Jacques, 26 Nov 2026: the finishing order gives the TA's 0–5 game score */
  function raceScore(pos){ return pos === 1 ? 5 : pos === 2 ? 4 : pos <= 4 ? 3 : 2; }
  function raceRows(cur){ const by = Object.fromEntries((bBoard || []).map(d => [d.team, d])), fin = cur.fin || {}, at = Date.parse(cur.at), N0 = raceChecks(cur.game, { nodes:[], edges:[] }).length;
    return TEAMS.map(t => { const d = by[t], inr = !!d && d.rat === cur.at, L = inr ? raceChecks(cur.game, d) : null, n = L ? L.filter(x => x[0]).length : 0, N = L && L.length ? L.length : N0, all = !!L && L.length > 0 && n === N; return { t, inr, n, N, all, done:inr && d.rdone && all ? Date.parse(fin[t] || d.rdone) - at : null }; }); }
  /* the race view of the trainer and the TAs, on the Judge board */
  function raceBoardHtml(){ if (!tmJudge()) return ''; raceSub(); const cur = RC.cur && RACES[RC.cur.game] ? RC.cur : null, on = raceOn(), game = cur ? cur.game : (RACES[GM.id] ? GM.id : 'E1');
    const ctl = TM.owner ? `<span class="race-ctl"><label class="gm-f"><span>Race</span><select id="race-game"${on ? ' disabled' : ''}>${Object.keys(RACES).map(k => `<option value="${k}"${k === game ? ' selected' : ''}>${k} · ${esc(RACES[k].t)}</option>`).join('')}</select></label>${on ? '<button class="btn" type="button" data-bd-act="race-end">End the race</button>' : `<button class="btn" type="button" data-bd-act="race-start">${cur ? 'Start a new race' : 'Start the race'}</button>`}</span>` : '';
    if (!cur) return `<div class="race rb" id="race-board"><div class="race-h"><b class="race-t">Build race</b><span class="gm-muted race-st">No race has been started yet.</span>${ctl}</div></div>`;
    const R = RACES[cur.game], fin = cur.fin || {};
    const rows = !on && Array.isArray(cur.res) ? cur.res.map(r => Object.assign({}, r)) : raceRows(cur);
    if (TM.owner && on && BDB) { const nf = {}; rows.forEach(r => { if (r.done != null) nf[r.t] = fin[r.t] || new Date().toISOString(); }); if (JSON.stringify(nf) !== JSON.stringify(fin)) { const o = Object.assign({}, cur, { fin:nf }); RC.cur = o; BDB.doc('wb/_race').set(o).catch(() => {}); } }
    const ord = rows.filter(r => r.done != null).sort((a, b) => a.done - b.done); ord.forEach((r, i) => { r.pos = i + 1; });
    const list = ord.concat(rows.filter(r => r.done == null));
    return `<div class="race rb" id="race-board" style="--c:${GCOL[R.c]}"><div class="race-h"><span class="gm-badge" style="--c:${GCOL[R.c]}">${cur.game}</span><b class="race-t">${esc(R.t)}</b>${on ? `<span class="race-clk" id="race-clk">${raceClockHtml()}</span>` : '<span class="gm-muted race-st">Race ended</span>'}<span class="race-n"><b>${ord.length}</b> <span>of</span> <b>${TEAMS.length}</b> <span>teams complete</span></span>${ctl}</div>
      <table class="race-tb"><thead><tr><th>Order</th><th>Team</th><th>Checks</th><th>COMPLETE</th><th>Game score</th></tr></thead><tbody>${list.map(r => `<tr class="${r.pos ? 'fin' : ''}${r.pos === 1 ? ' win' : ''}"><td class="race-pos">${r.pos ? r.pos : ''}</td><td><b>${esc(tmName(r.t))}</b></td><td class="race-cn">${r.inr ? `${r.all ? '<i class="ck">✓</i>' : '<i class="nx">✗</i>'} <b>${r.n}</b> <span>of</span> <b>${r.N}</b>` : '<span class="gm-muted">Not on the team canvas yet</span>'}</td><td class="race-tm">${r.done != null ? `<i class="ck">✓</i> <span class="race-left">${raceMs(r.done)}</span>` : (r.inr ? `<span class="gm-muted">${on ? 'building' : 'not complete'}</span>` : '')}</td><td class="race-sc">${r.pos ? `<b>${raceScore(r.pos)}</b>` : (on ? '' : '<b>1</b>')}</td></tr>`).join('')}</tbody></table>
      <p class="gm-note race-msg">Order: the first team to call COMPLETE with every check green. Times run from the start of the race. The TA confirms each freeze.</p><p class="gm-note race-msg">Game score, entered by the TA: 1st 5 · 2nd 4 · 3rd and 4th 3 · any other team complete 2 · not complete 1.</p></div>`; }
  function racePanelHtml(g){ const R = RACES[g.id]; if (!R) return '';
    return `<h4 class="sec">How the race runs</h4><ul class="race-how"><li>Each team builds on its own team canvas, in its own industry. The tool is closed: no query.</li><li>Each check turns to a green tick as it is met. A red ✗ on any check means not complete: the team keeps building.</li><li>COMPLETE is accepted only when every check is green. The lead machine of the team calls it; the model is frozen and the time is recorded.</li><li>The first team complete wins. The TA confirms each freeze.</li><li>Game score, entered by the TA: 1st 5 · 2nd 4 · 3rd and 4th 3 · any other team complete 2 · not complete 1.</li><li>The canvas carries from one race to the next: what the team built in E1 and E2 stays for E3. A new race unfreezes the model.</li></ul>
      <h4 class="sec">The checks: all green to win</h4><ol class="race-rules">${R.rules.map(t => `<li>${usmColor(t)}</li>`).join('')}</ol>
      <p><button class="btn" type="button" data-gm-act="canvas">Open the team canvas</button></p>
      <p class="gm-note">Trainer and TAs: open the team canvas, then Judge board · all teams. The race view shows each team’s check count, its COMPLETE time and the finishing order. The trainer starts and ends the race; the clock is shared with the room.</p>`; }
  setInterval(() => { try { if (!raceOn() || state.mode !== 'build') return; const c = $('race-clk'); if (c) { const h = raceClockHtml(); if (c.innerHTML !== h) c.innerHTML = h; } } catch(e) {} }, 500);
"""
rep(ANCH, JS + ANCH)

# hooks
rep("BDB = db; if (state.mode === 'build') bStatus();", "BDB = db; try { raceSub(); } catch(e) {} if (state.mode === 'build') bStatus();")
rep("frozen:!!BD.frozen, updated:new Date().toISOString() }; if (bWork) { doc.day = WK.day; doc.notes = WK.notes; doc.done = wkProgress().map(x => x[0] + '/' + x[1]).join(' '); } BDB.doc(bCol() + '/' + bTeam).set(doc)",
    "frozen:!!BD.frozen, updated:new Date().toISOString() }; if (bWork) { doc.day = WK.day; doc.notes = WK.notes; doc.done = wkProgress().map(x => x[0] + '/' + x[1]).join(' '); } else { try { raceStamp(doc); } catch(e) {} } BDB.doc(bCol() + '/' + bTeam).set(doc)")
rep("pill.outerHTML = bChkPill(); } wkBriefSync(); }", "pill.outerHTML = bChkPill(); } wkBriefSync(); try { raceSync(); } catch(e) {} }")
rep("      ${bWork && bView === 'canvas' ? wkPanel() : ''}\n      ${bView === 'board' ? bBoardHtml() :", "      ${bWork && bView === 'canvas' ? wkPanel() : ''}${bGame && !bWork && bView === 'canvas' ? raceBarHtml() : ''}\n      ${bView === 'board' ? raceBoardHtml() + bBoardHtml() :")
rep("else if (act === 'freeze') { BD.frozen = !BD.frozen; bSave();", "else if (act === 'race-complete') raceComplete();\n    else if (act === 'race-start') raceStart();\n    else if (act === 'race-end') raceEnd();\n    else if (act === 'freeze') { BD.frozen = !BD.frozen; if (!BD.frozen) raceClear(); bSave();")
rep("function bOpenGame(){ bSwap(false); bGame = true; setMode('build'); }", "function bOpenGame(){ bSwap(false); bGame = true; try { raceSub(); } catch(e) {} setMode('build'); }")

# ---------------------------------------------------------------- 3. style
END = '.gi .gl .gly{width:11px;height:11px;margin-right:6px;vertical-align:-1px}\n'
CSS = """/* v674: the Build races */
.race{margin:10px 0 12px;padding:10px 14px 12px;border-radius:10px;background:var(--panel,rgba(127,127,127,.08));border-left:6px solid var(--c,var(--gold))}
.race-h{display:flex;flex-wrap:wrap;align-items:center;gap:10px 16px}
.race-t{font-size:17px}
.race-clk{font:600 17px var(--f-mono)}.race-clk b{font:600 13px var(--f-body);margin-right:4px}
.race-left{font-family:var(--f-mono);font-weight:600}
.race-n{font-size:15px}.race-n b{font-family:var(--f-mono)}
.race-go{font-weight:700;letter-spacing:.04em}.race-go:disabled{opacity:.45;cursor:not-allowed}
.race-done{font-size:15px}
.race-ctl{margin-left:auto;display:flex;align-items:flex-end;gap:10px}
.race-ck{columns:2 340px;column-gap:28px;margin:10px 0 0;font-size:14px}.race-ck li{break-inside:avoid}
.race-msg{margin:8px 0 0}
.race-tb{width:100%;border-collapse:collapse;margin-top:10px;font-size:15px}
.race-tb th{text-align:left;font-weight:600;font-size:13px;padding:4px 10px;opacity:.75}
.race-tb td{padding:7px 10px;border-top:1px solid rgba(127,127,127,.25)}
.race-tb .race-sc{font-family:var(--f-mono);font-size:17px}
.race-tb .race-pos{font:700 18px var(--f-mono);width:70px}
.race-tb tr.win td{background:rgba(127,127,127,.12)}
.race-how{margin:6px 0 12px 18px}.race-how li{margin:4px 0}
.race-rules{margin:6px 0 14px 22px}.race-rules li{margin:4px 0}
"""
rep(END, END + CSS)

# ---------------------------------------------------------------- 4. Japanese
ls = s.split('\n'); jl = [n for n, l in enumerate(ls) if l.startswith('  const J = {')][0]; J = json.loads(ls[jl][len('  const J = '):-1])
NEWJ = {
 'Digital System race': 'デジタルシステム・レース', 'Security System race': 'セキュリティシステム・レース', 'Protect it': '保護する',
 'Build race': 'ビルドレース', 'COMPLETE & freeze': 'COMPLETE・凍結', 'COMPLETE': 'COMPLETE', 'Time': '時間終了',
 'Tool closed: no query. The team builds on its team canvas; the first team to call COMPLETE with every check green wins.': 'ツールは閉じます：検索はしません。チームはチームのキャンバスでビルドします。すべてのチェックが緑になった状態で最初にCOMPLETEを宣言したチームが勝ちです。',
 'A Build race. Each team builds a complete Digital System on its team canvas. The first team to call COMPLETE with every check green wins.': 'ビルドレースです。各チームはチームのキャンバスに完全なデジタルシステムをビルドします。すべてのチェックが緑になった状態で最初にCOMPLETEを宣言したチームが勝ちです。',
 'A Build race. Each team builds a complete Security System on its team canvas: the mirror of the Digital System, on the security side. The first team to call COMPLETE with every check green wins.': 'ビルドレースです。各チームはチームのキャンバスに完全なセキュリティシステムをビルドします。デジタルシステムをセキュリティ側に映したものです。すべてのチェックが緑になった状態で最初にCOMPLETEを宣言したチームが勝ちです。',
 'A Build race. Each team puts both systems on one canvas and connects them: the Digital System, the Security System, and one end-to-end PAE between them. The first team to call COMPLETE with every check green wins.': 'ビルドレースです。各チームは二つのシステムを一つのキャンバスに置き、つなぎます：デジタルシステム、セキュリティシステム、そして両者の間のエンドツーエンドのPAEを一つ。すべてのチェックが緑になった状態で最初にCOMPLETEを宣言したチームが勝ちです。',
 'Who operates each security process, and who controls each security asset?': '各セキュリティプロセスを運用するのは誰で、各セキュリティ資産をコントロールするのは誰ですか。',
 'The team builds on its team canvas. From Day 2, a 2-minute query first. E1 to E3 are timed Build races: the first team to call COMPLETE with every check green wins.': 'チームはチームのキャンバスでビルドします。2日目からは、まず2分間の検索を行います。E1〜E3は時間を計るビルドレースです：すべてのチェックが緑になった状態で最初にCOMPLETEを宣言したチームが勝ちです。',
 'E1–E3: Launch 1 · Build 7 · COMPLETE & freeze 1 · Defend & review 5 · Reset 1. E4–E11: Launch 1 · Query 2 · Build 5 · Freeze 1 · Defend & review 5 · Reset 1.': 'E1〜E3：開始 1 · ビルド 7 · COMPLETE・凍結 1 · 弁明とレビュー 5 · リセット 1。E4〜E11：開始 1 · 検索 2 · ビルド 5 · 凍結 1 · 弁明とレビュー 5 · リセット 1。',
 'How the race runs': 'レースの進め方', 'The checks: all green to win': 'チェック：すべて緑で勝ち', 'Open the team canvas': 'チームキャンバスを開く',
 'Each team builds on its own team canvas, in its own industry. The tool is closed: no query.': '各チームは自分のチームキャンバスで、自分の業種でビルドします。ツールは閉じます：検索はしません。',
 'Each check turns to a green tick as it is met. A red ✗ on any check means not complete: the team keeps building.': '各チェックは満たされると緑のチェックマークになります。どれか一つでも赤い ✗ があれば未完了です：チームはビルドを続けます。',
 'COMPLETE is accepted only when every check is green. The lead machine of the team calls it; the model is frozen and the time is recorded.': 'COMPLETEは、すべてのチェックが緑のときだけ受け付けられます。チームのリードマシンが宣言します。モデルは凍結され、時間が記録されます。',
 'The first team complete wins. The TA confirms each freeze.': '最初に完了したチームが勝ちです。TAが各凍結を確認します。',
 'Trainer and TAs: open the team canvas, then Judge board · all teams. The race view shows each team’s check count, its COMPLETE time and the finishing order. The trainer starts and ends the race; the clock is shared with the room.': 'トレーナーとTA：チームキャンバスを開き、「審査ボード · 全チーム」を選びます。レース表示には、各チームのチェック数、COMPLETEの時間、ゴール順が表示されます。レースの開始と終了はトレーナーが行い、時計は会場全体で共有されます。',
 'The race has not started: practice': 'レースはまだ始まっていません：練習', 'of': '／',
 'Your model is frozen. The TA confirms the freeze; then defend it.': 'モデルは凍結されました。TAが凍結を確認します。その後、弁明します。',
 'Only the lead machine of the team calls COMPLETE; its canvas is the one that counts.': 'COMPLETEを宣言するのはチームのリードマシンだけです。カウントされるのはそのキャンバスです。',
 'Only the lead machine of the team calls COMPLETE.': 'COMPLETEを宣言するのはチームのリードマシンだけです。',
 'Not complete: a red ✗ remains. Keep building.': '未完了です：赤い ✗ が残っています。ビルドを続けてください。',
 'COMPLETE. Your model is frozen; the TA confirms the freeze.': 'COMPLETE。モデルは凍結されました。TAが凍結を確認します。',
 'Race': 'レース', 'End the race': 'レースを終了', 'Start the race': 'レースを開始', 'Start a new race': '新しいレースを開始', 'No race has been started yet.': 'まだレースは始まっていません。', 'Race ended': 'レース終了',
 'teams complete': 'チーム完了', 'Order': '順位', 'Checks': 'チェック', 'Not on the team canvas yet': 'まだチームキャンバスにいません', 'building': 'ビルド中',
 'Order: the first team to call COMPLETE with every check green. Times run from the start of the race. The TA confirms each freeze.': '順位：すべてのチェックが緑になった状態で最初にCOMPLETEを宣言したチームから。時間はレース開始から計ります。TAが各凍結を確認します。',
 'not complete': '未完了', 'A new race has started: your model is unfrozen. What you built stays on the canvas.': '新しいレースが始まりました：モデルの凍結を解除しました。ビルドしたものはキャンバスに残ります。', 'The canvas carries from one race to the next: what the team built in E1 and E2 stays for E3. A new race unfreezes the model.': 'キャンバスはレースからレースへ引き継がれます：E1とE2でビルドしたものはE3でも残ります。新しいレースが始まると、モデルの凍結は解除されます。',
 'Game score': 'ゲームスコア', 'Game score, entered by the TA: 1st 5 · 2nd 4 · 3rd and 4th 3 · any other team complete 2 · not complete 1.': 'ゲームスコア（TAが入力）：1位 5 · 2位 4 · 3位と4位 3 · そのほかの完了チーム 2 · 未完了 1。',
 'Could not start the race': 'レースを開始できませんでした', 'Could not end the race': 'レースを終了できませんでした',
 # the race rules as listed on the Games page
 'Two or more Value Processes': '二つ以上の価値プロセス', 'Every decomposed process has two or more sub-processes': '分離されたすべてのプロセスにサブプロセスが2つ以上',
 'Every decomposed asset has its three components, one of each: Value Code, Value Data, Value Hardware': '分離されたすべての資産に3つのコンポーネントが1つずつある：価値コード、価値データ、価値ハードウェア',
 'One Security System at the root, every Security Process composed in it': '根にセキュリティシステムが一つ、すべてのセキュリティプロセスがその中に構成されている',
 'Two or more Security Processes': '二つ以上のセキュリティプロセス', 'Every decomposed security process has two or more sub-processes': '分離されたすべてのセキュリティプロセスにサブプロセスが2つ以上',
 'Every lowest security sub-process enabled by a Security Asset (3.3)': '最下層のセキュリティサブプロセスすべてがセキュリティ資産によって支えられている（3.3）',
 'Every lowest security process operated by a person (3.4)': 'すべての最下層セキュリティプロセスを人が運用する（3.4）',
 'Every lowest security asset controlled by a person (3.5)': 'すべての最下層のセキュリティ資産を人がコントロールする（3.5）',
 'Every decomposed security asset has its three components, one of each: Security Code, Security Data, Security Hardware': '分離されたすべてのセキュリティ資産に3つのコンポーネントが1つずつある：セキュリティコード、セキュリティデータ、セキュリティハードウェア',
 'Every check of E1 · Digital System race': 'E1 · デジタルシステム・レースのすべてのチェック', 'Every check of E2 · Security System race': 'E2 · セキュリティシステム・レースのすべてのチェック',
 'A Security System at the root (SS composed of SPr)': '根にセキュリティシステム（SS が SPr で構成される）',
 'A security process may stop where its people and assets can be named; if decomposed, two or more sub-processes': 'セキュリティプロセスは人と資産を特定できるところで止めてよい。分離する場合はサブプロセスを2つ以上',
 'A security asset may stay whole; if decomposed, one Security Code, one Security Data, one Security Hardware': 'セキュリティ資産は分離しなくてもかまいません。分離する場合は、セキュリティコード1つ、セキュリティデータ1つ、セキュリティハードウェア1つ',
 'Every check is green: call COMPLETE. The model is frozen and the time is recorded.': 'すべてのチェックが緑です：COMPLETEを宣言してください。モデルは凍結され、時間が記録されます。',
 'Only the lead machine of the team calls COMPLETE': 'COMPLETEを宣言するのはチームのリードマシンだけです',
}
for k in ['How games E1 to E3 are played is to be determined; their time stays in the schedule.', 'The team builds on its team canvas. From Day 2, a 2-minute query first. How games E1 to E3 are played is to be determined; their time stays in the schedule.', 'E1–E3: to be determined. E4–E11: Launch 1 · Query 2 · Build 5 · Freeze 1 · Defend & review 5 · Reset 1.']:
    J.pop(k, None)
for k, v in NEWJ.items():
    assert k not in J or J[k] == v, ('clash', k, J.get(k)); J[k] = v
ls[jl] = '  const J = ' + json.dumps(J, ensure_ascii=False) + ';'
pl = [n for n, l in enumerate(ls) if l.startswith('  const P = [')][0]; tail = '].map(([r, t]) => [new RegExp(r), t]);'
assert ls[pl].endswith(tail)
PAT = [
 [r'^(E[123]) · (Digital System race|Security System race|Protect it)$', '$1 · $T2'],
 [r'^One Security System at the root · (\d+) Security Process(?:es)? not yet composed in it$', '根にセキュリティシステムが一つ · まだ構成されていないセキュリティプロセスが $1'],
 [r'^(\d+) Security Systems · the root is one$', 'セキュリティシステムが $1 · 根は一つです'],
 [r'^Two or more Security Processes \((\d+) on the canvas\)$', '二つ以上のセキュリティプロセス（キャンバス上に $1）'],
 [r'^Every decomposed security process has two or more sub-processes \((\d+) of (\d+)\)$', '分離されたすべてのセキュリティプロセスにサブプロセスが2つ以上（$2 中 $1）'],
 [r'^Every lowest security sub-process enabled by a Security Asset \(3\.3\) · (\d+) of (\d+)$', '最下層のセキュリティサブプロセスすべてがセキュリティ資産によって支えられている（3.3）· $2 中 $1'],
 [r'^Every lowest security process operated by a person \(3\.4\) · (\d+) of (\d+)$', 'すべての最下層セキュリティプロセスを人が運用する（3.4） · $2 中 $1'],
 [r'^Every lowest security asset controlled by a person \(3\.5\) · (\d+) of (\d+)$', 'すべての最下層のセキュリティ資産を人がコントロールする（3.5） · $2 中 $1'],
 [r'^Every decomposed security asset has its three components, one of each \((\d+) of (\d+)\)$', '分離されたすべてのセキュリティ資産に3つのコンポーネントが1つずつある（$2 中 $1）'],
]
ls[pl] = ls[pl][:-len(tail)] + ',' + ','.join(json.dumps(x, ensure_ascii=False) for x in PAT) + tail
s = '\n'.join(ls)

rep('<!-- build v672 -->', '<!-- build v674 -->')
open(dst, 'w', encoding='utf8').write(s)
print('ok', len(s))
