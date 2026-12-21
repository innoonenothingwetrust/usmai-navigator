#!/usr/bin/env python3
"""v695 (Jacques, 2 Dec 2026 14:10-14:19: 'Where is the equivalent scoreboard for day 4?' ... 'yes' / 'go'): the Day 4 board.
   - Scoreboard (trainer and judge accounts): a new block 'Day 4 board', shown as soon as the Day 4 round exists (order drawn or a
     team named) or a Day 4 sheet has arrived: the team presenting now, the sheets received for it and which teams are still to send
     theirs, the order with the ticks, the shared clock, and the teams ranked by their Day 4 score with the five passes. It can be put
     on the full screen by itself. It shows no finding, no reason and no name of a writer. It READS what the page already holds
     (RV.round, RV.docs): no new database operation.
   - Day 4 page (D4-P): a button 'Day 4 board' that opens the Scoreboard (trainer and judge accounts only); handled inside the
     existing click listener of the page (no new listener).
   - Trainer's Scores view: the button of the team named as presenting is now clearly marked (it looked switched off).
   - The icons panel is closed beside the Day 4 Review and Scores views (17:09: 'makes no sense to have the icons open'); it comes
     back with the canvas. The machine's own open / closed choice is not changed. On the same two views the line of four canvas
     steps and the remark 'icons link only when ...' are not shown (17:13 'agree').
   - RULING 17:14 ('that would be a rule'): a sheet the trainer rejects as unfair or careless (all zeros, all fives, sent for the
     wrong team) is NOT counted: left out of the Day 4 score on the Scoreboard, the Day 4 board, the Scores view, the Top Protector
     Award and the tie test, and out of what the reviewed team reads at the end. 'Count it again' counts it again. A team that
     sends its sheet again does NOT lift the rejection: rvSend (not changed by this patch) carries reviews/<id>.ok over, so the new
     sheet stays rejected until the trainer clicks 'Count it again' (found 2 Dec 18:30 Paris, before publishing; this note first
     said the opposite). The same record field as before (reviews/<id>.ok): no new database operation.
   - 17:15: every sheet is accepted as it arrives (the 'Confirm' button is gone); the trainer may reject for any reason. Sheets worth
     a look are marked 'to check' with the reason, found by the page: all scores 0, all scores 5, every score the same, scores
     missing, no reasons written. A mark rejects nothing by itself.
   - Scores view: click a team to open the sheets sent about it: one line per sending team with the five passes (total, then the
     three scores), the sheet total, its reasons and finding, and 'Reject this sheet' / 'Count it again'.
   usage: p695.py v694.html v695.html [version]"""
import sys, json
src, dst = sys.argv[1:3]; V = sys.argv[3] if len(sys.argv) > 3 else 'v695'
s = open(src, encoding='utf8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, f'{c} != {n} :: {a[:100]}'; s = s.replace(a, b)
FN = r"""  function d4BoardHtml(){ const rd = (typeof RV !== 'undefined' && RV.round && RV.round.game === 'D4-P') ? RV.round : null, all = ((typeof RV !== 'undefined' && RV.docs) || []).filter(d => d.game === 'D4-P' && d.to && d.from), docs = all.filter(d => d.ok !== false); if (!rd && !all.length) return '';
    const perf = (rd && rd.perf) || [], order = (rd && Array.isArray(rd.order) && rd.order) || [], done = (rd && rd.done) || [], avg = (a) => a.length ? a.reduce((x, y) => x + y, 0) / a.length : 0, f1 = (x) => (Math.round(x * 10) / 10).toFixed(1);
    const rows = TEAMS.map(t => { const L = docs.filter(d => d.to === t); return L.length ? { t, n:new Set(L.map(d => d.from)).size, p:RV_PASS.map((p, k) => avg(L.map(d => (+(d.scores || [])[k * 3] || 0) + (+(d.scores || [])[k * 3 + 1] || 0) + (+(d.scores || [])[k * 3 + 2] || 0)))), tot:Math.round(avg(L.map(d => +d.total || 0)) * 10) / 10 } : null; }).filter(Boolean).sort((a, b) => b.tot - a.tot || TEAMS.indexOf(a.t) - TEAMS.indexOf(b.t));
    rows.forEach((r, i) => { r.rk = i && rows[i - 1].tot === r.tot ? rows[i - 1].rk : i + 1; });
    const now = perf.length ? perf.map(p => { const got = new Set(all.filter(d => d.to === p).map(d => d.from)), wait = TEAMS.filter(t => t !== p && !got.has(t)); return `<p class="d4b-now"><span class="rl">Presenting now</span><b>${esc(tmName(p))}</b><span class="d4b-wait"><span>Sheets received:</span> <b>${TEAMS.length - 1 - wait.length} / ${TEAMS.length - 1}</b>${wait.length ? ` · <span>waiting for</span> ${wait.map(t => esc(tmName(t))).join(', ')}` : ' · <span>all in</span>'}</span></p>`; }).join('') : `<p class="d4b-now"><span class="rl">Presenting now</span><span class="gm-muted">no team named yet</span></p>`;
    const ord = order.length ? `<p class="rv-order d4b-ord"><span class="rl">Order, drawn at random</span>${order.map((t, i) => `<span class="rv-ord${perf.includes(t) ? ' now' : ''}">${i + 1} · <b>${esc(tmName(t))}</b>${done.includes(t) ? ' <span class="ok-y">✓</span>' : ''}</span>`).join('')}</p>` : '';
    const tab = rows.length ? `<table class="gm-tab d4b-tab"><thead><tr><th>Rank</th><th class="sc-l">Team</th><th>Sheets</th>${RV_PASS.map((p, k) => `<th>${rvPH(k)} <span class="gm-muted">/ 15</span></th>`).join('')}<th>Day 4 score <span class="gm-muted">/ 75</span></th></tr></thead><tbody>${rows.map(r => `<tr${perf.includes(r.t) ? ' class="d4b-cur"' : ''}><td><b>${r.rk}</b></td><td class="sc-l"><b>${esc(tmName(r.t))}</b></td><td>${r.n} <span class="gm-muted">/ ${TEAMS.length - 1}</span></td>${r.p.map(x => `<td>${f1(x)}</td>`).join('')}<td><b>${f1(r.tot)}</b></td></tr>`).join('')}</tbody></table>` : '<p class="gm-muted">No sheet has arrived yet.</p>';
    return `<section class="d4b fswrap" id="d4-board"><div class="gm-head"><h4 class="sec">Day 4 board · Project &amp; BIA presentation</h4>${rd && rd.locked ? '<span class="d4b-lock">Round locked</span>' : ''}<button class="btn" type="button" data-fs="#d4-board" title="Project the Day 4 board (Esc to leave)">⛶ Full screen</button></div>${now}${ord}<p class="d4b-clk">${rvClkHtml(false)}</p>${tab}</section>`; }
"""
rep("  function scBoardHtml(){", FN + "  function scBoardHtml(){")
rep('<h4 class="sec">Teams</h4>${teamTab}', '${d4BoardHtml()}<h4 class="sec">Teams</h4>${teamTab}')
rep('<p><button class="btn" type="button" data-open-present="1">Open the presentation of our project</button></p>', '<p><button class="btn" type="button" data-open-present="1">Open the presentation of our project</button>${typeof tmJudge === \'function\' && tmJudge() ? \' <button class="btn" type="button" data-d4-board="1">Day 4 board</button>\' : \'\'}</p>')
rep("    if (state.mode !== 'games') return;\n    const o = e.target.closest('[data-gm-open]');", "    if (state.mode !== 'games') return;\n    if (e.target.closest('[data-d4-board]') && tmJudge()) { gmDefend(false); gmReset('BOARD'); renderGames(); mxTop(); return; }\n    const o = e.target.closest('[data-gm-open]');")
# ---- 17:09: the icons panel has no place beside the Day 4 Review and Scores views
rep("  function bLeft(){ try { return localStorage.getItem('usm-bd-left') === 'closed' ? 'closed' : 'open'; } catch(e) { return 'open'; } }", "  function bLeft(){ try { if (bView === 'review' || bView === 'rvteam' || bView === 'dash') return 'closed'; } catch(e) {} try { return localStorage.getItem('usm-bd-left') === 'closed' ? 'closed' : 'open'; } catch(e) { return 'open'; } }")
# ---- 17:13 'agree': on those two views, no line of canvas steps and no remark about linking icons
rep("${bGame ? `${stepsHtml([['1 · Load the round’s model'", "${bGame ? `${bView === 'review' || bView === 'rvteam' || bView === 'dash' ? '' : stepsHtml([['1 · Load the round’s model'")
rep("${bWork ? '' : '<span>·</span><span>icons link only when the canonical relationship table allows it</span>'}", "${bWork || bView === 'review' || bView === 'rvteam' || bView === 'dash' ? '' : '<span>·</span><span>icons link only when the canonical relationship table allows it</span>'}")
# ---- 17:14 ruling: a sheet the trainer rejects (unfair or careless: all zeros, all fives, sent for the wrong team) is NOT counted
rep("const L = RVD.filter(d => d.game === g.id && d.to === t); return L.length ?", "const L = RVD.filter(d => d.game === g.id && d.to === t && d.ok !== false); return L.length ?")
rep("function rvTop(){ const by = {}; (RV.docs || []).filter(d => d.game === 'D4-P').forEach(", "function rvTop(){ const by = {}; (RV.docs || []).filter(d => d.game === 'D4-P' && d.ok !== false).forEach(")
rep("const L = (RV.docs || []).filter(d => d.game === 'D4-P' && d.to === bTeam), f1 =", "const L = (RV.docs || []).filter(d => d.game === 'D4-P' && d.to === bTeam && d.ok !== false), f1 =")
# Scores view: the table counts the sheets not rejected, says how many are rejected, and a team's line opens its sheets
rep("${teams.map(t => { const L = byTo[t], tot = L.map(d => d.total); return `<tr><td><b>${esc(tmName(t))}</b></td><td>${L.length} <span class=\"gm-muted\">from ${new Set(L.map(d => d.from)).size} team${new Set(L.map(d => d.from)).size === 1 ? '' : 's'}</span></td>",
    "${teams.map(t => { const A = byTo[t], L = A.filter(d => d.ok !== false), tot = L.length ? L.map(d => d.total) : [0], nrej = A.length - L.length; return `<tr><td>${gid === 'D4-P' ? `<button class=\"lnk rv-open\" type=\"button\" data-bd-rv=\"open\" data-team=\"${t}\" aria-expanded=\"${RV.open === t}\" title=\"Open or close the sheets sent about this team\"><span class=\"chev\" aria-hidden=\"true\"></span><b>${esc(tmName(t))}</b></button>` : `<b>${esc(tmName(t))}</b>`}</td><td>${L.length} <span class=\"gm-muted\">from ${new Set(L.map(d => d.from)).size} team${new Set(L.map(d => d.from)).size === 1 ? '' : 's'}</span>${nrej ? ` <span class=\"rv-rej\">· ${nrej} <span>rejected</span></span>` : ''}${gid === 'D4-P' && L.some(d => rvFlags(d).length) ? ` <span class=\"rv-chk\">· ${L.filter(d => rvFlags(d).length).length} <span>to check</span></span>` : ''}</td>")
rep("${(gid === 'D4-P' ? RV_PASS.map(p => [p, 15]) : crit).map(c => `<th>${usmColor(esc(c[0]))} <span class=\"gm-muted\">/ ${c[1]}</span></th>`).join('')}<th>Total", "${(gid === 'D4-P' ? RV_PASS.map(p => [p, 15]) : crit).map((c, k) => `<th>${gid === 'D4-P' ? rvPH(k) : usmColor(esc(c[0]))} <span class=\"gm-muted\">/ ${c[1]}</span></th>`).join('')}<th>Total")
rep("<td><b>${f1(avg(tot))}</b></td><td>${Math.max(...tot) - Math.min(...tot)}</td></tr>`; }).join('')}</tbody></table>`;",
    "<td><b>${f1(avg(tot))}</b></td><td>${Math.max(...tot) - Math.min(...tot)}</td></tr>${gid === 'D4-P' && RV.open === t ? `<tr class=\"rv-det\"><td colspan=\"${RV_PASS.length + 4}\">${rvSheetsHtml(A)}</td></tr>` : ''}`; }).join('')}</tbody></table>`;")
rep("  function rvCopy(){", r"""  const RV_PC = ['var(--gold)', 'var(--red)', 'var(--blue)', 'var(--orange)', 'var(--ink)'], rvPH = (k) => `<span class="rv-ph" style="color:${RV_PC[k]}">${esc(RV_PASS[k])}</span>`;
  function rvFlags(d){ const sc = (d.scores || []).map(x => +x || 0), f = []; if (sc.length < 15) f.push('scores missing'); else if (sc.every(x => x === 0)) f.push('all scores 0'); else if (sc.every(x => x === 5)) f.push('all scores 5'); else if (sc.every(x => x === sc[0])) f.push('every score the same'); if (!d.finding && !(d.why || []).some(Boolean)) f.push('no reasons written'); return f; }
  function rvSheetsHtml(A){ const S = A.slice().sort((a, b) => TEAMS.indexOf(a.from) - TEAMS.indexOf(b.from)), got = new Set(S.map(d => d.from)), to = S[0] ? S[0].to : '', wait = TEAMS.filter(t => t !== to && !got.has(t));
    return `<table class="gm-tab rv-sheets"><thead><tr><th>Sheet from</th>${RV_PASS.map((p, k) => `<th>${rvPH(k)} <span class="rv-of">/ 15</span></th>`).join('')}<th>Total <span class="rv-of">/ 75</span></th><th></th></tr></thead><tbody>${S.map(d => { const sc = d.scores || [], why = (d.why || []).map((w, k) => w ? `<li><b>${rvPH(k)}</b> ${esc(w)}</li>` : '').join('');
      return `<tr class="rv-s${d.ok === false ? ' rv-out' : ''}"><td><b>${esc(tmName(d.from))}</b></td>${RV_PASS.map((p, k) => `<td><b class="rv-n" style="color:${RV_PC[k]}">${(+sc[k * 3] || 0) + (+sc[k * 3 + 1] || 0) + (+sc[k * 3 + 2] || 0)}</b><span class="rv-3">${+sc[k * 3] || 0} · ${+sc[k * 3 + 1] || 0} · ${+sc[k * 3 + 2] || 0}</span></td>`).join('')}<td><b class="rv-n">${+d.total || 0}</b></td><td class="rv-act">${d.ok !== false && rvFlags(d).length ? `<span class="rv-chk"><span>To check:</span> ${rvFlags(d).map(x => `<span>${x}</span>`).join(' · ')}</span> ` : ''}${d.ok === false ? '<span class="rv-rej"><i class="nx">✗</i> <span>Rejected: not counted</span></span> ' : ''}<button class="lnk" type="button" data-bd-rv="ok" data-id="${esc(d.id)}" data-v="${d.ok === false ? '' : '0'}">${d.ok === false ? 'Count it again' : 'Reject this sheet'}</button></td></tr>${why || d.finding ? `<tr class="rv-whyr${d.ok === false ? ' rv-out' : ''}"><td colspan="${RV_PASS.length + 3}">${why ? `<ul class="rv-why">${why}</ul>` : ''}${d.finding ? `<span>${esc(d.finding)}</span>` : ''}</td></tr>` : ''}`; }).join('')}</tbody></table><p class="gm-muted rv-key"><span>In each pass: the total, then Correctness · Reasoned · Completeness.</span>${wait.length ? ` <span>No sheet yet from</span> ${wait.map(t => esc(tmName(t))).join(', ')}.` : ''}</p>`; }
  function rvCopy(){""")
rep("else if (k === 'copy') rvCopy(); else if (k === 'ok') {", "else if (k === 'copy') rvCopy(); else if (k === 'open') { RV.open = RV.open === rv.dataset.team ? '' : rv.dataset.team; renderBuild(); } else if (k === 'ok') {")
rep("${d.ok === false ? 'Rejected ✗ (undo)' : 'Reject'}</button></li>", "${d.ok === false ? 'Rejected ✗ · not counted (undo)' : 'Reject this sheet'}</button></li>")
rep("'<p class=\"gm-muted\">The trainer does not score. Naming a team starts its clock;", "'<p class=\"gm-muted\">The trainer does not score. Every sheet counts as it arrives; the trainer may reject a sheet, for any reason, and it is then not counted. Click a team to open the sheets sent about it; sheets to look at are marked “to check”. Naming a team starts its clock;")
# ---- 17:15: 'automatically accept ... the ability of the trainer to reject for whatever reasons ... check for certain things ahead of time and give them a reason'
rep("""<button class="lnk" type="button" data-bd-rv="ok" data-id="${esc(d.id)}" data-v="${d.ok === true ? '' : '1'}">${d.ok === true ? 'Confirmed <i class="ck">✓</i> (undo)' : 'Confirm'}</button> <button""", "<button")
CSS = """
/* v695: the Day 4 board on the Scoreboard */
.d4b{border:1px solid var(--line);border-radius:10px;padding:10px 16px 12px;margin:14px 0 18px}
.d4b .gm-head{display:flex;align-items:center;gap:12px;flex-wrap:wrap}.d4b .gm-head .sec{margin:4px 0;flex:1}
.d4b .rl{font-size:11px;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);font-weight:600}
.d4b-now{display:flex;flex-wrap:wrap;gap:4px 16px;align-items:baseline;margin:8px 0 6px;font-size:15px}.d4b-now>b{font-size:24px}
.d4b-ord{margin:6px 0}.d4b-clk{margin:8px 0}.d4b-clk:has([hidden]){display:none}
.d4b-tab{font-size:12.5px}.d4b-tab td,.d4b-tab th{text-align:right;padding:4px 5px}.d4b-tab .sc-l,.d4b-tab td:first-child,.d4b-tab th:first-child{text-align:left;white-space:nowrap}
.rv-open{display:inline-flex;align-items:center;gap:6px;text-decoration:none}.rv-open .chev{display:inline-block;width:0;height:0;border-left:5px solid currentColor;border-top:4px solid transparent;border-bottom:4px solid transparent}.rv-open[aria-expanded="true"] .chev{transform:rotate(90deg)}
.rv-det>td{padding:8px 0 16px 20px!important;text-align:left!important;border:0!important}.rv-sheets{font-size:13px;width:100%;border-collapse:collapse}.rv-sheets td,.rv-sheets th{text-align:right;padding:3px 8px;border:0!important}
.rv-sheets thead th{background:color-mix(in srgb, var(--ink) 16%, transparent);padding:8px;font-size:12.5px;font-weight:700;letter-spacing:.04em;color:var(--ink)}.rv-sheets thead th:first-child{border-radius:6px 0 0 6px}.rv-sheets thead th:last-child{border-radius:0 6px 6px 0}.rv-sheets .rv-of{font-weight:400;opacity:.7}
.rv-sheets td:first-child,.rv-sheets th:first-child{text-align:left}.rv-sheets tr.rv-s td{padding-top:12px}.rv-sheets .rv-n{font-size:15px}.rv-sheets .rv-3{display:block;font-size:11px;color:var(--muted)}
.rv-sheets tr.rv-whyr td{text-align:left;padding:0 8px 2px 22px;color:var(--muted)}.rv-sheets tr.rv-whyr span{color:var(--ink)}
.rv-sheets .rv-act{white-space:nowrap}.rv-sheets tr.rv-out td{opacity:.55}.rv-sheets tr.rv-out td.rv-act{opacity:1}.rv-rej{color:var(--red);font-weight:600}.rv-chk{color:var(--orange);font-weight:600}.rv-sheets .rv-chk,.rv-sheets .rv-rej{margin-right:14px}.rv-sheets .rv-why{margin:0 0 2px;padding-left:16px;color:var(--ink)}.rv-key{margin:6px 0 0}
.d4b-lock{font-weight:700}.d4b-tab tr.d4b-cur td{background:var(--hover)}
.d4b.fs-on{padding:4vh 4vw!important;font-size:22px}.d4b.fs-on .sec{font-size:22px}.d4b.fs-on .rl{font-size:15px}
.d4b.fs-on .d4b-now{font-size:26px;margin:3vh 0 2vh}.d4b.fs-on .d4b-now>b{font-size:56px}.d4b.fs-on .rv-order{font-size:22px;gap:10px 28px}
.d4b.fs-on .rv-clk{font-size:30px;padding:6px 18px}.d4b.fs-on .d4b-tab{font-size:26px;margin-top:2vh}.d4b.fs-on .d4b-tab th{font-size:17px}.d4b.fs-on .d4b-tab td{padding-top:10px;padding-bottom:10px}
.rv-perf .bd-alt.on{background:var(--sel)!important;color:var(--sel-fg)!important;font-weight:700;opacity:1}
"""
i = s.index('</style>'); s = s[:i] + CSS + s[i:]
# ---- Japanese
ls = s.split('\n'); j = [i for i, l in enumerate(ls) if l.startswith('  const J = {')]; assert len(j) == 1; j = j[0]
J = json.loads(ls[j][len('  const J = '):-1])
NEW = {
 'Day 4 board · Project & BIA presentation': '4日目ボード · プロジェクトと BIA の発表',
 'Day 4 board': '4日目ボード',
 'Presenting now': '発表中',
 'no team named yet': '発表チームはまだ指定されていません',
 'Sheets received:': '受け取ったシート：',
 'waiting for': '未提出：',
 'all in': 'すべて提出済み',
 'Rank': '順位',
 'Sheets': 'シート',
 'Day 4 score': '4日目のスコア',
 'Round locked': 'ラウンド締め切り済み',
 'No sheet has arrived yet.': 'シートはまだ届いていません。',
 'Reject this sheet': 'このシートを除外',
 'To check:': '要確認：',
 'to check': '要確認',
 'scores missing': '得点の未入力あり',
 'all scores 0': 'すべて 0 点',
 'all scores 5': 'すべて 5 点',
 'every score the same': 'すべて同じ点数',
 'no reasons written': '理由の記入なし',
 'Count it again': '再び集計に含める',
 'Rejected: not counted': '除外：集計されません',
 'rejected': '除外',
 'Sheet from': '提出チーム',
 'In each pass: the total, then Correctness · Reasoned · Completeness.': '各パス：合計、続いて 正確さ · 根拠 · 完全さ。',
 'No sheet yet from': 'シート未提出：',
 'Open or close the sheets sent about this team': 'このチームについて送られたシートを開く／閉じる',
 'Project the Day 4 board (Esc to leave)': '4日目ボードを投影（Esc で終了）',
}
add = 0
for k, v in NEW.items():
    if k not in J: J[k] = v; add += 1
ls[j] = '  const J = ' + json.dumps(J, ensure_ascii=False) + ';'; s = '\n'.join(ls); print('J added', add)
rep('>v694</span>', '>' + V + '</span>'); rep('<!-- build v694 -->', '<!-- build ' + V + ' -->')
open(dst, 'w', encoding='utf8').write(s); print('ok', len(s))
