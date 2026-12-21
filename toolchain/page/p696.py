#!/usr/bin/env python3
"""v696 (Jacques, 2 Dec 2026 20:05, on 'The page has no button that removes Day 4 sheets': 'that is needed'; 20:13 'yes' to the same
   for the game scores of Days 1-3): the owner can remove what a rehearsal left in the shared store, and put it back.
   - Scoreboard, owner only, at the bottom, closed until opened: 'Start again', three lines:
       Game scores, Days 1-3 (collection scores) / MVP points (collection mvp; my addition, to be confirmed) /
       Day 4: the sheets, the showdown votes and the round (collection reviews, document wb/_round).
     'Remove them' needs two clicks (the second within 6 seconds). 'Put them back' undoes the last removal of that line; it is offered
     until new records of that kind arrive (for Day 4: until the round starts again or a sheet arrives). Not shown on the full screen.
   - HOW: nothing is deleted. Each record gets a field gone:<time of the removal> (the existing .set on its existing document), and
     every machine leaves records with that field out of what it counts and shows (the three existing onSnapshot handlers). One record
     per collection remembers the removal: scores/_removed, mvp/_removed, reviews/D4-P__removed {gone, done, n, and for Day 4 the round
     as it was}. Day 4 also writes wb/_round back to an empty round. 'Put them back' writes the records back without the field and,
     for Day 4, the round as it was. A removal or a putting back that stops partway says so and is completed by clicking again.
   - A team machine whose own Day 4 sheet was removed empties its draft of that sheet (it was kept in memory until a reload) and,
     if it is following the presentation, draws its sheet again (found by t_k696b: the screen still read 'Sent · 63 / 75').
   - The Day 4 board is not shown for an empty round (no order, no team named, nothing done, not locked, no clock, no showdown): after
     a removal the Scoreboard is as before any Day 4.
   - No new listener, no new kind of database operation (only .set on documents of the three collections and on wb/_round; owner only).
   - Japanese: entries for the new lines, and four lines of the owner's Scores view that were still in English in v695
     ('from N teams', the sentence under the table, 'Rejected ✗ · not counted (undo)', the team names after 'No sheet yet from' and
     after 'waiting for').
   usage: p696.py v695.html v696.html [version]"""
import sys, json
src, dst = sys.argv[1:3]; V = sys.argv[3] if len(sys.argv) > 3 else 'v696'
s = open(src, encoding='utf8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, f'{c} != {n} :: {a[:100]}'; s = s.replace(a, b)

# ---- every machine: records marked gone are left out (scores, MVP points, Day 4 sheets and votes)
rep("const SC = { docs:null, unsub:null, msg:'' };", "const SC = { docs:null, gone:[], unsub:null, msg:'' };")
rep("SC.unsub = BDB.collection('scores').onSnapshot(snap => { SC.docs = snap.docs.map(d => d.data()).filter(d => d && d.team && d.game && typeof d.score === 'number' && Number.isInteger(d.score) && d.score >= 0 && d.score <= 5);",
    "SC.unsub = BDB.collection('scores').onSnapshot(snap => { const all = snap.docs.map(d => d.data()).filter(Boolean); SC.gone = all.filter(d => d.gone); SC.docs = all.filter(d => !d.gone && d.team && d.game && typeof d.score === 'number' && Number.isInteger(d.score) && d.score >= 0 && d.score <= 5);")
rep("const MV = { docs:null, unsub:null, team:'', name:'', msg:'' };", "const MV = { docs:null, gone:[], unsub:null, team:'', name:'', msg:'' };")
rep("MV.unsub = BDB.collection('mvp').onSnapshot(snap => { MV.docs = snap.docs.map(d => d.data()).filter(d => d && d.name && typeof d.pts === 'number' && d.act);",
    "MV.unsub = BDB.collection('mvp').onSnapshot(snap => { const all = snap.docs.map(d => d.data()).filter(Boolean); MV.gone = all.filter(d => d.gone); MV.docs = all.filter(d => !d.gone && d.name && typeof d.pts === 'number' && d.act);")
rep("const RV = { docs:null, unsub:null, round:null, runsub:null, game:null, draft:{}, sent:{} };", "const RV = { docs:null, gone:[], goneSeen:{}, unsub:null, round:null, runsub:null, game:null, draft:{}, sent:{} };")
rep("RV.unsub = BDB.collection('reviews').onSnapshot(snap => { RV.docs = snap.docs.map(d => d.data()).filter(d => d && d.to);",
    "RV.unsub = BDB.collection('reviews').onSnapshot(snap => { const all = snap.docs.map(d => d.data()).filter(Boolean); RV.gone = all.filter(d => d.gone); RV.docs = all.filter(d => d.to && !d.gone); let drop = false; RV.gone.forEach(d => { if (d.to && bTeam && d.from === bTeam && d.game !== 'D4-P-SHOW' && RV.goneSeen[d.id] !== d.gone) { RV.goneSeen[d.id] = d.gone; delete RV.draft[d.to]; delete RV.sent[d.to]; drop = true; } }); if (drop && state.mode === 'bia') { try { if (typeof BIAV !== 'undefined' && BIAV) biaRender(); } catch(e) {} } /* v696: a sheet of this team that the trainer removed: its draft here starts empty again, and the sheet on the screen is drawn again */")

# ---- the Day 4 board is not shown for an empty round
rep("function d4BoardHtml(){ const rd = (typeof RV !== 'undefined' && RV.round && RV.round.game === 'D4-P') ? RV.round : null, all =",
    "function d4BoardHtml(){ const rd0 = (typeof RV !== 'undefined' && RV.round && RV.round.game === 'D4-P') ? RV.round : null, rd = rvRdEmpty(rd0) ? null : rd0, all =")

# ---- the owner's 'Start again' block
FN = r"""  const rvRdEmpty = (r) => !r || !((r.order || []).length || (r.perf || []).length || (r.done || []).length || r.locked || r.clock || r.show);
  const RS = { open:false, arm:'', busy:'', note:'', t:0, at:0 };
  const RS_SETS = { sc:{ col:'scores', hid:'_removed', live:() => SC.docs || [], gone:() => SC.gone || [] }, mv:{ col:'mvp', hid:'_removed', live:() => MV.docs || [], gone:() => MV.gone || [] },
    d4:{ col:'reviews', hid:'D4-P__removed', live:() => ((typeof RV !== 'undefined' && RV.docs) || []).filter(d => d.game === 'D4-P' || d.game === 'D4-P-SHOW'), gone:() => (typeof RV !== 'undefined' && RV.gone) || [] } };
  function rsState(k){ const C = RS_SETS[k], live = C.live(), H = C.gone().find(d => d.id === C.hid) || null, rd = k === 'd4' && typeof RV !== 'undefined' && RV.round && RV.round.game === 'D4-P' ? RV.round : null, rdOn = k === 'd4' && !rvRdEmpty(rd);
    const backing = !!(H && H.backing), part = !!(H && !backing && H.done !== true), has = live.length > 0 || rdOn; return { live, H, rd, rdOn, backing, part, has, canBack:!!(H && (backing || (!has && !part))) }; }
  const rsDraw = () => { if (state.mode === 'games' && GM.id === 'BOARD') renderGames(); };
  async function rsRemove(k){ if (!TM.owner || !BDB || RS.busy) return; const C = RS_SETS[k], S = rsState(k); if (S.backing || (!S.has && !S.part)) return;
    const stamp = S.part ? S.H.gone : new Date().toISOString(), H = S.part ? S.H : Object.assign({ id:C.hid, gone:stamp, done:false, n:S.live.length }, k === 'd4' ? { game:'D4-P', v:S.live.filter(d => d.game === 'D4-P-SHOW').length, round:S.rd || null } : {});
    RS.busy = k; RS.arm = ''; RS.note = ''; rsDraw();
    try { if (!S.part) await BDB.doc(C.col + '/' + C.hid).set(H);
      for (const d of S.live) await BDB.doc(C.col + '/' + d.id).set(Object.assign({}, d, { gone:stamp }));
      if (k === 'd4' && S.rdOn) { const fresh = { game:'D4-P', perf:[], locked:false }; await BDB.doc('wb/_round').set(fresh); RV.round = fresh; }
      await BDB.doc(C.col + '/' + C.hid).set(Object.assign({}, H, { done:true })); RS.at = Date.now(); }
    catch(e) { RS.note = ''; }
    RS.busy = ''; rsDraw(); }
  async function rsBack(k){ if (!TM.owner || !BDB || RS.busy) return; const C = RS_SETS[k], S = rsState(k), H = S.H; if (!S.canBack) return;
    const back = C.gone().filter(d => d.id !== C.hid && d.gone === H.gone);
    RS.busy = k; RS.arm = ''; RS.note = ''; rsDraw();
    try { if (!H.backing) await BDB.doc(C.col + '/' + C.hid).set(Object.assign({}, H, { backing:true }));
      for (const d of back) { const o = Object.assign({}, d); delete o.gone; await BDB.doc(C.col + '/' + d.id).set(o); }
      if (k === 'd4' && H.round) { await BDB.doc('wb/_round').set(H.round); RV.round = H.round; }
      await BDB.doc(C.col + '/' + C.hid).set({ id:C.hid, back:new Date().toISOString() }); RS.note = 'Put back as they were.'; }
    catch(e) { RS.note = ''; }
    RS.busy = ''; rsDraw(); }
  function rsClick(el){ if (!TM.owner) return; const k = el.dataset.rs, a = el.dataset.rsAct;
    if (a === 'open') { RS.open = !RS.open; RS.arm = ''; rsDraw(); return; }
    if (!RS_SETS[k] || RS.busy) return;
    if (a === 'back') { if (Date.now() - (RS.at || 0) > 1200) rsBack(k); return; } /* a third quick click after the two of a removal does not undo it */
    if (a === 'remove') { if (RS.arm !== k) { RS.arm = k; clearTimeout(RS.t); RS.t = setTimeout(() => { if (RS.arm) { RS.arm = ''; rsDraw(); } }, 6000); rsDraw(); } else { clearTimeout(RS.t); rsRemove(k); } } }
  function rsHtml(){ if (!TM.owner || !BDB) return ''; const K = ['sc', 'mv', 'd4'], ST = K.map(rsState), NAME = { sc:'Game scores · Days 1–3', mv:'MVP points', d4:'Day 4 · sheets, votes, round' }, open = RS.open || !!RS.busy || ST.some(S => S.part || S.backing);
    const cnt = (k, n, v, rd) => { const a = []; if (k === 'd4') { const ns = n - v; if (ns) a.push(`<span>${ns} ${ns === 1 ? 'sheet' : 'sheets'}</span>`); if (v) a.push(`<span>${v} ${v === 1 ? 'showdown vote' : 'showdown votes'}</span>`); if (rd) a.push(`<span>${rd}</span>`); } else if (n) a.push(`<span>${n} ${k === 'sc' ? (n === 1 ? 'score' : 'scores') : (n === 1 ? 'award' : 'awards')}</span>`); return a.join(' · '); };
    const rows = K.map((k, i) => { const S = ST[i], H = S.H, busy = RS.busy ? ' disabled' : '', nv = k === 'd4' ? S.live.filter(d => d.game === 'D4-P-SHOW').length : 0, now = cnt(k, S.live.length, nv, S.rdOn ? (S.rd.locked ? 'the round is locked' : 'the round has started') : '');
      const bRem = `<button class="lnk" type="button" data-rs="${k}" data-rs-act="remove"${busy}>${RS.arm === k ? '<b class="rv-rej">Click again to remove them</b>' : 'Remove them'}</button>`, bBack = `<button class="lnk" type="button" data-rs="${k}" data-rs-act="back"${busy}>Put them back</button>`;
      let what, act;
      if (RS.busy === k) { what = now || '<span class="gm-muted">nothing there</span>'; act = '<span class="gm-muted">Working…</span>'; }
      else if (S.backing) { what = `${now}<span class="rv-rej rs-m">Putting back stopped before the end: click “Put them back” again.</span>`; act = bBack; }
      else if (S.has || S.part) { what = `${now}${S.part ? '<span class="rv-rej rs-m">The removal stopped before the end: click “Remove them” again.</span>' : ''}`; act = bRem; }
      else if (S.canBack) { what = `<span class="gm-muted"><span>removed on</span> ${esc(new Date(H.gone).toLocaleString([], { day:'numeric', month:'short', hour:'2-digit', minute:'2-digit' }))}</span> · ${cnt(k, +H.n || 0, +H.v || 0, H.round && !rvRdEmpty(H.round) ? 'and the round' : '') || '<span>nothing there</span>'}`; act = bBack; }
      else { what = '<span class="gm-muted">nothing there</span>'; act = ''; }
      return `<tr data-rs-row="${k}"><td>${NAME[k]}</td><td>${what}</td><td>${act}</td></tr>`; }).join('');
    return `<section class="rs" id="rs-box"><p><button class="lnk rs-t" type="button" data-rs="x" data-rs-act="open" aria-expanded="${open}"><span class="chev" aria-hidden="true"></span><span>Start again</span></button> <span class="gm-muted">remove what a rehearsal left in the shared store</span></p>${open ? `<table class="rs-tab"><tbody>${rows}</tbody></table>${RS.note ? `<p class="rs-n" role="status">${esc(RS.note)}</p>` : ''}<p class="gm-muted">A removal reaches every machine. It can be put back until new ones arrive. The teams’ projects are not touched.</p>` : ''}</section>`; }
"""
rep("  function d4BoardHtml(){", FN + "  function d4BoardHtml(){")
rep("""<p class="gm-muted">Copy the team table as text: <button class="lnk" type="button" data-gm-act="sccopy">copy</button></p></div>`; }""",
    """<p class="gm-muted">Copy the team table as text: <button class="lnk" type="button" data-gm-act="sccopy">copy</button></p>${rsHtml()}</div>`; }""")
rep("    if (e.target.closest('[data-d4-board]') && tmJudge()) { gmDefend(false); gmReset('BOARD'); renderGames(); mxTop(); return; }",
    "    if (e.target.closest('[data-d4-board]') && tmJudge()) { gmDefend(false); gmReset('BOARD'); renderGames(); mxTop(); return; }\n    { const rs = e.target.closest('[data-rs]'); if (rs) { rsClick(rs); return; } }")

# ---- Japanese: team names after 'waiting for' and 'No sheet yet from' are each their own text, so each is translated
rep("` · <span>waiting for</span> ${wait.map(t => esc(tmName(t))).join(', ')}`", "` · <span>waiting for</span> ${wait.map(t => `<span>${esc(tmName(t))}</span>`).join(', ')}`")
rep("` <span>No sheet yet from</span> ${wait.map(t => esc(tmName(t))).join(', ')}.`", "` <span>No sheet yet from</span> ${wait.map(t => `<span>${esc(tmName(t))}</span>`).join(', ')}.`")

CSS = """
/* v696: the owner's 'Start again' block at the bottom of the Scoreboard (not on the full screen) */
.rs{margin:26px 0 4px;font-size:13px}.fs-on .rs{display:none}.rs p{margin:6px 0}
.rs-t{display:inline-flex;align-items:center;gap:6px;text-decoration:none;font-weight:600}.rs-t .chev{display:inline-block;width:0;height:0;border-left:5px solid currentColor;border-top:4px solid transparent;border-bottom:4px solid transparent}.rs-t[aria-expanded="true"] .chev{transform:rotate(90deg)}
.rs-tab{border-collapse:collapse;margin:8px 0 6px 11px}.rs-tab td{padding:5px 26px 5px 0;text-align:left;vertical-align:baseline;border:0}.rs-tab td:first-child{font-weight:600;white-space:nowrap}.rs-tab td:last-child{white-space:nowrap}
.rs-m{display:block;margin-top:2px}.rs-n{font-weight:600}
"""
i = s.index('</style>'); s = s[:i] + CSS + s[i:]

# ---- Japanese
ls = s.split('\n'); j = [i for i, l in enumerate(ls) if l.startswith('  const J = {')]; assert len(j) == 1; j = j[0]
PT = '.map(([r, t]) => [new RegExp(r), t]);'; assert ls[j + 1].startswith('  const P = [') and ls[j + 1].endswith(PT)
J = json.loads(ls[j][len('  const J = '):-1]); P = json.loads(ls[j + 1][len('  const P = '):-len(PT)])
NEW = {
 'Start again': 'やり直す',
 'remove what a rehearsal left in the shared store': 'リハーサルで共有ストレージに残ったものを削除します',
 'Game scores · Days 1–3': 'ゲームのスコア · 1〜3日目',
 'MVP points': 'MVP点',
 'Day 4 · sheets, votes, round': '4日目 · シート、投票、ラウンド',
 'the round is locked': 'ラウンドは締め切り済み',
 'the round has started': 'ラウンドは開始済み',
 'and the round': 'およびラウンド',
 'nothing there': 'なし',
 'removed on': '削除日時：',
 'Remove them': '削除する',
 'Click again to remove them': 'もう一度クリックで削除',
 'Put them back': '元に戻す',
 'Working…': '処理中…',
 'The removal stopped before the end: click “Remove them” again.': '削除が途中で止まりました。もう一度「削除する」をクリックしてください。',
 'Putting back stopped before the end: click “Put them back” again.': '復元が途中で止まりました。もう一度「元に戻す」をクリックしてください。',
 'Put back as they were.': '元の状態に戻しました。',
 'A removal reaches every machine. It can be put back until new ones arrive. The teams’ projects are not touched.': '削除はすべてのマシンに反映されます。新しいデータが届くまでは元に戻せます。チームのプロジェクトは変更されません。',
 # four lines of the owner's Scores view that were still in English in v695
 'Rejected ✗ · not counted (undo)': '除外 ✗ · 集計されません（元に戻す）',
 'The trainer does not score. Every sheet counts as it arrives; the trainer may reject a sheet, for any reason, and it is then not counted. Click a team to open the sheets sent about it; sheets to look at are marked “to check”. Naming a team starts its clock; ending it starts the changeover. Locking the round ends the competition: each team then sees the reasons the others wrote about it, without names.':
   'トレーナーは採点しません。シートは届いた時点で集計されます。トレーナーは理由を問わずシートを除外でき、除外したシートは集計されません。チームをクリックすると、そのチームについて送られたシートが開きます。確認したほうがよいシートには「要確認」と表示されます。チームを指定するとそのチームの時計が始まり、終了すると交代の時間が始まります。ラウンドを締め切ると競技は終了です。各チームは、他のチームが書いた理由を名前なしで見られます。',
}
had = [k for k in NEW if k in J]
for k, v in NEW.items():
    if k in J: assert J[k], k   # already in the dictionary: its Japanese stays
    else: J[k] = v
PN = [["^from (\\d+) teams?$", "$1 チームから"], ["^(\\d+) scores?$", "スコア $1 件"], ["^(\\d+) awards?$", "付与 $1 件"], ["^(\\d+) sheets?$", "シート $1 枚"], ["^(\\d+) showdown votes?$", "決定戦の投票 $1 票"]]
for r, t in PN: assert all(x[0] != r for x in P), r; P.append([r, t])
ls[j] = '  const J = ' + json.dumps(J, ensure_ascii=False) + ';'; ls[j + 1] = '  const P = ' + json.dumps(P, ensure_ascii=False) + PT
s = '\n'.join(ls); print('J added', len(NEW) - len(had), 'already there', had, 'P added', len(PN))
rep('>v695</span>', '>' + V + '</span>'); rep('<!-- build v695 -->', '<!-- build ' + V + ' -->')
open(dst, 'w', encoding='utf8').write(s); print('ok', len(s))
