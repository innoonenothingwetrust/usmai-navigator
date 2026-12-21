#!/usr/bin/env python3
"""v692 (Jacques, 1 Dec 2026 10:11, 'both'): a backup of every team's work, and a way back.
   Trainer's Team window, new block 'Backup · every team's work':
   - 'Download a backup of every team': reads the collections work, builds, wb, prop, propst, lead, seat, scores, mvp, reviews
     once and saves ONE dated file on the trainer's computer (USM_course_backup_YYYY-MM-DD_HHMM.json). Nothing is written.
   - 'Restore a team from a backup file': the trainer picks a backup file, then a team, then clicks twice. It writes that team's
     project (work/<team>), game canvas (builds/<team>) and notebooks (wb/<team>) from the file, and adds a mark 'reload' to the
     team's lead record (lead/<team>). The lead machine sees the mark and loads the restored project by itself; its own canvas is
     set aside (as for a new lead, v690). Scores, reviews, members' sandboxes and the other teams are not touched.
   The backup file contains the team names, the account marks and the trainer code: it stays on the trainer's computer.
   usage: p692.py v691.html v692.html [version]"""
import sys, json
src, dst = sys.argv[1:3]; V = sys.argv[3] if len(sys.argv) > 3 else 'v692'
s = open(src, encoding='utf8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, f'{c} != {n} :: {a[:100]}'; s = s.replace(a, b)

# ---- the lead machine reloads when the trainer has restored the team (mark 'reload' in the lead record)
rep("function tmLeadRecSet(since){ try { localStorage.setItem('usm-lead-rec', JSON.stringify({ team:bTeam, since:since || '' })); } catch(e) {} }",
    "function tmLeadRecSet(since){ try { localStorage.setItem('usm-lead-rec', JSON.stringify({ team:bTeam, since:since || '', reload:(TM.lead && TM.lead.reload) || '' })); } catch(e) {} }")
rep("const since = (TM.lead && TM.lead.since) || '', key = bTeam + '|' + since; if (TM.leadKey === key) return;\n    const rec = tmLeadRec(), carry = (TM.leadOk && was === 'lead') || !!(rec && rec.team === bTeam && rec.since === since);",
    "const since = (TM.lead && TM.lead.since) || '', rl = (TM.lead && TM.lead.reload) || '', key = bTeam + '|' + since + '|' + rl; if (TM.leadKey === key) return; /* v692: the mark 'reload' (a restore by the trainer) makes a new key, so the lead reads the storage again */\n    const rec = tmLeadRec(), same = !!(rec && rec.team === bTeam && rec.since === since), restored = !!rl && (TM.leadRl !== undefined ? TM.leadRl !== rl : (same && (rec.reload || '') !== rl)), carry = !restored && ((TM.leadOk && was === 'lead') || same); TM.leadRl = rl;")
rep("    TM.leadOk = false; tmLeadEnter(how === 'first' || (how === 'snap' && was === 'pending' && !rec && !(TM.lead && TM.lead.from)), key, since); }",
    "    TM.leadOk = false; tmLeadEnter(!restored && (how === 'first' || (how === 'snap' && was === 'pending' && !rec && !(TM.lead && TM.lead.from))), key, since, restored); }")
rep("async function tmLeadEnter(trust, key, since){", "async function tmLeadEnter(trust, key, since, restored){")
rep("bToast('You are the lead now: the team’s saved project is loaded. Your own canvas is kept under Proposals.'); }",
    "bToast(restored ? 'The trainer restored your team’s project from a backup: it is loaded now.' : 'You are the lead now: the team’s saved project is loaded. Your own canvas is kept under Proposals.'); }")
rep("if (live()) tmLeadEnter(trust, key, since); }, 4000); } } }", "if (live()) tmLeadEnter(trust, key, since, restored); }, 4000); } } }")
rep("TM.lead = null; TM.leadOk = false; TM.leadKey = ''; clearTimeout(TM.leadT);", "TM.lead = null; TM.leadOk = false; TM.leadKey = ''; TM.leadRl = undefined; clearTimeout(TM.leadT);")

# ---- the trainer's block
FN = r"""/* v692 (Jacques, 1 Dec 2026, 'both'): one file with every team's work, and a way back for one team */
  const BK_COLS = ['work', 'builds', 'wb', 'prop', 'propst', 'lead', 'seat', 'scores', 'mvp', 'reviews'];
  const bkN = (d) => (d && Array.isArray(d.nodes) ? d.nodes.length : 0);
  function bkSave(filename, body){ (async () => { let dl = null; try { dl = window.claude && typeof window.claude.use === 'function' ? await window.claude.use('downloads') : null; } catch(e) {}
      if (dl) { try { await dl.save({ filename, data: body }); } catch (err) { if (err && err.code !== 'declined') console.warn('download', err); } return; }
      const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([body], { type:'application/json' })); a.download = filename; document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 2000); })(); }
  async function bkAll(){ if (!TM.owner || !BDB || TM.bkBusy) return; TM.bkBusy = true; TM.bkMsg = 'Reading every team’s work…'; tmBoxRefresh();
    const out = { kind:'usm-course-backup', v:1, saved:new Date().toISOString(), names:Object.fromEntries(TEAMS.map(t => [t, tmName(t)])), cols:{} };
    try { for (const c of BK_COLS) { const q = BDB.collection(c), sn = await (typeof q.limit === 'function' ? q.limit(1000) : q).get(), o = {}; (sn.docs || []).forEach(x => { o[x.id] = x.data(); }); out.cols[c] = o; } }
    catch(e) { TM.bkBusy = false; TM.bkMsg = 'Could not read the shared storage: no backup was made'; tmBoxRefresh(); return; }
    const d = new Date(), p = (n) => String(n).padStart(2, '0'), stamp = `${d.getFullYear()}-${p(d.getMonth() + 1)}-${p(d.getDate())}_${p(d.getHours())}${p(d.getMinutes())}`, n = TEAMS.filter(t => bkN(out.cols.work[t]) || bkN(out.cols.builds[t]) || (((out.cols.wb[t] || {}).books) || []).length).length;
    bkSave(`USM_course_backup_${stamp}.json`, JSON.stringify(out)); TM.bkBusy = false; TM.bkMsg = `Backup made at ${p(d.getHours())}:${p(d.getMinutes())}: ${n} of ${TEAMS.length} teams have work in it. Keep the file on this computer.`; tmBoxRefresh(); }
  function bkRead(file){ if (!file) return; const r = new FileReader(); r.onload = () => { let o = null; try { o = JSON.parse(String(r.result || '')); } catch(e) {}
      if (!o || o.kind !== 'usm-course-backup' || !o.cols || !o.cols.work) { TM.bkFile = null; TM.bkMsg = 'This is not a backup file of the Navigator (USM_course_backup_….json)'; }
      else { TM.bkFile = o; TM.bkT = ''; TM.bkArm = false; TM.bkMsg = ''; } tmBoxRefresh(); }; r.readAsText(file); }
  async function bkRestore(t){ const F = TM.bkFile; if (!TM.owner || !BDB || !F || !TEAMS.includes(t) || TM.bkBusy) return; TM.bkBusy = true; const now = new Date().toISOString(); let n = 0;
    try { for (const c of ['work', 'builds', 'wb']) { const d = (F.cols[c] || {})[t]; if (!d) continue; await BDB.doc(c + '/' + t).set(Object.assign({}, d, { updated:now, restored:F.saved || '' })); n++; }
      if (!n) { TM.bkBusy = false; TM.bkMsg = `${tmName(t)} has nothing in this backup: nothing was restored`; tmBoxRefresh(); return; }
      const L = (TM.leads || {})[t]; if (L) await BDB.doc('lead/' + t).set(Object.assign({}, L, { reload:now }));
      TM.bkMsg = `${tmName(t)} restored from the backup of ${new Date(F.saved).toLocaleString()}. ${L && L.dev ? 'Its lead machine loads it now.' : 'It has no lead: the machine that takes the lead loads it.'}`; }
    catch(e) { TM.bkMsg = `Could not restore ${tmName(t)}: nothing more was written`; }
    TM.bkBusy = false; TM.bkArm = false; TM.bkT = ''; tmBoxRefresh(); }
  function tmBackupHtml(){ const F = TM.bkFile, t = TM.bkT || '', W = F ? TEAMS.filter(x => (F.cols.work || {})[x] || (F.cols.builds || {})[x] || (F.cols.wb || {})[x]) : [];
    const line = (x) => { const w = (F.cols.work || {})[x], g = (F.cols.builds || {})[x], b = (F.cols.wb || {})[x]; return `${esc(tmName(x))} · ${bkN(w)} in the project · ${bkN(g)} on the game canvas · ${((b || {}).books || []).length} notebooks`; };
    return `<details class="wb-fws tm-bk"${TM.bkOpen ? ' open' : ''} data-tm-bk><summary>Backup · every team’s work</summary>
      <p class="tm-bkp"><button class="lnk" type="button" data-tm-bkall${TM.bkBusy ? ' disabled' : ''}>Download a backup of every team</button> <span class="gm-muted">One file on this computer, with every team’s project, game canvas, notebooks, sandboxes, leads and scores as they are now.</span></p>
      <p class="tm-bkp"><label class="lnk tm-bkl">Restore a team from a backup file<input type="file" id="bk-file" accept=".json,application/json" hidden></label>${F ? ` <span class="gm-muted">Backup of</span> <b>${esc(new Date(F.saved).toLocaleString())}</b>` : ''}</p>
      ${F ? `<p class="tm-bkp"><select id="bk-team"><option value="">Choose the team to restore…</option>${W.map(x => `<option value="${x}"${x === t ? ' selected' : ''}>${line(x)}</option>`).join('')}</select>${t ? ` <button class="lnk" type="button" data-tm-bkgo="${t}"${TM.bkBusy ? ' disabled' : ''}>${TM.bkArm ? `<b>Click again: ${esc(tmName(t))}’s project, game canvas and notebooks are replaced by the backup</b>` : `Restore ${esc(tmName(t))}`}</button>` : ''}</p>` : ''}
      ${TM.bkMsg ? `<p class="tm-bkp tm-bkm" role="status">${esc(TM.bkMsg)}</p>` : ''}</details>`; }
  document.addEventListener('click', e => { const a = e.target.closest && e.target.closest('[data-tm-bkall],[data-tm-bkgo]'); if (!a || !TM.owner) return; e.preventDefault();
    if (a.hasAttribute('data-tm-bkall')) { bkAll(); return; }
    if (!TM.bkArm) { TM.bkArm = true; tmBoxRefresh(); clearTimeout(TM.bkArmT); TM.bkArmT = setTimeout(() => { if (TM.bkArm) { TM.bkArm = false; tmBoxRefresh(); } }, 6000); return; }
    clearTimeout(TM.bkArmT); bkRestore(a.getAttribute('data-tm-bkgo')); });
  document.addEventListener('change', e => { const t = e.target; if (!t || !TM.owner) return; if (t.id === 'bk-file') { bkRead(t.files && t.files[0]); } else if (t.id === 'bk-team') { TM.bkT = t.value; TM.bkArm = false; tmBoxRefresh(); } });
  document.addEventListener('toggle', e => { const d = e.target; if (d && d.hasAttribute && d.hasAttribute('data-tm-bk')) TM.bkOpen = d.open; }, true);
  function tmAcctSeen(){"""
rep("  function tmAcctSeen(){", "  " + FN)
rep("${tmRosterHtml()}<details class=\"wb-fws tm-names\"${TM.nopen ? ' open' : ''}><summary>Settings · team names and trainer code</summary>",
    "${tmRosterHtml()}${tmBackupHtml()}<details class=\"wb-fws tm-names\"${TM.nopen ? ' open' : ''}><summary>Settings · team names and trainer code</summary>")
CSS = "/* v684: the version of the tool beside the title */\n"
assert s.count(CSS) == 1
s = s.replace(CSS, "/* v692: the trainer's backup block: plain lines, no box */\n:root .tm-bk .tm-bkp{margin:6px 0;font:400 13px/1.5 var(--f-body);color:var(--ink)}:root .tm-bk .tm-bkl{cursor:pointer}:root .tm-bk select{max-width:100%}:root .tm-bk .tm-bkm{font-weight:600}\n" + CSS)

# ---- Japanese
ls = s.split('\n'); j = [i for i, l in enumerate(ls) if l.startswith('  const J = {')]; assert len(j) == 1; j = j[0]
J = json.loads(ls[j][len('  const J = '):-1])
NEW = {
 'Backup · every team’s work': 'バックアップ · 全チームの作業',
 'Download a backup of every team': '全チームのバックアップをダウンロード',
 'One file on this computer, with every team’s project, game canvas, notebooks, sandboxes, leads and scores as they are now.': 'このコンピューターに1つのファイル：全チームのプロジェクト、ゲームのキャンバス、ノートブック、サンドボックス、リード、スコアの現在の状態。',
 'Restore a team from a backup file': 'バックアップファイルからチームを復元',
 'Backup of': 'バックアップの日時',
 'Choose the team to restore…': '復元するチームを選択…',
 'Reading every team’s work…': '全チームの作業を読み込み中…',
 'Could not read the shared storage: no backup was made': '共有ストレージを読み込めません：バックアップは作成されませんでした',
 'This is not a backup file of the Navigator (USM_course_backup_….json)': 'これはナビゲーターのバックアップファイル（USM_course_backup_….json）ではありません',
 'The trainer restored your team’s project from a backup: it is loaded now.': 'トレーナーがバックアップからチームのプロジェクトを復元しました：読み込みました。',
}
add = 0
for k, v in NEW.items():
    if k not in J: J[k] = v; add += 1
ls[j] = '  const J = ' + json.dumps(J, ensure_ascii=False) + ';'; s = '\n'.join(ls)
rep('>v691</span>', '>' + V + '</span>'); rep('<!-- build v691 -->', '<!-- build ' + V + ' -->')
open(dst, 'w', encoding='utf8').write(s); print('ok', len(s), 'J added', add)
