#!/usr/bin/env python3
"""v677 (Jacques, 27 Nov 2026): the trainer's Team window says who is behind each account and each machine, and each team's members can be folded.
   - Accounts: under each code, the people named on that account's machines (TA first) and its number of machines; a label the trainer types (kept in wb/_names, field _albl)
   - Members: each machine shows the code of the account it is signed in to; each team is a group that opens and closes (remembered in this browser), with "Open all" / "Close all"; the band of a team says its TA and its lead
   usage: p677.py v676.html v677.html"""
import sys, json
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, f'{c} != {n} :: {a[:90]}'; s = s.replace(a, b)

# ---- Accounts: who is behind the code, and a label -----------------------------------
rep("  function tmAcctsHtml(){ const m = tmAcctMap(), seen = {};",
    "  /* v677 (Jacques, 27 Nov 2026: 'more identifying information on the accounts and those unique codes'): a label the trainer types for an account, kept with the team names */\n"
    "  function tmAcctLblSet(uid, v){ if (!TM.owner || !BDB || !uid) return; const o = Object.assign({}, TM.fallback || {}), L = Object.assign({}, o._albl || {}); v = String(v || '').trim().slice(0, 40); if (v) L[uid] = v; else delete L[uid]; o._albl = L; TM.fallback = o; BDB.doc('wb/_names').set(o).catch(() => tmStatus('Could not save the account’s label')); tmBoxRefresh(); }\n"
    "  function tmAcctWho(list){ const cm = tmColMap(), S = (list || []).slice(), isTA = (d) => (cm[d.dev] || d.col) === 'ta', nm = [...new Map(S.filter(d => d.who).sort((a, b) => (isTA(b) ? 1 : 0) - (isTA(a) ? 1 : 0)).map(d => [d.who, isTA(d)])).entries()]; const un = S.filter(d => !d.who).length;\n"
    "    return { n:S.length, html:(nm.length ? nm.slice(0, 4).map(([w, ta]) => `<b>${esc(w)}</b>${ta ? ' <span class=\"tm-acta\">TA</span>' : ''}`).join(' · ') + (nm.length > 4 ? ` <span>and</span> ${nm.length - 4} <span>more</span>` : '') : '<span class=\"gm-muted\">No name typed yet</span>') }; }\n"
    "  function tmAcctsHtml(){ const m = tmAcctMap(), seen = {};")
rep("return `<label class=\"tm-nm tm-ac\"><span title=\"The same letters show in that account’s own Team box\">${nm ? esc(nm) + ' · ' : ''}#${tmAcctCode(id)}${hm}</span><select data-tm-acct=",
    "const W = tmAcctWho(seen[id]), lb = ((TM.fallback || {})._albl || {})[id] || ''; return `<label class=\"tm-nm tm-ac tm-acr\"><span title=\"The same letters show in that account’s own Team box\"><input class=\"tm-albl\" type=\"text\" maxlength=\"40\" data-tm-albl=\"${esc(id)}\" value=\"${esc(lb)}\" placeholder=\"Label\" aria-label=\"Label of account #${tmAcctCode(id)}\"> ${nm ? esc(nm) + ' · ' : ''}<b class=\"tm-accode\">#${tmAcctCode(id)}</b>${hm}<span class=\"tm-acw\">${W.html} · <span class=\"tm-acn\">${W.n}</span> <span>${W.n === 1 ? 'machine' : 'machines'}</span></span></span><select data-tm-acct=")

# ---- Members: the account code on each machine; each team a group that folds ---------
rep("return `<div class=\"tm-colt\"><b>${esc(tmName(t))}</b> · ${S.length}</div>` + S.map(x => {",
    "const tas = S.filter(x => tmMachKind(x) === 'ta' && x.who).map(x => x.who), ld = L && L.dev ? S.find(x => x.dev === L.dev) : null, shut = tmGrpShut(t); return `<details class=\"tm-grp\" data-tm-grp=\"${t}\"${shut ? '' : ' open'}><summary class=\"tm-colt\"><b>${esc(tmName(t))}</b> · ${S.length}<span class=\"tm-grpi\">${tas.length ? `<span>TA</span> <b>${tas.map(esc).join(', ')}</b> · ` : ''}${ld ? `<span>lead</span> <b>${esc(ld.who || String(ld.dev).slice(0, 4))}</b>` : '<span>no lead</span>'}</span></summary>` + S.map(x => {")
rep("${esc(String(x.dev).slice(0, 4))}${L && L.dev === x.dev ? ' · <i>lead</i>' : ''}${x.at ?", "${esc(String(x.dev).slice(0, 4))}${x.uid ? ` · <span class=\"tm-accode\" title=\"The account this machine is signed in to\">#${tmAcctCode(x.uid)}</span>` : ''}${L && L.dev === x.dev ? ' · <i>lead</i>' : ''}${x.at ?")
rep("\">Forget</button>`}</label>`; }).join(''); }).join('');\n    return `<details class=\"wb-fws tm-colsd\"${TM.copen ? ' open' : ''}><summary>Members · the color of each machine</summary>${n ? rows :",
    "\">Forget</button>`}</label>`; }).join('') + '</details>'; }).join('');\n    return `<details class=\"wb-fws tm-colsd\"${TM.copen ? ' open' : ''}><summary>Members · the color of each machine</summary>${n ? '<p class=\"tm-grpall\"><button class=\"lnk\" type=\"button\" data-tm-grpall=\"open\">Open all</button> · <button class=\"lnk\" type=\"button\" data-tm-grpall=\"shut\">Close all</button></p>' + rows :")
rep("  function tmColsHtml(){ const m = tmColMap();",
    "  /* v677 (Jacques, 27 Nov 2026: 'open and close different member groups'): which teams are folded, remembered in this browser */\n"
    "  function tmGrpGet(){ if (!TM.gshut) { try { TM.gshut = JSON.parse(localStorage.getItem('usm-tm-grp') || '{}') || {}; } catch(e) { TM.gshut = {}; } } return TM.gshut; }\n"
    "  function tmGrpShut(t){ return !!tmGrpGet()[t]; }\n"
    "  function tmGrpSet(t, shut){ const g = tmGrpGet(); if (shut) g[t] = 1; else delete g[t]; try { localStorage.setItem('usm-tm-grp', JSON.stringify(g)); } catch(e) {} }\n"
    "  function tmColsHtml(){ const m = tmColMap();")
# events
rep("document.addEventListener('toggle', e => { if (e.target && e.target.classList && e.target.classList.contains('tm-leads')) TM.lopen = e.target.open;",
    "document.addEventListener('toggle', e => { if (e.target && e.target.dataset && e.target.dataset.tmGrp) tmGrpSet(e.target.dataset.tmGrp, !e.target.open); if (e.target && e.target.classList && e.target.classList.contains('tm-leads')) TM.lopen = e.target.open;")
rep("  document.addEventListener('toggle', e => { if (e.target && e.target.dataset && e.target.dataset.tmGrp)",
    "  document.addEventListener('click', e => { const b = e.target && e.target.closest && e.target.closest('[data-tm-grpall]'); if (!b) return; const shut = b.dataset.tmGrpall === 'shut'; TEAMS.forEach(t => tmGrpSet(t, shut)); document.querySelectorAll('details[data-tm-grp]').forEach(d => { d.open = !shut; }); });\n"
    "  document.addEventListener('change', e => { const a = e.target && e.target.dataset && e.target.dataset.tmAlbl; if (a) tmAcctLblSet(a, e.target.value); });\n"
    "  document.addEventListener('click', e => { if (e.target && e.target.classList && e.target.classList.contains('tm-albl')) e.preventDefault(); }, true);\n"
    "  document.addEventListener('toggle', e => { if (e.target && e.target.dataset && e.target.dataset.tmGrp)")

# ---- style ------------------------------------------------------------------------------
END = '.gi .gl .gly{width:11px;height:11px;margin-right:6px;vertical-align:-1px}\n'
rep(END, END + """/* v677: who is behind an account; team groups that fold */
.tm-albl{width:112px;font:600 13px var(--f-body);padding:3px 7px;border:0;border-radius:6px;background:var(--bt);color:var(--ink);outline:0;margin-right:4px}
.tm-albl::placeholder{font-weight:400;opacity:.6}
.tm-accode{font-family:var(--f-mono);font-weight:600}
.tm-acw{display:block;font-size:12.5px;margin-top:3px;opacity:.92}
.tm-acta{font:600 10.5px var(--f-body);padding:1px 5px;border-radius:4px;background:var(--bt)}
.tm-acr{align-items:flex-start}
details.tm-grp{margin:0}
details.tm-grp > summary.tm-colt{cursor:pointer;list-style:none;display:flex;flex-wrap:wrap;align-items:baseline;gap:0 6px}
details.tm-grp > summary.tm-colt::-webkit-details-marker{display:none}
details.tm-grp > summary.tm-colt::before{content:'▸';display:inline-block;width:14px}
details.tm-grp[open] > summary.tm-colt::before{content:'▾'}
.tm-grpi{margin-left:auto;font-weight:400;font-size:12.5px}
.tm-grpall{margin:6px 0 0;font-size:12.5px}
/* v677 (Jacques, 27 Nov: 'just do a slight underline and not a left triangle. It's just more information'): How this works is a quiet underlined line, not a section */
:root .tmpop details.tm-how > summary{list-style:none;display:inline-block;font-weight:400;text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:3px}
:root .tmpop details.tm-how > summary::-webkit-details-marker{display:none}
:root .tmpop details.tm-how > summary::before,:root .tmpop details.tm-how > summary::after{content:none !important;display:none !important}
""")

# ---- Japanese -----------------------------------------------------------------------------
ls = s.split('\n'); jl = [n for n, l in enumerate(ls) if l.startswith('  const J = {')][0]; J = json.loads(ls[jl][len('  const J = '):-1])
NEW = {'Label': 'ラベル', 'No name typed yet': 'まだ名前が入力されていません', 'machine': '台', 'machines': '台', 'and': 'ほか', 'more': '名',
       'Open all': 'すべて開く', 'Close all': 'すべて閉じる', 'no lead': 'リードなし', 'lead': 'リード',
       'The account this machine is signed in to': 'このマシンがサインインしているアカウント', 'Could not save the account’s label': 'アカウントのラベルを保存できませんでした'}
for k, v in NEW.items():
    if k in J: print('exists', k, '=>', J[k]); continue
    J[k] = v
ls[jl] = '  const J = ' + json.dumps(J, ensure_ascii=False) + ';'; s = '\n'.join(ls)

# --- v677b (Jacques, 27 Nov 2026: 'I had to click forget to change the TA designation'): the trainer's list ends a TA view however it began
rep("if (c && COLN[c]) m[dev] = c; else delete m[dev];",
    "if (c && COLN[c]) m[dev] = c; else delete m[dev]; { const off = Object.assign({}, o._taoff || {}); if (c === 'ta') delete off[dev]; else off[dev] = Date.now(); o._taoff = off; }")
rep("if (b.hasAttribute('data-tm-fg')) { BDB.doc('seat/' + b.getAttribute('data-tm-fg')).delete()",
    "if (b.hasAttribute('data-tm-fg')) { try { const fd = String(b.getAttribute('data-tm-fg')).split('__')[1] || ''; const o = Object.assign({}, TM.fallback || {}), m = Object.assign({}, o._col || {}), ta = Object.assign({}, o._tat || {}), off = Object.assign({}, o._taoff || {}); if (fd && (m[fd] === 'ta' || ta[fd])) { delete m[fd]; delete ta[fd]; off[fd] = Date.now(); o._col = m; o._tat = ta; o._taoff = off; TM.fallback = o; BDB.doc('wb/_names').set(o).catch(() => {}); } } catch(e) {} BDB.doc('seat/' + b.getAttribute('data-tm-fg')).delete()")
rep("let by = ''; try { by = localStorage.getItem('usm-ta-by') || ''; } catch(e) {} TM.taBusy = true; try {",
    "let by = ''; try { by = localStorage.getItem('usm-ta-by') || ''; } catch(e) {} TM.taBusy = true; try {\n"
    "      /* v677: a TA view the laptop switched on itself (trainer code) also answers to the trainer's list */\n"
    "      const own = () => { try { localStorage.setItem('usm-ta-by', 'trainer'); localStorage.setItem('usm-ta-prev', tmTA()); } catch(e) {} by = 'trainer'; };\n"
    "      if (want && tmTA() && by !== 'trainer') own();\n"
    "      if (!want) { const offAt = +(((TM.fallback || {})._taoff || {})[DEV]) || 0; let seen = 0; try { seen = +localStorage.getItem('usm-ta-offseen') || 0; } catch(e) {} if (offAt > seen) { try { localStorage.setItem('usm-ta-offseen', String(offAt)); } catch(e) {} if (tmTA() && by !== 'trainer') own(); } }")

# --- v677c (Jacques, 27 Nov 2026: 'When I click release on TA5, it doesn't seem to do anything'): the second click was lost each time the window refreshed (a machine pinging is enough); the armed state now lives outside the button, for 6 s
rep("""<button class="lnk" type="button" data-tm-release="${t}" title="Release this team’s lead: the next machine to press “Take the lead” holds the project (the spare laptop, or a lead whose laptop died)">Release</button>""",
    """<button class="lnk" type="button" data-tm-release="${t}" title="Release this team’s lead: the next machine to press “Take the lead” holds the project (the spare laptop, or a lead whose laptop died)">${TM.relArm && TM.relArm.t === t && Date.now() < TM.relArm.until ? 'Click again to release' : 'Release'}</button>""")
rep("if (rl.dataset.confirm === '1') { rl.dataset.confirm = ''; tmLeadRelease(rl.dataset.tmRelease); } else { rl.dataset.confirm = '1'; rl.textContent = 'Click again to release'; setTimeout(() => { if (rl.isConnected) { rl.dataset.confirm = ''; rl.textContent = 'Release'; } }, 3500); } return; }",
    "const rt = rl.dataset.tmRelease; if (TM.relArm && TM.relArm.t === rt && Date.now() < TM.relArm.until) { TM.relArm = null; tmLeadRelease(rt); tmBoxRefresh(); } else { const u = Date.now() + 6000; TM.relArm = { t:rt, until:u }; rl.textContent = 'Click again to release'; setTimeout(() => { if (TM.relArm && TM.relArm.until === u) { TM.relArm = null; tmBoxRefresh(); } }, 6100); } return; }")

# --- v677d: the Find box works through the team groups (a group with a match opens for the search and shows only its matching machines; a group with none is hidden; the folded state the trainer chose comes back when the box is emptied)
rep("[...d.children].forEach(c => { if (c.classList.contains('tm-colt')) { close(); head = c; ht = (c.querySelector('b') || c).textContent.toLowerCase(); any = 0; } else if (c.classList.contains('tm-ac')) { const ok = !on || hit(ht + ' ' + txt(c)); c.hidden = !ok; if (ok) any++; if (on && ok) add(1); } }); close(); });",
    "d.querySelectorAll('details.tm-grp').forEach(g => { const hd = g.querySelector('summary'), gt = ((hd && hd.querySelector('b')) || g).textContent.toLowerCase(); let gn = 0; g.querySelectorAll('.tm-ac').forEach(c => { const ok = !on || hit(gt + ' ' + txt(c)); c.hidden = !ok; if (ok) gn++; if (on && ok) add(1); }); g.hidden = on && !gn; const want = on ? gn > 0 : !tmGrpShut(g.dataset.tmGrp); if (g.open !== want) g.open = want; }); });")
rep("if (e.target && e.target.dataset && e.target.dataset.tmGrp) tmGrpSet(e.target.dataset.tmGrp, !e.target.open);",
    "if (e.target && e.target.dataset && e.target.dataset.tmGrp && !String(TM.find || '').trim()) tmGrpSet(e.target.dataset.tmGrp, !e.target.open);")
rep('<!-- build v676 -->', '<!-- build v677 -->')
open(dst, 'w', encoding='utf8').write(s); print('ok', len(s))
