#!/usr/bin/env python3
"""v689 (Jacques, 30 Nov 2026 12:22 and 12:24 'go and yes'): the trainer's Team window as one list.
   Before: three sections to open (Leads, Accounts, Members). Now: a strip of counts and warnings, then one list of groups:
   Judges, Team 1 … Team 8, Not assigned. A closed group is one line (account mark, TA, lead, machines, last seen); an open
   group holds its lead line (Release / Hold), its account line (team or Judge) and one line per machine (colour or TA,
   Make lead, Forget). Groups are closed until opened; Open all · Close all and Find stay. Settings = team names and code.
   The controls and what they store are the same as before; 'Make lead' is the old 'Assign the lead…' list as a link per machine.
   New per-browser key usm-tm-grp2 (which groups are open). usage: p689.py v688.html v689.html [version]"""
import sys, json
src, dst = sys.argv[1:3]; V = sys.argv[3] if len(sys.argv) > 3 else 'v689'
s = open(src, encoding='utf8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, f'{c} != {n} :: {a[:100]}'; s = s.replace(a, b)
def cut(a, b, new):
    global s
    assert s.count(a) == 1, a[:80]; i = s.index(a); j = s.index(b, i); assert j > i; s = s[:i] + new + s[j:]

# groups are closed until opened (new key: the old one stored the closed groups)
rep("function tmGrpGet(){ if (!TM.gshut) { try { TM.gshut = JSON.parse(localStorage.getItem('usm-tm-grp') || '{}') || {}; } catch(e) { TM.gshut = {}; } } return TM.gshut; }",
    "function tmGrpGet(){ if (!TM.gshut) { try { TM.gshut = JSON.parse(localStorage.getItem('usm-tm-grp2') || '{}') || {}; } catch(e) { TM.gshut = {}; } } return TM.gshut; }")
rep("function tmGrpSet(t, shut){ const g = tmGrpGet(); if (shut) g[t] = 1; else delete g[t]; try { localStorage.setItem('usm-tm-grp', JSON.stringify(g)); } catch(e) {} }",
    "function tmGrpSet(t, shut){ const g = tmGrpGet(); if (!shut) g[t] = 1; else delete g[t]; try { localStorage.setItem('usm-tm-grp2', JSON.stringify(g)); } catch(e) {} }")
rep("function tmGrpShut(t){ return !!tmGrpGet()[t]; }", "function tmGrpShut(t){ return !tmGrpGet()[t]; }")
rep("const shut = b.dataset.tmGrpall === 'shut'; TEAMS.forEach(t => tmGrpSet(t, shut));",
    "const shut = b.dataset.tmGrpall === 'shut'; [...TEAMS, '_judges', '_none'].forEach(t => tmGrpSet(t, shut));")

# the window of the trainer: strip, tiles, one list, settings
rep("const trainer = TM.owner ? `${tmJudgesHtml()}<div class=\"wb-bh\" style=\"margin-top:8px\">Trainer · the teams’ Workbenches</div>",
    "const trainer = TM.owner ? `${tmStripHtml()}<div class=\"wb-bh\" style=\"margin-top:8px\">Trainer · the teams’ Workbenches</div>")
cut("<details class=\"wb-fws tm-leads\"${TM.lopen ? ' open' : ''}><summary>Leads · which machine holds each team’s project</summary>",
    "<details class=\"wb-fws tm-names\"${TM.nopen ? ' open' : ''}><summary>Name a team yourself</summary>",
    "${tmRosterHtml()}")
rep("<details class=\"wb-fws tm-names\"${TM.nopen ? ' open' : ''}><summary>Name a team yourself</summary>",
    "<details class=\"wb-fws tm-names\"${TM.nopen ? ' open' : ''}><summary>Settings · team names and trainer code</summary>")

ROSTER = r"""function tmStripHtml(){ const m = tmAcctMap(), ac = TM.accts || {}, lb = (TM.fallback || {})._albl || {}, jd = Object.keys(m).filter(i => m[i] === 'judge' && i !== TM.uid).sort((a, b) => tmAcctCode(a).localeCompare(tmAcctCode(b))); try { tmAcctNames(jd); } catch(e) {}
    const S = TEAMS.map(t => tmSeatsOf(t)), nm = S.reduce((a, x) => a + x.length, 0), nta = S.reduce((a, x) => a + x.filter(z => tmMachKind(z) === 'ta').length, 0), on = TEAMS.filter((t, i) => S[i].length), ld = TEAMS.filter(t => (TM.leads || {})[t] && TM.leads[t].dev), nol = on.filter(t => !ld.includes(t));
    return `<p class="tm-judges"><b>Judges</b> · ${jd.length ? jd.map(id => { const n = lb[id] || (TM.pn || {})[id] || ''; return `<span class="tm-jg">${n ? '<b>' + esc(n) + '</b> ' : ''}<b class="tm-accode">#${tmAcctCode(id)}</b> · ${ac[id] && ac[id].at ? '<span class="tm-when">' + tmWhen(ac[id].at) + '</span>' : '<span class="gm-muted">not opened yet</span>'}</span>`; }).join('<span class="tm-jgs"> ; </span>') : '<span class="gm-muted">none yet: choose Judge on the line of an account</span>'}</p><p class="tm-strip"><span><b>${on.length}</b> <span>of 8 teams have a machine</span></span><span><b>${nm}</b> <span>${nm === 1 ? 'machine' : 'machines'}</span></span><span><b>${nta}</b> <span>TA</span></span><span><b>${ld.length}</b> <span>${ld.length === 1 ? 'lead' : 'leads'}</span></span>${nol.length ? `<span class="tm-warn"><i class="nx">✗</i> <span>no lead:</span> ${nol.map(t => '<b>' + esc(tmName(t)) + '</b>').join(', ')}</span>` : (on.length ? '<span><i class="ck">✓</i> <span>every team with a machine has a lead</span></span>' : '')}</p>`; }
  function tmRosterHtml(){ const m = tmAcctMap(), cm = tmColMap(), ac = TM.accts || {}, lbs = (TM.fallback || {})._albl || {}, seen = {}; Object.values(TM.seats || {}).forEach(a => a.forEach(d => { if (d.uid) (seen[d.uid] = seen[d.uid] || []).push(d); }));
    const ids = [...new Set([...Object.keys(seen), ...Object.keys(ac), ...Object.keys(m)])].filter(i => i !== TM.uid).sort((a, b) => tmAcctCode(a).localeCompare(tmAcctCode(b))); tmAcctNames(ids);
    const ORD = ['gold', 'red', 'blue', 'orange', 'ta', ''], where = {}; TEAMS.forEach(t => tmSeatsOf(t).forEach(x => (where[x.dev] = where[x.dev] || []).push(t))); let fg = 0;
    const acct = (id) => { const nm = (TM.pn || {})[id], on = ac[id] ? (ac[id].team ? [ac[id].team] : []) : [...new Set((seen[id] || []).map(d => d.team))], at = ac[id] && ac[id].at ? new Date(ac[id].at) : null, hm = at && !isNaN(at) ? `<i class="tm-sep"> · </i><span class="tm-when">${tmWhen(ac[id].at)}</span>` : ''; const W = tmAcctWho(seen[id]), lb = lbs[id] || ''; return `<label class="tm-nm tm-ac tm-acr tm-racct"><span class="tm-rw" title="The same letters show in that account’s own Team box"><input class="tm-albl" type="text" maxlength="40" data-tm-albl="${esc(id)}" value="${esc(lb)}" placeholder="Label" aria-label="Label of account #${tmAcctCode(id)}">${m[id] === 'judge' ? `<span class="tm-acw tm-a2">${nm ? esc(nm) + ' · ' : ''}<b>Judge</b> · <span>sees every team’s project</span></span>` : `<span class="tm-acw tm-a2">${nm ? esc(nm) + ' · ' : ''}${W.html} · <span class="tm-acn">${W.n}</span> <span>${W.n === 1 ? 'machine' : 'machines'}</span></span>`}<i class="tm-sep"> · </i><span class="tm-rk tm-a3">account</span> <b class="tm-accode tm-a4">#${tmAcctCode(id)}</b><span class="tm-a5">${hm}</span></span><select data-tm-acct="${esc(id)}" aria-label="Team of account #${tmAcctCode(id)}"><option value="">Not assigned${on.length ? ' · chose ' + on.map(tmName).map(esc).join(', ') : ''}</option><option value="judge"${m[id] === 'judge' ? ' selected' : ''}>Judge</option>${TEAMS.map(t => `<option value="${t}"${m[id] === t ? ' selected' : ''}>${esc(tmName(t))}</option>`).join('')}</select></label>`; };
    const mach = (t, x, L, TW) => { const c = cm[x.dev] || x.col || ''; return `<label class="tm-nm tm-ac tm-rmach"><span class="tm-rw"><span class="tm-c1"><i class="tm-dot${COLS.includes(c) ? ' c-' + c : ''}"></i>${tmMachChip(t, x.dev)}${L && L.dev === x.dev ? ' <i class="tm-ldm">lead</i>' : ''}</span><i class="tm-sep"> · </i><b class="tm-c2">${esc(x.who || '—')}</b><i class="tm-sep"> · </i><span class="tm-c3">${esc(String(x.dev).slice(0, 4))}</span><span class="tm-c4">${x.uid ? `<i class="tm-sep"> · </i><span class="tm-accode" title="The account this machine is signed in to">#${tmAcctCode(x.uid)}</span>` : ''}</span><span class="tm-c5">${x.at ? `<i class="tm-sep"> · </i><span class="tm-when">${tmWhen(x.at)}</span>` : ''}${where[x.dev].length > 1 ? ` · <span class="tm-also"><span>also in</span> ${where[x.dev].filter(z => z !== t).map(z => esc(tmName(z))).join(', ')}</span>` : ''}</span></span><select data-tm-mcol="${esc(x.dev)}" data-t="${t}" aria-label="Colour of machine ${esc(String(x.dev).slice(0, 4))}"><option value="">${x.col && COLN[x.col] ? 'Own choice: ' + COLN[x.col] : 'Not chosen'}</option>${[...COLS, 'ta'].map(k => `<option value="${k}"${cm[x.dev] === k ? ' selected' : ''}>${COLN[k]}</option>`).join('')}</select>${TW[x.dev] ? `<button class="lnk tm-mg" type="button" data-tm-mg="${t}__${esc(x.dev)}" title="This machine has the same account and the same name as an older machine of this team. One click moves the colour and the lead to this machine and removes the old one from the list.">Same person · replace the old machine</button>` : ''}${L && L.dev === x.dev ? '' : `<button class="lnk tm-mk" type="button" data-tm-mklead="${t}__${esc(x.dev)}" title="Make this laptop the lead: the one writer of the team project">Make lead</button><button class="lnk tm-fg" type="button" data-tm-fg="${t}__${esc(x.dev)}" title="Remove this machine from the list. It comes back by itself the next time it opens the Navigator on this team.">Forget</button>`}</label>`; };
    const grp = (key, name, n, info, body) => `<details class="tm-grp" data-tm-grp="${key}"${tmGrpShut(key) ? '' : ' open'}><summary class="tm-colt"><b>${name}</b> · ${n}<span class="tm-grpi">${info}</span></summary>${body}</details>`;
    const jd = ids.filter(i => m[i] === 'judge'), none = ids.filter(i => !m[i] || (m[i] !== 'judge' && !TEAMS.includes(m[i])));
    const judges = grp('_judges', 'Judges', jd.length, '<span class="tm-gw">see every team’s project · join no team</span>', jd.length ? jd.map(acct).join('') : '<p class="gm-muted tm-rnone">None yet: choose Judge on the line of an account.</p>');
    const teams = TEAMS.map(t => { const S0 = tmSeatsOf(t), S = S0.slice().sort((a, b) => ORD.indexOf(tmMachKind(a)) - ORD.indexOf(tmMachKind(b)) || S0.indexOf(a) - S0.indexOf(b)); fg += tmForgettable(t).length; const L = (TM.leads || {})[t], TW = tmTwins(t), A = ids.filter(i => m[i] === t), tas = S.filter(x => tmMachKind(x) === 'ta' && x.who).map(x => x.who), ld = L && L.dev ? S.find(x => x.dev === L.dev) : null;
      const last = [...S.map(x => x.at), ...A.map(i => (ac[i] || {}).at)].filter(Boolean).sort().pop();
      const info = `<span class="tm-g4">${A.map(i => `<span class="tm-accode">#${tmAcctCode(i)}</span>`).join(' ')}</span><i class="tm-sep"> · </i><span class="tm-g5">${ld ? `<span>lead</span> <b>${esc(ld.who || String(ld.dev).slice(0, 4))}</b>` : (S.length ? '<i class="nx">✗</i> <span>no lead</span>' : '<span>no machine has joined</span>')}</span><span class="tm-g6">${tas.length ? `<i class="tm-sep"> · </i><span>TA</span> <b>${tas.map(esc).join(', ')}</b>` : ''}</span><span class="tm-g7">${last ? `<i class="tm-sep"> · </i><span class="tm-when">${tmWhen(last)}</span>` : ''}</span>`;
      const lead = `<div class="tm-nm tm-leadrow"><span>Lead</span>${!L ? '<span class="gm-muted tm-l2">not joined yet</span>' : L.dev ? `<span class="gm-muted tm-rw"><span class="tm-c2">${esc(L.who || '—')}</span><i class="tm-sep"> · </i><span class="tm-c3">${esc(String(L.dev).slice(0, 4))}</span><i class="tm-sep"> · </i><span class="tm-c45">${tmMachLabel(t, L.dev) ? tmMachChip(t, L.dev) : ''}</span></span>` : '<span class="gm-muted tm-l2">no lead · waiting for “Take the lead”</span>'}${L && L.dev ? `<button class="lnk" type="button" data-tm-release="${t}" title="Release this team’s lead: the next machine to press “Take the lead” holds the project (the spare laptop, or a lead whose laptop died)">${TM.relArm && TM.relArm.t === t && Date.now() < TM.relArm.until ? 'Click again to release' : 'Release'}</button>` : !L ? `<button class="lnk" type="button" data-tm-release="${t}" title="No machine becomes this team’s lead by joining: the lead is taken on purpose, with “Take the lead”">Hold</button>` : ''}</div>`;
      return grp(t, esc(tmName(t)), S.length, info, lead + A.map(acct).join('') + S.map(x => mach(t, x, L, TW)).join('') + (!S.length && !A.length ? '<p class="gm-muted tm-rnone">No account is on this team yet and no machine has joined.</p>' : '')); }).join('');
    const rest = grp('_none', 'Not assigned', none.length, '<span class="tm-gw">accounts with no team and no role</span>', none.length ? none.map(acct).join('') : '<p class="gm-muted tm-rnone">Every account that opened the Navigator has a team or a role.</p>');
    return `<div class="tm-roster tm-leads tm-accts tm-colsd"><p class="tm-grpall"><button class="lnk" type="button" data-tm-grpall="open">Open all</button> · <button class="lnk" type="button" data-tm-grpall="shut">Close all</button></p>${judges}${teams}${rest}${TEAMS.some(t => !(TM.leads || {})[t] || (TM.leads[t] && TM.leads[t].dev)) ? `<p><button class="btn" type="button" data-tm-holdall="1" title="Every team is left with no lead, including a team whose first laptop became the lead by joining. Each team then chooses: the lead member presses “Take the lead” on the machine that should hold the project. The projects stay in the shared storage.">Nobody is lead until chosen · all teams</button></p>` : `<p class="gm-muted"><i class="ck">✓</i> No team has a lead: each team chooses, with “Take the lead”.</p>`}${fg ? `<p style="margin:6px 0 0"><button class="lnk tm-fgall" type="button" data-tm-fgall="1" title="Machines with no name and no color, test sessions and windows that were closed. The lead of a team is never forgotten: release the lead first. A machine still in use comes back by itself.">${TM.fgArm ? `<b>Click again to forget ${fg} machine${fg === 1 ? '' : 's'}</b>` : `Forget the ${fg} machine${fg === 1 ? '' : 's'} with no name and no color`}</button></p>` : ''}<details class="tm-how"><summary>How this works</summary><p class="gm-muted">One list: the judges, the eight teams, and the accounts with no team. A team opens to its lead, its account and its machines.</p><p class="gm-muted">An account you assign is on that team in every browser, locked, with no code. Not assigned: the account chooses its team itself and can change it.</p><p class="gm-muted">Judge: the account sees every team’s project on all its machines, with no code, and joins no team.</p><p class="gm-muted">Each machine answers “What color are you?” in its own Team box. What you set here wins. TA: that machine follows its team read-only.</p><p class="gm-muted">A machine is named by its color, the number of its team and its number in that color, in the order the machines joined: Gold 8-1. The time is when it last opened the Navigator.</p><p class="gm-muted">The first machine to join a team is its lead and the only writer of the team project, unless you hold the team first: then the lead is taken on purpose, with “Take the lead”. You can assign the lead to any laptop that has joined the team, and a lead can hand over to a teammate from its own Team box. Members on their own laptops work in sandboxes and propose.</p></details></div>`; }
  document.addEventListener('click', e => { const b = e.target.closest && e.target.closest('[data-tm-mklead]'); if (!b || !TM.owner) return; e.preventDefault(); const p = String(b.getAttribute('data-tm-mklead')).split('__'); tmLeadAssign(p[0], p[1]); });
  function tmAcctsHtml(){"""
rep("function tmAcctsHtml(){", ROSTER)

# a choice list that is open is not thrown away by a redraw of the window (Jacques, 30 Nov 12:49: "I click it … and boop, it disappears")
rep("tmPopSync.t = setTimeout(() => { const pop = $('tmpop'); if (!pop) return;",
    "tmPopSync.t = setTimeout(() => { const pop = $('tmpop'); if (!pop) return; const s0 = document.activeElement; if (s0 && s0.tagName === 'SELECT' && s0.closest && s0.closest('#tmpop') && !tmPopSync.go) { TM.popHold = true; clearTimeout(TM.popHoldT); TM.popHoldT = setTimeout(tmPopRelease, 20000); return; } tmPopSync.go = false;")
rep("function tmBoxRefresh(){",
    "function tmPopRelease(){ clearTimeout(TM.popHoldT); if (!TM.popHold) return; TM.popHold = false; try { const x = document.activeElement; if (x && x.tagName === 'SELECT' && x.closest('#tmpop')) x.blur(); } catch(e) {} tmPopSync.go = true; tmPopSync(); }\n  document.addEventListener('change', e => { const t = e.target; if (t && t.tagName === 'SELECT' && t.closest && t.closest('#tmpop')) setTimeout(() => { try { t.blur(); } catch(z) {} TM.popHold = true; tmPopRelease(); }, 0); });\n  document.addEventListener('focusout', e => { const t = e.target; if (TM.popHold && t && t.tagName === 'SELECT' && t.closest && t.closest('#tmpop')) setTimeout(tmPopRelease, 60); });\n  function tmBoxRefresh(){")
# Find works on the one list
cut("    sec('details.tm-leads', (d, add) =>", "    const c = $('tm-find-n');",
    "    pop.querySelectorAll('.tm-roster details.tm-grp').forEach(g => { const hd = g.querySelector('summary'), gt = ((hd && hd.querySelector('b')) || g).textContent.toLowerCase(); let gn = 0; g.querySelectorAll('.tm-ac, .tm-leadrow').forEach(c => { const ok = !on || hit(gt + ' ' + txt(c)); c.hidden = !ok; if (ok) gn++; if (on && ok) n++; }); g.hidden = on && !gn; const want = on ? gn > 0 : !tmGrpShut(g.dataset.tmGrp); if (g.open !== want) g.open = want; });\n")

CSS = "/* v687: the judges, at the top of the trainer's Team window: plain text, no box */\n"
assert s.count(CSS) == 1
s = s.replace(CSS, """/* v689: the trainer's Team window as one list */
:root .tm-strip{display:flex;flex-wrap:wrap;gap:4px 18px;align-items:baseline;margin:2px 0 8px;font:400 13px/1.5 var(--f-body);color:var(--ink)}:root .tm-strip b{font-weight:700}:root .tm-strip>span>b:first-child{font-size:15px}
:root .tmpop .tm-roster{margin:10px 0 0;border-top:2px solid var(--ink)}:root .tmpop .tm-roster>.tm-grpall{margin:6px 0 2px;text-align:right}
:root .tmpop .tm-roster details.tm-grp{border-bottom:1px solid var(--line)}
:root .tmpop .tm-roster .tm-colt{margin:0;padding:8px 2px;border-radius:0;background:transparent;font:600 14px var(--f-body)}
:root .tmpop .tm-roster .tm-grpi{font-size:12.5px;color:var(--muted)}:root .tmpop .tm-roster .tm-grpi b{color:var(--ink)}
:root .tmpop .tm-roster details.tm-grp>:not(summary){margin-left:16px}
:root .tmpop .tm-roster details.tm-grp[open]{padding-bottom:8px}
:root .tmpop .tm-roster .tm-rk{color:var(--muted);font-weight:400}
:root .tmpop .tm-roster .tm-rnone{margin:4px 0 0;font-size:12.5px}
:root .tmpop .tm-roster .tm-leadrow{grid-template-columns:4em minmax(0,1fr) auto}
:root .tmpop.tm-wide .tm-roster .tm-leadrow{grid-template-columns:4em minmax(0,1fr) auto}
:root .tmpop:has(.tm-roster){width:min(1120px,94vw)}
:root body .tm-ml.tm-chip{display:inline;padding:0;border-radius:0;background:transparent;line-height:inherit;font-weight:700}
:root body .tm-ml.tm-chip.c-gold{background:transparent;color:#FFC000}:root body .tm-ml.tm-chip.c-red{background:transparent;color:#C00000}:root body .tm-ml.tm-chip.c-blue{background:transparent;color:#0000FF}:root body .tm-ml.tm-chip.c-orange{background:transparent;color:#FF9900}
:root body .tm-ldm{background:transparent;color:var(--ink);padding:0;border-radius:0;margin-left:6px}
:root body .tm-acta{background:transparent;padding:0;border-radius:0;font:700 12px var(--f-body);color:var(--ink)}
:root .tmpop .tm-roster .tm-sep{position:absolute;font-size:0;width:0;height:0;overflow:hidden}
:root .tmpop .tm-roster .tm-rw{display:contents}
:root .tmpop .tm-roster :is(.tm-rmach,.tm-racct,.tm-leadrow){display:grid;grid-template-columns:8.6em minmax(7em,1fr) 4.4em 5.4em;column-gap:12px;row-gap:3px;align-items:center;margin:5px 0 0;flex-wrap:nowrap}
:root .tmpop.tm-wide .tm-roster :is(.tm-rmach,.tm-racct,.tm-leadrow){grid-template-columns:8.6em minmax(9em,1fr) 5.6em 5.4em 8.4em 190px 5.6em 3.6em}
:root .tmpop .tm-roster :is(.tm-c1,.tm-c2,.tm-c3,.tm-c4,.tm-c5,.tm-a2,.tm-a3,.tm-a4,.tm-a5){min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;text-align:left;font-family:var(--f-body);font-size:13px}
:root .tmpop .tm-roster .tm-c1{grid-column:1}:root .tmpop .tm-roster .tm-c2{grid-column:2;font-weight:600;color:var(--ink)}:root .tmpop .tm-roster .tm-c3{grid-column:3;font-family:var(--f-mono,monospace);font-size:12px}:root .tmpop .tm-roster .tm-c4{grid-column:4}
:root .tmpop .tm-roster .tm-c5{grid-column:1 / 3;grid-row:2}:root .tmpop .tm-roster .tm-rmach select{grid-column:3 / 5;grid-row:2;width:100%;min-width:0;margin:0}
:root .tmpop .tm-roster .tm-rmach .tm-mk{grid-column:1 / 3;grid-row:3;white-space:nowrap;text-align:left;justify-self:start}:root .tmpop .tm-roster .tm-rmach .tm-fg{grid-column:3 / 5;grid-row:3;text-align:right;justify-self:end}
:root .tmpop .tm-roster .tm-rmach .tm-mg{grid-column:1 / -1;grid-row:4;justify-self:start}:root .tmpop .tm-roster .tm-rl{display:none}
:root .tmpop.tm-wide .tm-roster .tm-c5{grid-column:5;grid-row:1}:root .tmpop.tm-wide .tm-roster .tm-rmach select{grid-column:6;grid-row:1}
:root .tmpop.tm-wide .tm-roster .tm-rmach .tm-mk{grid-column:7;grid-row:1}:root .tmpop.tm-wide .tm-roster .tm-rmach .tm-fg{grid-column:8;grid-row:1}:root .tmpop.tm-wide .tm-roster .tm-rmach .tm-mg{grid-row:2}
:root .tmpop .tm-roster .tm-racct .tm-albl{grid-column:1;width:100%;margin:0;box-sizing:border-box}:root .tmpop .tm-roster .tm-a2{grid-column:2 / 5;display:block;margin:0;opacity:1}
:root .tmpop .tm-roster .tm-a3{display:none}:root .tmpop .tm-roster .tm-a4{grid-column:1;grid-row:2}:root .tmpop .tm-roster .tm-a5{grid-column:2;grid-row:2}
:root .tmpop .tm-roster .tm-racct select{grid-column:3 / 5;grid-row:2;width:100%;min-width:0;margin:0}
:root .tmpop.tm-wide .tm-roster .tm-a2{grid-column:2}:root .tmpop.tm-wide .tm-roster .tm-a3{display:block;grid-column:3;grid-row:1;color:var(--muted);font-size:12px}:root .tmpop.tm-wide .tm-roster .tm-a4{grid-column:4;grid-row:1}:root .tmpop.tm-wide .tm-roster .tm-a5{grid-column:5;grid-row:1}
:root .tmpop.tm-wide .tm-roster .tm-racct select{grid-column:6;grid-row:1}
:root .tmpop .tm-roster .tm-leadrow>span:first-child{grid-column:1;font-weight:600}:root .tmpop .tm-roster .tm-leadrow .tm-l2{grid-column:2 / 4}:root .tmpop .tm-roster .tm-leadrow .tm-c45{grid-column:4 / -1;grid-row:1;min-width:0;white-space:nowrap}
:root .tmpop .tm-roster .tm-leadrow>.lnk{grid-column:1 / -1;grid-row:2;justify-self:start}
:root .tmpop.tm-wide .tm-roster .tm-leadrow .tm-c45{grid-column:4 / 6}:root .tmpop.tm-wide .tm-roster .tm-leadrow>.lnk{grid-column:7 / 9;grid-row:1}
:root .tmpop .tm-roster details.tm-grp>summary.tm-colt{display:grid;grid-template-columns:14px minmax(6em,9.2em) 2.6em 5.4em minmax(0,1fr);column-gap:10px;align-items:baseline}
:root .tmpop.tm-wide .tm-roster details.tm-grp>summary.tm-colt{grid-template-columns:14px 9.2em 2.6em 5.4em minmax(9em,1fr) minmax(0,14em) 8.4em}
:root .tmpop .tm-roster .tm-grpi{display:contents}
:root .tmpop .tm-roster :is(.tm-g4,.tm-g5,.tm-g6,.tm-g7,.tm-gw){font-weight:400;font-size:12.5px;color:var(--muted);min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;text-align:left}
:root .tmpop .tm-roster :is(.tm-g4,.tm-g5,.tm-g6,.tm-g7) b{color:var(--ink)}
:root .tmpop .tm-roster .tm-g4{grid-column:4}:root .tmpop .tm-roster .tm-g5{grid-column:5}:root .tmpop .tm-roster .tm-g6{grid-column:2 / 5;grid-row:2}:root .tmpop .tm-roster .tm-g7{grid-column:5;grid-row:2}:root .tmpop .tm-roster .tm-gw{grid-column:4 / -1}
:root .tmpop .tm-roster :is(.tm-g6,.tm-g7):empty{display:none}
:root .tmpop.tm-wide .tm-roster .tm-g6{grid-column:6;grid-row:1}:root .tmpop.tm-wide .tm-roster .tm-g7{grid-column:7;grid-row:1}
:root .tmpop.tm-wide .tm-roster .tm-racct{flex-wrap:nowrap}:root .tmpop.tm-wide .tm-roster .tm-racct>span{flex:1 1 auto}:root .tmpop.tm-wide .tm-roster .tm-racct select{flex:0 0 190px}
""" + CSS)

ls = s.split('\n'); j = [i for i, l in enumerate(ls) if l.startswith('  const J = {')]; assert len(j) == 1; j = j[0]
J = json.loads(ls[j][len('  const J = '):-1])
NEW = {
 'none yet: choose Judge on the line of an account': 'まだいません：アカウントの行で「審査員」を選びます',
 'None yet: choose Judge on the line of an account.': 'まだいません：アカウントの行で「審査員」を選びます。',
 'of 8 teams have a machine': '/ 8 チームにマシンあり',
 'machine': '台', 'leads': 'リード', 'no lead:': 'リードなし：', 'no lead': 'リードなし',
 'every team with a machine has a lead': 'マシンのある全チームにリードがいます',
 'see every team’s project · join no team': '全チームのプロジェクトを表示 · チームには参加しません',
 'no machine has joined': 'マシンの参加なし',
 'Lead': 'リード', 'account': 'アカウント', 'Make lead': 'リードにする',
 'Make this laptop the lead: the one writer of the team project': 'このラップトップをリードにします：チームのプロジェクトを書き込む唯一のマシン',
 'No account is on this team yet and no machine has joined.': 'このチームにはまだアカウントがなく、マシンも参加していません。',
 'accounts with no team and no role': 'チームも役割もないアカウント',
 'Every account that opened the Navigator has a team or a role.': 'ナビゲーターを開いたすべてのアカウントにチームまたは役割があります。',
 'One list: the judges, the eight teams, and the accounts with no team. A team opens to its lead, its account and its machines.': '一つのリスト：審査員、8チーム、チームのないアカウント。チームを開くと、リード、アカウント、マシンが表示されます。',
 'Settings · team names and trainer code': '設定 · チーム名とトレーナーコード',
}
J.pop('Counts toward Most Valuable Player; Day 4 peer scores decide the Championship.', None)
add = 0
for k, v in NEW.items():
    if k not in J: J[k] = v; add += 1
ls[j] = '  const J = ' + json.dumps(J, ensure_ascii=False) + ';'; s = '\n'.join(ls)
rep('>v688</span>', '>' + V + '</span>'); rep('<!-- build v688 -->', '<!-- build ' + V + ' -->')
open(dst, 'w', encoding='utf8').write(s); print('ok', len(s), 'J added', add)
