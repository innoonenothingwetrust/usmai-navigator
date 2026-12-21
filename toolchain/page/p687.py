#!/usr/bin/env python3
"""v687 (Jacques, 30 Nov 2026 08:32, 'go'): 'I need to see him at the top' (the Professor, who judges and is on no team).
   1. Accounts list of the trainer: one more choice per account, Judge. A judge account sees every team's project (Judge view)
      on all its machines with no trainer code, and joins no team.
   2. Top of the trainer's Team window: a line 'Judges' with each judge account: label or name, account mark, last opened.
   Stored: the value 'judge' in the existing map wb/_names._acct (uid -> team). No new document, path or field.
   usage: p687.py v686.html v687.html [version]"""
import sys, json
src, dst = sys.argv[1:3]; V = sys.argv[3] if len(sys.argv) > 3 else 'v687'
s = open(src, encoding='utf8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, f'{c} != {n} :: {a[:100]}'; s = s.replace(a, b)

# the account is a judge (set by the trainer); hoisted function, safe before TM is filled
rep("const tmJudge = () => { if (TM.owner) return true; try {",
    "function tmAcctJudge(){ try { return !!(TM.uid && !TM.owner && (((TM.fallback || {})._acct) || {})[TM.uid] === 'judge'); } catch(e) { return false; } }\n"
    "  const tmJudge = () => { if (TM.owner) return true; if (tmAcctJudge()) return true; try {")
# the trainer may store 'judge' for an account
rep("if (t && TEAMS.includes(t)) m[uid] = t; else delete m[uid]; o._acct = m;",
    "if (t && (TEAMS.includes(t) || t === 'judge')) m[uid] = t; else delete m[uid]; o._acct = m;")
# on the judge's machine: leave any team, redraw; and redraw again when the trainer takes the setting away
rep("function tmAcctApply(){ if (TM.owner || !TM.uid) return; const t = tmAcctMine(); if (!t) return;",
    "function tmAcctApply(){ if (TM.owner || !TM.uid) return; const jg = tmAcctJudge(); if (jg !== !!TM.wasJ) { TM.wasJ = jg; if (jg) { if (bTeam && !tmTA()) { TM.force = true; try { teamSet(''); } finally { TM.force = false; } } tmSay('This account is a judge: set by the trainer'); } try { tmHud(); } catch(e) {} if (state.mode === 'build') try { renderBuild(); } catch(e) {} } if (jg) return; const t = tmAcctMine(); if (!t) return;")
# a judge account never joins a team
rep("if (!TM.force && !TM.owner && tmAcctMine() && t !== tmAcctMine()) return;",
    "if (!TM.owner && t && tmAcctJudge()) return; if (!TM.force && !TM.owner && tmAcctMine() && t !== tmAcctMine()) return;")
# the Team button of a judge
rep("else { t = 'Choose your team'; c = 'warn'; }",
    "else if (tmAcctJudge()) { t = 'Judge · all teams'; c = ''; }\n    else { t = 'Choose your team'; c = 'warn'; }")
# the judge's status line: no 'Step 1: choose your team'
rep("if (!bTeam) return TM.owner ? 'Your own Workbench, in this browser' : 'Step 1: choose your team;",
    "if (!bTeam && !TM.owner && tmAcctJudge()) return 'Judge: you see every team’s project and join no team'; if (!bTeam) return TM.owner ? 'Your own Workbench, in this browser' : 'Step 1: choose your team;")
# the judge's own Team window: no team to choose, no Turn off
rep("<select id=\"wb-team\"${tmTA() ? ' disabled title=",
    "<select id=\"wb-team\"${!TM.owner && tmAcctJudge() ? ' disabled title=\"Judge: set by the trainer; this account never joins a team\"' : tmTA() ? ' disabled title=")
rep("<span class=\"gm-muted\">Judge view on: the boards of every team show here.</span><button class=\"lnk\" type=\"button\" data-tm-judge=\"off\">Turn off</button>",
    "<span class=\"gm-muted\">Judge view on: the boards of every team show here.</span>${tmAcctJudge() ? '<span class=\"gm-muted\">Set by the trainer</span>' : '<button class=\"lnk\" type=\"button\" data-tm-judge=\"off\">Turn off</button>'}")
# the trainer's Accounts list: the choice Judge, judges first, and what a judge row says
rep("<option value=\"\">Not assigned${on.length ? ' · chose ' + on.map(tmName).map(esc).join(', ') : ''}</option>",
    "<option value=\"\">Not assigned${on.length ? ' · chose ' + on.map(tmName).map(esc).join(', ') : ''}</option><option value=\"judge\"${m[id] === 'judge' ? ' selected' : ''}>Judge</option>")
rep(".sort((a, b) => (m[a] || 'Z').localeCompare(m[b] || 'Z') || tmAcctCode(a).localeCompare(tmAcctCode(b))); tmAcctNames(ids);",
    ".sort((a, b) => (m[a] === 'judge' ? '0' : m[a] || 'Z').localeCompare(m[b] === 'judge' ? '0' : m[b] || 'Z') || tmAcctCode(a).localeCompare(tmAcctCode(b))); tmAcctNames(ids);")
rep("<span class=\"tm-acw\">${W.html} · <span class=\"tm-acn\">${W.n}</span> <span>${W.n === 1 ? 'machine' : 'machines'}</span></span>",
    "${m[id] === 'judge' ? '<span class=\"tm-acw\"><b>Judge</b> · <span>sees every team’s project</span></span>' : `<span class=\"tm-acw\">${W.html} · <span class=\"tm-acn\">${W.n}</span> <span>${W.n === 1 ? 'machine' : 'machines'}</span></span>`}")
rep("Not assigned: the account chooses its team itself and can change it.</p>",
    "Not assigned: the account chooses its team itself and can change it.</p><p class=\"gm-muted\" style=\"margin:6px 0 0;font-size:12px\">Judge: the account sees every team’s project on all its machines, with no code, and joins no team.</p>")
# the line Judges at the top of the trainer's Team window
rep("function tmAcctsHtml(){",
    "function tmJudgesHtml(){ const m = tmAcctMap(), ac = TM.accts || {}, lb = (TM.fallback || {})._albl || {}, ids = Object.keys(m).filter(i => m[i] === 'judge' && i !== TM.uid).sort((a, b) => tmAcctCode(a).localeCompare(tmAcctCode(b))); try { tmAcctNames(ids); } catch(e) {}\n"
    "    return `<p class=\"tm-judges\"><b>Judges</b> · ${ids.length ? ids.map(id => { const nm = lb[id] || (TM.pn || {})[id] || ''; return `<span class=\"tm-jg\">${nm ? '<b>' + esc(nm) + '</b> ' : ''}<b class=\"tm-accode\">#${tmAcctCode(id)}</b> · ${ac[id] && ac[id].at ? '<span class=\"tm-when\">' + tmWhen(ac[id].at) + '</span>' : '<span class=\"gm-muted\">not opened yet</span>'}</span>`; }).join('<span class=\"tm-jgs\"> ; </span>') : '<span class=\"gm-muted\">none yet: choose Judge for an account under Accounts</span>'}</p>`; }\n"
    "  function tmAcctsHtml(){")
rep("const trainer = TM.owner ? `<div class=\"wb-bh\" style=\"margin-top:8px\">Trainer · the teams’ Workbenches</div>",
    "const trainer = TM.owner ? `${tmJudgesHtml()}<div class=\"wb-bh\" style=\"margin-top:8px\">Trainer · the teams’ Workbenches</div>")
CSS = "/* v684: the version of the tool beside the title */\n"
assert s.count(CSS) == 1
s = s.replace(CSS, "/* v687: the judges, at the top of the trainer's Team window: plain text, no box */\n:root .tm-judges{margin:8px 0 2px;font:400 13px/1.5 var(--f-body);color:var(--ink)}:root .tm-judges .tm-accode{font:600 12px var(--f-mono,monospace)}\n" + CSS)

# Japanese
ls = s.split('\n'); j = [i for i, l in enumerate(ls) if l.startswith('  const J = {')]; assert len(j) == 1; j = j[0]
J = json.loads(ls[j][len('  const J = '):-1])
NEW = {
 'Judges': '審査員',
 'Judge · all teams': '審査員 · 全チーム',
 'sees every team’s project': '全チームのプロジェクトを表示',
 'not opened yet': 'まだ開いていません',
 'none yet: choose Judge for an account under Accounts': 'まだいません：「アカウント」でアカウントに「審査員」を選びます',
 'Judge: the account sees every team’s project on all its machines, with no code, and joins no team.': '審査員：このアカウントは、どのマシンでもコードなしで全チームのプロジェクトを表示し、どのチームにも参加しません。',
 'This account is a judge: set by the trainer': 'このアカウントは審査員です：トレーナーが設定',
 'Judge: set by the trainer; this account never joins a team': '審査員：トレーナーが設定。このアカウントはチームに参加しません',
 'Judge: you see every team’s project and join no team': '審査員：全チームのプロジェクトを表示し、どのチームにも参加しません',
 'Judge view on: the boards of every team show here.': '審査員ビューがオン：全チームのボードがここに表示されます。',
}
add = 0
for k, v in NEW.items():
    if k not in J: J[k] = v; add += 1
ls[j] = '  const J = ' + json.dumps(J, ensure_ascii=False) + ';'; s = '\n'.join(ls)
rep('>v686</span>', '>' + V + '</span>'); rep('<!-- build v686 -->', '<!-- build ' + V + ' -->')
open(dst, 'w', encoding='utf8').write(s); print('ok', len(s), 'J added', add)
