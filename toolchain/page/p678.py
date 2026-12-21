#!/usr/bin/env python3
"""v678 (Jacques, 27 Nov 2026: 'how are we going to make sure that they're using the same browser each time?' ... 'Build it.'):
   when a machine appears in a team with the same account and the same typed name as an older machine of that team, the trainer's Members list offers
   "Same person · replace the old machine" on the newer one: the colour (or TA setting) and the lead move to it and the old machine leaves the list.
   usage: p678.py v677.html v678.html"""
import sys, json
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, f'{c} != {n} :: {a[:90]}'; s = s.replace(a, b)

rep("  function tmColsHtml(){ const m = tmColMap(); let n = 0, fg = 0;",
    "  /* v678: the same person on a new browser. Same team, same account, same typed name (letter case and spaces do not count): the newest machine can replace the older ones. An older machine counts only when it was last seen at least 2 minutes before the new one, so two laptops that are both open are never offered */\n"
    "  function tmTwins(t){ const G = {}, out = {}; tmSeatsOf(t).forEach(x => { const w = String(x.who || '').trim().replace(/\\s+/g, ' ').toLowerCase(); if (!x.uid || !w) return; (G[x.uid + '|' + w] = G[x.uid + '|' + w] || []).push(x); }); Object.values(G).forEach(a => { if (a.length < 2) return; a.sort((p, q) => String(p.since || p.at || '').localeCompare(String(q.since || q.at || '')) || String(p.at || '').localeCompare(String(q.at || ''))); const nw = a[a.length - 1], T = x => { const d = new Date(x.at || 0).getTime(); return isNaN(d) ? 0 : d; }, old = a.slice(0, -1).filter(x => T(nw) - T(x) >= 120000); if (old.length) out[nw.dev] = old; }); return out; }\n"
    "  function tmMerge(t, dev){ if (!TM.owner || !BDB || !t || !dev) return; const olds = tmTwins(t)[dev] || [], me = tmSeatsOf(t).find(x => x.dev === dev); if (!olds.length || !me) return; const o = Object.assign({}, TM.fallback || {}), m = Object.assign({}, o._col || {}), ta = Object.assign({}, o._tat || {}), off = Object.assign({}, o._taoff || {}), L = (TM.leads || {})[t]; let lead = false;\n"
    "    olds.forEach(x => { const k = tmMachKind(x); if (k && !tmMachKind(me) && !m[dev]) m[dev] = k; if (ta[x.dev] && !ta[dev]) ta[dev] = ta[x.dev]; delete m[x.dev]; delete ta[x.dev]; delete off[x.dev]; if (L && L.dev === x.dev) lead = true; });\n"
    "    if (m[dev] === 'ta') delete off[dev]; else delete ta[dev]; o._col = m; o._tat = ta; o._taoff = off; TM.fallback = o;\n"
    "    const jobs = [BDB.doc('wb/_names').set(o)]; if (lead) jobs.push(BDB.doc('lead/' + t).set({ team:t, dev:dev, who:me.who || '', since:new Date().toISOString(), from:'trainer' }));\n"
    "    Promise.all(jobs).then(() => Promise.all(olds.map(x => BDB.doc('seat/' + t + '__' + x.dev).delete()))).then(() => tmSay('The old machine is replaced')).catch(() => tmSay('Could not replace the old machine')); }\n"
    "  document.addEventListener('click', e => { const b = e.target.closest && e.target.closest('[data-tm-mg]'); if (!b || !TM.owner || !BDB) return; e.preventDefault(); const p = String(b.getAttribute('data-tm-mg')).split('__'); tmMerge(p[0], p[1]); });\n"
    "  function tmColsHtml(){ const m = tmColMap(); let n = 0, fg = 0;")
rep("const L = (TM.leads || {})[t]; const tas = S.filter(x => tmMachKind(x) === 'ta' && x.who).map(x => x.who),",
    "const L = (TM.leads || {})[t], TW = tmTwins(t); const tas = S.filter(x => tmMachKind(x) === 'ta' && x.who).map(x => x.who),")
rep("</select>${L && L.dev === x.dev ? '' : `<button class=\"lnk tm-fg\" type=\"button\" data-tm-fg=",
    "</select>${TW[x.dev] ? `<button class=\"lnk tm-mg\" type=\"button\" data-tm-mg=\"${t}__${esc(x.dev)}\" title=\"This machine has the same account and the same name as an older machine of this team. One click moves the colour and the lead to this machine and removes the old one from the list.\">Same person · replace the old machine</button>` : ''}${L && L.dev === x.dev ? '' : `<button class=\"lnk tm-fg\" type=\"button\" data-tm-fg=")


# --- v678b (Jacques, 27 Nov 2026: 'Perhaps state, please type your name here.'): the name field asks for the name in words
rep('placeholder="Your name" aria-label="Your name" autocomplete="off">', 'placeholder="Please type your name here" aria-label="Your name" autocomplete="off">')
rep('placeholder="Your name" autocomplete="off" aria-label="Your name">', 'placeholder="Please type your name here" autocomplete="off" aria-label="Your name">')

# --- v678c (Jacques, 27 Nov 2026: "Make it flash. Don't let them close the account until they put their name."):
#     on a team machine that has chosen its team, the empty name field flashes gold and the Team window stays open until a name is typed (not for the trainer, not for a TA view)
rep("  function tmPopClose(){ const p = $('tmpop'); if (p) p.remove();",
    "  function tmNameNeeded(){ const f = $('tm-me'); if (!f || TM.owner || tmTA() || !bTeam) return false; if (f.value.trim() && !tmMe()) f.dispatchEvent(new Event('change', { bubbles:true })); return !tmMe() && !$('tm-me').value.trim(); }\n"
    "  function tmPopTryClose(){ if (tmNameNeeded()) { const f = $('tm-me'); if (f) { f.classList.remove('tm-need'); void f.offsetWidth; f.classList.add('tm-need'); f.focus(); } tmSay('Please type your name before you close this window'); return false; } tmPopClose(); return true; }\n"
    "  function tmPopClose(){ const p = $('tmpop'); if (p) p.remove();")
rep("if (e.target.closest('#tmhud')) { if ($('tmpop')) tmPopClose(); else tmPopOpen(); return; } if (e.target.closest('[data-tmpop-x]')) { tmPopClose(); return; } if ($('tmpop') && !e.target.closest('#tmpop') && !e.target.closest('.vpmenu')) tmPopClose(); });",
    "if (e.target.closest('#tmhud')) { if ($('tmpop')) tmPopTryClose(); else tmPopOpen(); return; } if (e.target.closest('[data-tmpop-x]')) { tmPopTryClose(); return; } if ($('tmpop') && !e.target.closest('#tmpop') && !e.target.closest('.vpmenu')) tmPopTryClose(); });")
rep("if (e.key === 'Escape' && $('tmpop')) { e.preventDefault(); e.stopPropagation(); tmPopClose(); } }, true);",
    "if (e.key === 'Escape' && $('tmpop')) { e.preventDefault(); e.stopPropagation(); tmPopTryClose(); } }, true);")
END = '.gi .gl .gly{width:11px;height:11px;margin-right:6px;vertical-align:-1px}\n'
rep(END, END +
    "/* v678: the name field asks for the name: it flashes gold while it is empty */\n"
    "@keyframes tmNeed{0%,100%{background:#FFC000}50%{background:var(--bt,#fff)}}\n"
    ":root #tm-me:placeholder-shown{animation:tmNeed 1.1s ease-in-out infinite;color:#000}\n"
    ":root #tm-me:placeholder-shown::placeholder{color:#000;opacity:1;font-weight:600}\n"
    ":root #tm-me.tm-need:placeholder-shown{animation-duration:.35s}\n"
    "@media (prefers-reduced-motion: reduce){:root #tm-me:placeholder-shown{animation:none;background:#FFC000}}\n")

# --- v678d (Jacques, 27 Nov 2026: 'yes' to "make the Team window open by itself"): a team machine that has its team but no name gets the Team window by itself, once per page load
rep("  function tmHud(){ tmColApply(); const el = $('tmhud'); if (!el) return; let t = '', c = '';",
    "  function tmHud(){ tmColApply(); const el = $('tmhud'); if (!el) return; let t = '', c = '';\n"
    "    if (!TM.nmAuto && BDB && TM.ownerQ === false && !TM.owner && !TM.actas && !tmTA() && bTeam && !tmMe()) { TM.nmAuto = true; setTimeout(() => { if (!$('tmpop') && !TM.owner && !tmTA() && bTeam && !tmMe()) tmPopOpen(); }, 600); }")

# --- v678e (Jacques, 27 Nov 2026, on the lead among two gold machines: "Let's make it more prevalent."): the lead's line carries a bold mark "lead" right after its chip, instead of the quiet word further along
rep("${tmMachChip(t, x.dev)} · <b>${esc(x.who || '—')}</b>", "${tmMachChip(t, x.dev)}${L && L.dev === x.dev ? ' <i class=\"tm-ldm\">lead</i>' : ''} · <b>${esc(x.who || '—')}</b>")
rep("${L && L.dev === x.dev ? ' · <i>lead</i>' : ''}${x.at ?", "${x.at ?")
END2 = '.gi .gl .gly{width:11px;height:11px;margin-right:6px;vertical-align:-1px}\n'
rep(END2, END2 + ":root .tm-ldm{font-style:normal;font-weight:700;font-size:11.5px;letter-spacing:.04em;text-transform:uppercase;background:var(--ink);color:var(--bg);padding:1px 8px;border-radius:999px;margin-left:5px}\n")

# --- v678f (Jacques, 27 Nov 2026: 'I wish this line could be a little clearer' ... 'yes'): the TAs-and-judges block says who it is for, what it needs, and what each view does, one per line
rep("""`<div class="tm-unlock"><span class="gm-muted">TAs and judges: judge view shows every team’s project; TA view follows one team, read-only.</span><input id="tm-jcode" inputmode="numeric" placeholder="Trainer code" aria-label="Trainer code for judge or TA view" autocomplete="off"><button class="lnk" type="button" data-tm-judge="on">Judge view</button><select id="tm-tateam" aria-label="Team to follow as TA">${TEAMS.map(t => `<option value="${t}">${esc(tmName(t))}</option>`).join('')}</select><button class="lnk" type="button" data-tm-ta="on">TA view</button></div>`""",
    """`<div class="tm-unlock tm-jt"><span class="gm-muted tm-jth"><b>For TAs and judges only</b> · <span>needs the trainer code</span></span><span class="tm-jtr"><span class="gm-muted">Trainer code</span><input id="tm-jcode" inputmode="numeric" aria-label="Trainer code for judge or TA view" autocomplete="off"></span><span class="tm-jtr"><button class="lnk" type="button" data-tm-judge="on">Judge view</button><span class="gm-muted">see every team’s project</span></span><span class="tm-jtr"><button class="lnk" type="button" data-tm-ta="on">TA view</button><span class="gm-muted">follow one team, read-only</span><select id="tm-tateam" aria-label="Team to follow as TA">${TEAMS.map(t => `<option value="${t}">${esc(tmName(t))}</option>`).join('')}</select></span></div>`""")
END3 = '.gi .gl .gly{width:11px;height:11px;margin-right:6px;vertical-align:-1px}\n'
rep(END3, END3 + ":root .tm-jt{margin-top:8px}:root .tm-jt .tm-jtr{flex:1 1 100%;display:flex;flex-wrap:wrap;gap:4px 8px;align-items:center}:root .tm-jt .tm-jtr .gm-muted{flex:0 1 auto}:root .tm-jt .tm-jth b{color:var(--ink)}:root .tm-jt .tm-jtr .lnk{font-weight:600}\n")
ls = s.split('\n'); jl = [n for n, l in enumerate(ls) if l.startswith('  const J = {')][0]; J = json.loads(ls[jl][len('  const J = '):-1])
for k, v in [
    ("Same person · replace the old machine", "同じ人 · 古いマシンを置き換える"),
    ("This machine has the same account and the same name as an older machine of this team. One click moves the colour and the lead to this machine and removes the old one from the list.", "このマシンは、このチームの古いマシンと同じアカウント・同じ名前です。クリックすると、色とリードがこのマシンに移り、古いマシンは一覧から削除されます。"),
    ("The old machine is replaced", "古いマシンを置き換えました"),
    ("Please type your name here", "ここにお名前を入力してください"),
    ("For TAs and judges only", "TAと審査員専用"),
    ("needs the trainer code", "トレーナーコードが必要です"),
    ("see every team’s project", "全チームのプロジェクトを表示"),
    ("follow one team, read-only", "一つのチームを読み取り専用で追う"),
    ("Please type your name before you close this window", "このウィンドウを閉じる前に、お名前を入力してください"),
    ("Could not replace the old machine", "古いマシンを置き換えられませんでした"),
]:
    if k in J: print('exists', k, '=>', J[k]); continue
    J[k] = v
ls[jl] = '  const J = ' + json.dumps(J, ensure_ascii=False) + ';'; s = '\n'.join(ls)
rep('<!-- build v677 -->', '<!-- build v678 -->')
open(dst, 'w', encoding='utf8').write(s); print('ok', len(s))
