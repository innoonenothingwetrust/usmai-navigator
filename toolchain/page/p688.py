#!/usr/bin/env python3
"""v688 (Jacques, 30 Nov 2026 10:50, 'fix', after the safety review of the winner calculation):
   1. Best Game Team and Most Valuable Protector: an equal first place is shown as 'Tie · A & B · n', never as one name.
   2. Top Protector Award: an equal first place with no showdown winner is shown as a tie, with 'a tie: start the showdown'.
   5. The line under the score row said game scores count toward Most Valuable Protector: they count toward Best Game Team.
   6. (his question 10:51) The scoreboard counts a game score only when it is a whole number from 0 to 5.
   Point 4 (a rejected finding) is NOT changed: Confirm / Reject judges the written finding, not the score sheet.
   No new button, no database operation, no stored value. usage: p688.py v687.html v688.html [version]"""
import sys, json
src, dst = sys.argv[1:3]; V = sys.argv[3] if len(sys.argv) > 3 else 'v688'
s = open(src, encoding='utf8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, f'{c} != {n} :: {a[:100]}'; s = s.replace(a, b)

# 6. only whole numbers 0..5 count as a game score
rep("typeof d.score === 'number')", "typeof d.score === 'number' && Number.isInteger(d.score) && d.score >= 0 && d.score <= 5)")
# 1, 2. ties
rep("L1 = SW1 || lead('top'), L2 = lead('tot');",
    "L1 = SW1 || lead('top'), L2 = lead('tot'); const tied = (k) => { const m = Math.max(0, ...rows.map(r => r[k] || 0)); return m ? rows.filter(r => r[k] === m).sort((a, b) => TEAMS.indexOf(a.t) - TEAMS.indexOf(b.t)) : []; }, T1 = SW1 ? [SW1] : tied('top'), T2 = tied('tot'), awTx = (T, k) => !T.length ? '—' : T.length === 1 ? esc(tmName(T[0].t)) + ' · ' + T[0][k] : '<span class=\"sc-tie\">Tie</span> · ' + T.map(r => '<span>' + esc(tmName(r.t)) + '</span>').join(' & ') + ' · ' + T[0][k];")
rep("${L1 && L1.top ? esc(tmName(L1.t)) + ' · ' + L1.top : '—'}", "${awTx(T1, 'top')}")
rep("${L2 && L2.tot ? esc(tmName(L2.t)) + ' · ' + L2.tot : '—'}", "${awTx(T2, 'tot')}")
rep("SH && SH.open ? ' · <span>showdown in progress</span>' : ''}",
    "SH && SH.open ? ' · <span>showdown in progress</span>' : T1.length > 1 ? (SH && SH.done ? ' · <span>still equal after the vote: the trainer decides</span>' : ' · <span>a tie: start the showdown</span>') : ''}")
rep("const mvpLead = players[0] ? `${esc(players[0].name)} (${esc(tmName(players[0].team))}) · ${players[0].pts}` : '—';",
    "const PT = players.filter(p => p.pts === players[0].pts), mvpLead = !players[0] ? '—' : PT.length === 1 ? `${esc(players[0].name)} (<span>${esc(tmName(players[0].team))}</span>) · ${players[0].pts}` : '<span class=\"sc-tie\">Tie</span> · ' + PT.map(p => `${esc(p.name)} (<span>${esc(tmName(p.team))}</span>)`).join(' & ') + ' · ' + players[0].pts;")
rep("${i === 0 ? '★ ' : ''}", "${p.pts === players[0].pts ? '★ ' : ''}")
# 2b. the scoreboard follows the showdown at once (it was redrawn only at the next score)
rep("RV.round = (snap.exists && snap.data()) || null; if (state.mode === 'build' && /^(review|rvteam|dash)$/.test(bView)) renderBuild(); }",
    "RV.round = (snap.exists && snap.data()) || null; if (state.mode === 'build' && /^(review|rvteam|dash)$/.test(bView)) renderBuild(); else if (state.mode === 'games' && GM.id === 'BOARD') renderGames(); }")
# 5. wording
rep("'Counts toward Most Valuable Protector; Day 4 peer scores decide the Championship.'",
    "'Counts toward Best Game Team · Days 1–3; the Day 4 peer scores decide the Top Protector Award.'")

# 7. (Jacques, 30 Nov 11:22) the team award is the Top Protector Award; the individual award is the Most Valuable Player (MVP)
n_mvp = s.count('Most Valuable Protector'); assert n_mvp >= 8, n_mvp
ls = s.split('\n'); j = [i for i, l in enumerate(ls) if l.startswith('  const J = {')]; assert len(j) == 1; j = j[0]
J = json.loads(ls[j][len('  const J = '):-1])
J2 = {}
for k_, v_ in J.items():
    k2 = k_.replace('Most Valuable Protector', 'Most Valuable Player')
    if k2 != k_: v_ = v_.replace('最優秀プロテクター', '最優秀プレイヤー')
    if k2 not in J2 or k2 == k_: J2[k2] = v_
J = J2
ls[j] = ''; s = '\n'.join(ls); s = s.replace('Most Valuable Protector', 'Most Valuable Player')
rep('<span class="sc-awk">Most Valuable Player</span><b id="sc-mvp">', '<span class="sc-awk">Most Valuable Player (MVP)</span><b id="sc-mvp">')
# 8. (Jacques, 30 Nov 11:46, 'drop it') the reviews sent do not count toward any award: the words in brackets go
rep('Reviews sent, per team (counts toward Most Valuable Player): ', 'Reviews sent, per team: ')
ls = s.split('\n')
NEW = {
 'Tie': '同点',
 'Most Valuable Player (MVP)': '最優秀プレイヤー（MVP）',
 'a tie: start the showdown': '同点：決定戦を開始してください',
 'still equal after the vote: the trainer decides': '投票後も同点：トレーナーが決定します',
 'showdown in progress': '決定戦の進行中',
 'Counts toward Best Game Team · Days 1–3; the Day 4 peer scores decide the Top Protector Award.': 'ベストゲームチーム · 1–3 日目に加算されます。トップ・プロテクター賞は4日目の相互採点で決まります。',
}
add = 0
for k, v in NEW.items():
    if k not in J: J[k] = v; add += 1
ls[j] = '  const J = ' + json.dumps(J, ensure_ascii=False) + ';'; s = '\n'.join(ls)
rep('>v687</span>', '>' + V + '</span>'); rep('<!-- build v687 -->', '<!-- build ' + V + ' -->')
open(dst, 'w', encoding='utf8').write(s); print('ok', len(s), 'J added', add)
