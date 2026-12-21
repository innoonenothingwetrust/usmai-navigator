#!/usr/bin/env python3
"""v690 (Jacques, 30 Nov 2026 16:53, 'Fix', after part 2 of the safety review: the work period and the races):
   A. A change of lead never replaces the team's project by the canvas of the new lead's machine.
      A1. A machine of a team with no lead ('open') writes only its own sandbox (prop/<team>__<dev>, wb/<team>__<dev>),
          never the team's project or the team's notebooks.
      A2. A machine that becomes the lead first reads the team's saved project (work/<team> and builds/<team>) and loads it;
          until that is done it writes nothing to the team's project. Its own canvas is kept (its sandbox under Proposals,
          and a copy in this browser: usm-work-mine / usm-build-mine). A lead that carries on is known by a note in its
          browser (usm-lead-rec). The same for the team's notebooks: the new lead takes the team's, not its own.
   B. Race: the trainer's page stamps each finish from any view (a listener on builds/ while a race runs), no longer only
      while the race board is on screen. A team found already finished when the trainer's page opens gets its own laptop's
      time, marked 'team clock'.
   C. Team window, Lead line: the fourth column shows the account number, like every other line (it showed the machine label).
   No new button. usage: p690.py v689.html v690.html [version]"""
import sys, json
src, dst = sys.argv[1:3]; V = sys.argv[3] if len(sys.argv) > 3 else 'v690'
s = open(src, encoding='utf8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, f'{c} != {n} :: {a[:110]}'; s = s.replace(a, b)

# ---------- A1: no lead -> sandbox only ----------
rep("if (typeof tmIsMember === 'function' && tmIsMember()) { const c0 = bChecks(), pd = {",
    "if (typeof tmRole === 'function' && tmRole() === 'lead' && !TM.leadOk) { bStatus('Loading the team’s saved project…'); return; } /* v690: a new lead writes nothing before it has read the team's project */\n"
    "    if (typeof tmIsMember === 'function' && (tmIsMember() || tmRole() === 'open')) { /* v690: with no lead, a machine saves its own sandbox only */ const c0 = bChecks(), pd = {")
rep("(typeof tmRole === 'function' && tmRole() === 'member' ? `Your sandbox · backed up for ${tmName(bTeam)}`",
    "(typeof tmRole === 'function' && /^(member|open)$/.test(tmRole()) ? `Your sandbox · backed up for ${tmName(bTeam)}`")
rep("const r = tmRole(); if (r === 'pending' || r === 'ta') return; clearTimeout(TM.t); TM.t = setTimeout(() => { const upd = new Date().toISOString(); TM.last = upd; TM.seen = upd; if (r === 'member') {",
    "const r = tmRole(); if (r === 'pending' || r === 'ta' || (r === 'lead' && !TM.leadOk)) return; clearTimeout(TM.t); TM.t = setTimeout(() => { const upd = new Date().toISOString(); TM.last = upd; TM.seen = upd; if (r === 'member' || r === 'open') {")

# ---------- A2: a new lead reads the team's project first ----------
FN = r"""/* v690 (Jacques, 30 Nov 2026, 'Fix'): the team's project lives in the shared storage; a machine that becomes the lead reads it before it may write */
  function tmLeadRec(){ try { return JSON.parse(localStorage.getItem('usm-lead-rec') || 'null'); } catch(e) { return null; } }
  function tmLeadRecSet(since){ try { localStorage.setItem('usm-lead-rec', JSON.stringify({ team:bTeam, since:since || '' })); } catch(e) {} }
  function tmLeadGate(was, how){ let now = ''; try { now = tmRole(); } catch(e) {}
    if (now !== 'lead') { TM.leadOk = false; TM.leadKey = ''; clearTimeout(TM.leadT); if (now === 'member' || now === 'open') { try { localStorage.removeItem('usm-lead-rec'); } catch(e) {} } return; }
    const since = (TM.lead && TM.lead.since) || '', key = bTeam + '|' + since; if (TM.leadKey === key) return;
    const rec = tmLeadRec(), carry = (TM.leadOk && was === 'lead') || !!(rec && rec.team === bTeam && rec.since === since); TM.leadKey = key; clearTimeout(TM.leadT);
    if (carry) { TM.leadOk = true; tmLeadRecSet(since); return; }
    TM.leadOk = false; tmLeadEnter(how === 'first' || (how === 'snap' && was === 'pending' && !rec && !(TM.lead && TM.lead.from)), key, since); }
  /* 0 nothing to load · 1 the team's project loaded · 2 this machine's canvas kept (a lead from before v690, or the first machine of the team) */
  function tmLeadLoad(col, d, trust){ if (!d || !Array.isArray(d.nodes) || !d.nodes.length) return 0;
    const work = col === 'work', ex = work ? wkExGet() : null, key = work ? (ex ? (ex.k || 'usm-work') + '-own' : 'usm-work') : 'usm-build', act = !ex && !TM.actas && bWork === work;
    const loc = act ? { nodes:BD.nodes, edges:BD.edges, seq:BD.seq } : (bLoadStore(key) || {}), ln = loc.nodes || [], sig = (o) => JSON.stringify([o.nodes || [], o.edges || []]);
    if (ln.length && sig(loc) === sig(d)) return 0; if (ln.length && trust) return 2;
    if (ln.length) { try { localStorage.setItem((work ? 'usm-work' : 'usm-build') + '-mine', JSON.stringify({ team:bTeam, at:new Date().toISOString(), nodes:ln, edges:loc.edges || [], seq:loc.seq || 1 })); } catch(e) {} }
    const cp = JSON.parse(JSON.stringify({ nodes:d.nodes, edges:d.edges || [], vb:d.vb || null })), seq = d.seq || (Math.max(0, ...cp.nodes.map(n => n.id || 0), ...cp.edges.map(e => e.id || 0)) + 1), frozen = work ? false : !!d.frozen;
    if (act) { BD.nodes = cp.nodes; BD.edges = cp.edges; BD.seq = seq; BD.vb = cp.vb; BD.sel = null; BD.hl = null; BD.frozen = frozen; BD.exnote = null; }
    try { let o = {}; try { o = JSON.parse(localStorage.getItem(key) || '{}') || {}; } catch(e) {} localStorage.setItem(key, JSON.stringify(Object.assign(o, { nodes:cp.nodes, edges:cp.edges, seq, vb:cp.vb, frozen, exnote:null }))); } catch(e) {}
    if (work && (d.notes || d.day)) { if (ex) { try { localStorage.setItem('usm-work-meta-own', JSON.stringify({ day:d.day || 1, notes:d.notes || {} })); } catch(e) {} } else { if (d.notes) WK.notes = Object.assign({}, d.notes); if (d.day) WK.day = d.day; wkSaveMeta(); } }
    if (!work && d.rat && d.rdone) { try { localStorage.setItem('usm-race-done', JSON.stringify({ at:d.rat, done:d.rdone })); } catch(e) {} }
    return 1; }
  async function tmLeadEnter(trust, key, since){ const t = bTeam, live = () => TM.leadKey === key && bTeam === t && tmRole() === 'lead'; let got = 0;
    try { bStatus('Loading the team’s saved project…');
      for (const col of ['work', 'builds']) { const snap = await BDB.doc(col + '/' + t).get(); if (!live()) return; const d = snap && typeof snap.data === 'function' ? (snap.exists === false ? null : snap.data()) : snap; if (tmLeadLoad(col, d, trust) === 1) got++; }
      TM.leadOk = true; tmLeadRecSet(since); bStatus();
      if (got) { try { if (state.mode === 'build') { renderBuild(); try { bRedraw(true); } catch(e) {} } else if (state.mode === 'work') wbRender(); } catch(e) {} bToast('You are the lead now: the team’s saved project is loaded. Your own canvas is kept under Proposals.'); }
      else { try { if (BD.nodes && BD.nodes.length) bPush(); } catch(e) {} } /* an empty canvas is never sent as the team's project by this step */
    } catch(e) { if (live()) { bStatus('Could not load the team’s project yet; trying again'); TM.leadT = setTimeout(() => { if (live()) tmLeadEnter(trust, key, since); }, 4000); } } }
  function tmLeadTake(){"""
rep("function tmLeadTake(){ if (!BDB || !bTeam || TM.owner || tmTA()) return;",
    FN + " if (!BDB || !bTeam || TM.owner || tmTA()) return; const was0 = tmRole();")
rep("TM.lead = { team:bTeam, dev:DEV, who:tmMe(), since:new Date().toISOString() }; BDB.doc('lead/' + bTeam).set(TM.lead).then(() => { tmSay(",
    "TM.lead = { team:bTeam, dev:DEV, who:tmMe(), since:new Date().toISOString() }; try { TM.seen = ''; TM.last = ''; tmLeadGate(was0, 'take'); } catch(e) {} BDB.doc('lead/' + bTeam).set(TM.lead).then(() => { tmSay(")
rep("function tmLeadSub(){ if (TM.lunsub) { try { TM.lunsub(); } catch(e) {} TM.lunsub = null; } TM.lead = null;",
    "function tmLeadSub(){ if (TM.lunsub) { try { TM.lunsub(); } catch(e) {} TM.lunsub = null; } TM.lead = null; TM.leadOk = false; TM.leadKey = ''; clearTimeout(TM.leadT);")
rep("else TM.lead = d;\n      const now = tmRole(); if (now !== was) { try { bRO = false; tmSub();",
    "else TM.lead = d;\n      const now = tmRole(); try { tmLeadGate(was, d ? 'snap' : 'first'); } catch(e) {} if (now !== was) { try { bRO = false; if (now === 'lead' && (was === 'member' || was === 'open')) { TM.seen = ''; TM.last = ''; } /* v690: the new lead takes the team's notebooks */ tmSub();")
# hand over: the last save of the old lead lands before the new lead reads; the note 'from' is never empty
rep("since:new Date().toISOString(), from:tmMe() } : { team:bTeam, dev:'', who:'', released:new Date().toISOString(), from:tmMe() };",
    "since:new Date().toISOString(), from:tmMe() || 'lead' } : { team:bTeam, dev:'', who:'', released:new Date().toISOString(), from:tmMe() || 'lead' };")
rep(".catch(() => tmStatus('Could not hand over the lead')), 1500); }", ".catch(() => tmStatus('Could not hand over the lead')), 2500); }")

# ---------- B: the finish stamps of a race, from any view of the trainer ----------
rep("if (TM.owner && on && BDB) { const nf = {}; rows.forEach(r => { if (r.done != null) nf[r.t] = fin[r.t] || new Date().toISOString(); }); if (JSON.stringify(nf) !== JSON.stringify(fin)) { const o = Object.assign({}, cur, { fin:nf }); RC.cur = o; BDB.doc('wb/_race').set(o).catch(() => {}); } }",
    "try { raceWatch(); } catch(e) {} /* v690: the stamps are set by raceWatch, from any view */")
rep("function raceRefresh(fresh){ try {",
    """/* v690: while a race runs, the trainer's page listens to the teams' models and stamps each finish with its own clock, whatever is on screen */
  function raceWatch(){ const need = !!(TM.owner && BDB && raceOn()); if (!need) { if (RC.wun) { try { RC.wun(); } catch(e) {} RC.wun = null; } RC.wat = ''; return; } if (RC.wun && RC.wat === RC.cur.at) return; if (RC.wun) { try { RC.wun(); } catch(e) {} RC.wun = null; } const at0 = RC.cur.at; RC.wat = at0; let first = true;
    try { RC.wun = BDB.collection('builds').onSnapshot(snap => { const cur = RC.cur; if (!TM.owner || !cur || !cur.on || cur.at !== at0) return; const nf = Object.assign({}, cur.fin || {}), ne = Object.assign({}, cur.est || {}), t0 = Date.parse(cur.at), now = Date.now(); let ch = false;
        snap.docs.map(x => x.data()).filter(d => d && !d.kind && TEAMS.includes(d.team) && d.rat === cur.at).forEach(d => { const L = d.rdone ? raceChecks(cur.game, d) : [], done = L.length > 0 && L.every(x => x[0]);
          if (!done) { if (nf[d.team]) { delete nf[d.team]; delete ne[d.team]; ch = true; } return; } if (nf[d.team]) return;
          const own = Date.parse(d.rdone); if (first && own >= t0 && own <= now) { nf[d.team] = d.rdone; ne[d.team] = 1; } else nf[d.team] = new Date().toISOString(); ch = true; });
        first = false; if (ch) { const o = Object.assign({}, RC.cur, { fin:nf, est:ne }); RC.cur = o; BDB.doc('wb/_race').set(o).catch(() => {}); try { raceRefresh(false); } catch(e) {} } }, () => { RC.wun = null; RC.wat = ''; }); } catch(e) { RC.wun = null; RC.wat = ''; } }
  function raceRefresh(fresh){ try { raceWatch(); } catch(e) {} try {""")
# the trainer is known after the page has read the race: start the watch then too
rep(".then(o => { TM.owner = !!o; TM.ownerQ = !!o;", ".then(o => { TM.owner = !!o; TM.ownerQ = !!o; try { raceWatch(); } catch(e) {}")
rep("return { t, inr, n, N, all, done:inr && d.rdone && all ? Date.parse(fin[t] || d.rdone) - at : null }; }); }",
    "return { t, inr, n, N, all, est:!!(cur.est || {})[t], done:inr && d.rdone && all ? Date.parse(fin[t] || d.rdone) - at : null }; }); }")
rep("res:raceRows(RC.cur).map(r => ({ t:r.t, inr:r.inr, n:r.n, N:r.N, all:r.all, done:r.done }))",
    "res:raceRows(RC.cur).map(r => ({ t:r.t, inr:r.inr, n:r.n, N:r.N, all:r.all, done:r.done, est:!!r.est }))")
rep("<span class=\"race-left\">${raceMs(r.done)}</span>` : (r.inr ?",
    "<span class=\"race-left\">${raceMs(r.done)}</span>${r.est ? ' <span class=\"gm-muted race-est\">team clock</span>' : ''}` : (r.inr ?")

# ---------- C: the Lead line of the Team window ----------
rep("<span class=\"tm-c45\">${tmMachLabel(t, L.dev) ? tmMachChip(t, L.dev) : ''}</span></span>`",
    "<span class=\"tm-c45\">${ld && ld.uid ? `<span class=\"tm-accode\" title=\"The account this machine is signed in to\">#${tmAcctCode(ld.uid)}</span>` : ''}</span></span>`")

# ---------- Japanese ----------
ls = s.split('\n'); j = [i for i, l in enumerate(ls) if l.startswith('  const J = {')]; assert len(j) == 1; j = j[0]
J = json.loads(ls[j][len('  const J = '):-1])
NEW = {
 'Loading the team’s saved project…': 'チームの保存済みプロジェクトを読み込み中…',
 'Could not load the team’s project yet; trying again': 'チームのプロジェクトをまだ読み込めません。再試行します',
 'You are the lead now: the team’s saved project is loaded. Your own canvas is kept under Proposals.': 'リードになりました：チームの保存済みプロジェクトを読み込みました。ご自分のキャンバスは「提案」に残っています。',
 'team clock': 'チームの時計',
}
add = 0
for k, v in NEW.items():
    if k not in J: J[k] = v; add += 1
ls[j] = '  const J = ' + json.dumps(J, ensure_ascii=False) + ';'; s = '\n'.join(ls)
rep('>v689</span>', '>' + V + '</span>'); rep('<!-- build v689 -->', '<!-- build ' + V + ' -->')
open(dst, 'w', encoding='utf8').write(s); print('ok', len(s), 'J added', add)
