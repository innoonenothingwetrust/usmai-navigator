"""p667.py: v667 (24 Nov 2026) = v665 + one correction. (v666, the lift histories, is a paused test build and was never published.)
A selector with no colour of its own took the system's colours: on the white background, on a machine set to dark, "Another / Choose…" in the example-project bar of the Workbench
(and the other .bia-lb selectors) showed white text on light grey and a white list. Now every selector, list item, text field and text area takes the page's ink colour,
and the page states its colour scheme for the white background too.
usage: p667.py IN.html OUT.html"""
import sys
src,dst=sys.argv[1:3]; s=open(src,encoding='utf8').read()
END='.gi .gl .gly{width:11px;height:11px;margin-right:6px;vertical-align:-1px}\n'; assert s.count(END)==1
CSS=(':root[data-theme="light"]{color-scheme:light}@media (prefers-color-scheme: light){:root:not([data-theme="dark"]){color-scheme:light}}'
     'select,input,textarea{color:var(--ink)}select option,select optgroup{color:var(--ink);background-color:var(--panel)}\n')
s=s.replace(END,END+CSS)
# Jacques, 24 Nov 20:01: no Manual update for this; slip it in. So the visible date line stays "22 November 2026 ... (v665)" and the Manuals are untouched.
# The build is marked for our own tracking only, in a comment nobody sees.
assert '<!-- build ' not in s; s=s.rstrip('\n')+'\n<!-- build v667 -->\n'
open(dst,'w',encoding='utf8').write(s); print('written',dst)

# ---------------------------------------------------------------- v667, item 2 (25 Nov 2026): machine names, dates, forget
# Jacques, 25 Nov 09:48: "Can you make this easier to do or understand?" / "having machine names would be really important. One would obviously be Team 8 Gold 1, Team 8 Gold 2, Team 8 Red 1, and so on."
import json
s=open(dst,encoding='utf8').read()
def rep(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:100]); s=s.replace(a,b)
# every machine records when it first joined, so its number in its colour is stable
rep("BDB.doc('seat/' + bTeam + '__' + DEV).set({ team:bTeam, dev:DEV, who:tmMe() || '', uid:TM.uid || '', col:(TM.colSent = tmCol()), at:new Date().toISOString() })",
    "BDB.doc('seat/' + bTeam + '__' + DEV).set({ team:bTeam, dev:DEV, who:tmMe() || '', uid:TM.uid || '', col:(TM.colSent = tmCol()), at:new Date().toISOString(), since:tmSince() })")
HELP=r'''  /* v667: the name of a machine = its team, its colour and its number in that colour ("Team Eight Gold 1"); dates; forgetting a machine */
  function tmSince(){ try { let v = localStorage.getItem('usm-dev-since'); if (!v) { v = new Date().toISOString(); localStorage.setItem('usm-dev-since', v); } return v; } catch(e) { return ''; } }
  function tmSeatsOf(t){ return [...new Map((((TM.seats || {})[t]) || []).map(x => [x.dev, x])).values()].sort((a, b) => String(a.since || a.at || '').localeCompare(String(b.since || b.at || '')) || String(a.dev).localeCompare(String(b.dev))); }
  function tmMachKind(x){ const c = tmColMap()[x.dev] || x.col || ''; return COLN[c] ? c : ''; }
  function tmMachLabel(t, dev){ const S = tmSeatsOf(t), me = S.find(x => x.dev === dev); if (!me) return ''; const k = tmMachKind(me), G = S.filter(x => tmMachKind(x) === k), i = G.findIndex(x => x.dev === dev) + 1; return k === 'ta' ? (G.length > 1 ? 'TA ' + i : 'TA') : k ? COLN[k] + ' ' + i : 'Machine ' + i; }
  function tmMachName(t, dev){ const l = tmMachLabel(t, dev); return l ? tmName(t) + ' ' + l : ''; }
  function tmWhen(iso){ const d = iso ? new Date(iso) : null; if (!d || isNaN(d)) return ''; const hm = String(d.getHours()).padStart(2, '0') + ':' + String(d.getMinutes()).padStart(2, '0'), day = x => new Date(x.getFullYear(), x.getMonth(), x.getDate()).getTime(), n = Math.round((day(new Date()) - day(d)) / 86400000); return n === 0 ? 'today ' + hm : n === 1 ? 'yesterday ' + hm : d.getDate() + ' ' + ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'][d.getMonth()] + ' ' + hm; }
  function tmForgettable(t){ const L = (TM.leads || {})[t]; return tmSeatsOf(t).filter(x => !x.who && !tmMachKind(x) && !(L && L.dev === x.dev)); }
  document.addEventListener('click', e => { const b = e.target.closest && e.target.closest('[data-tm-fg],[data-tm-fgall]'); if (!b || !TM.owner || !BDB) return; e.preventDefault();
    if (b.hasAttribute('data-tm-fg')) { BDB.doc('seat/' + b.getAttribute('data-tm-fg')).delete().catch(() => tmSay('Could not forget this machine')); return; }
    if (!TM.fgArm) { TM.fgArm = true; tmBoxRefresh(); setTimeout(() => { if (TM.fgArm) { TM.fgArm = false; tmBoxRefresh(); } }, 6000); return; }
    TM.fgArm = false; const ids = TEAMS.flatMap(t => tmForgettable(t).map(x => t + '__' + x.dev)); Promise.all(ids.map(id => BDB.doc('seat/' + id).delete())).then(() => tmSay(`${ids.length} machine${ids.length === 1 ? '' : 's'} forgotten`)).catch(() => tmSay('Could not forget the machines')); });
'''
rep("  function tmColsHtml(){ const m = tmColMap(); let n = 0; const rows = TEAMS.map(t => { const S = [...new Map((((TM.seats || {})[t]) || []).map(x => [x.dev, x])).values()]; if (!S.length) return ''; n += S.length; const L = (TM.leads || {})[t];",
    HELP+"  function tmColsHtml(){ const m = tmColMap(); let n = 0, fg = 0; const ORD = ['gold', 'red', 'blue', 'orange', 'ta', '']; const where = {}; TEAMS.forEach(t => tmSeatsOf(t).forEach(x => (where[x.dev] = where[x.dev] || []).push(t))); const rows = TEAMS.map(t => { const S0 = tmSeatsOf(t), S = S0.slice().sort((a, b) => ORD.indexOf(tmMachKind(a)) - ORD.indexOf(tmMachKind(b)) || S0.indexOf(a) - S0.indexOf(b)); if (!S.length) return ''; n += S.length; fg += tmForgettable(t).length; const L = (TM.leads || {})[t];")
rep("""<b>${esc(x.who || '—')}</b> · ${esc(String(x.dev).slice(0, 4))}${L && L.dev === x.dev ? ' · <i>lead</i>' : ''}</span><select data-tm-mcol=""",
    """<b class="tm-ml">${esc(tmMachLabel(t, x.dev))}</b> · <b>${esc(x.who || '—')}</b> · ${esc(String(x.dev).slice(0, 4))}${L && L.dev === x.dev ? ' · <i>lead</i>' : ''}${x.at ? ` · <span class="tm-when">${tmWhen(x.at)}</span>` : ''}${where[x.dev].length > 1 ? ` · <span class="tm-also"><span>also in</span> ${where[x.dev].filter(z => z !== t).map(z => esc(tmName(z))).join(', ')}</span>` : ''}</span><select data-tm-mcol=""")
rep("""${m[x.dev] === k ? ' selected' : ''}>${COLN[k]}</option>`).join('')}</select></label>`; }).join(''); }).join('');""",
    """${m[x.dev] === k ? ' selected' : ''}>${COLN[k]}</option>`).join('')}</select>${L && L.dev === x.dev ? '' : `<button class="lnk tm-fg" type="button" data-tm-fg="${t}__${esc(x.dev)}" title="Remove this machine from the list. It comes back by itself the next time it opens the Navigator on this team.">Forget</button>`}</label>`; }).join(''); }).join('');""")
rep("""<p class="gm-muted" style="margin:6px 0 0;font-size:12px">Each machine answers “What color are you?” in its own Team box. What you set here wins. TA: that machine follows its team read-only.</p></details>`; }""",
    """<p class="gm-muted" style="margin:6px 0 0;font-size:12px">Each machine answers “What color are you?” in its own Team box. What you set here wins. TA: that machine follows its team read-only.</p><p class="gm-muted" style="margin:6px 0 0;font-size:12px">A machine is named by its team, its color and its number in that color, in the order the machines joined. The time is when it last opened the Navigator.</p>${fg ? `<p style="margin:6px 0 0"><button class="lnk tm-fgall" type="button" data-tm-fgall="1" title="Machines with no name and no color, test sessions and windows that were closed. The lead of a team is never forgotten: release the lead first. A machine still in use comes back by itself.">${TM.fgArm ? `<b>Click again to forget ${fg} machine${fg === 1 ? '' : 's'}</b>` : `Forget the ${fg} machine${fg === 1 ? '' : 's'} with no name and no color`}</button></p>` : ''}</details>`; }""")
# Accounts: the date with the time
rep("""hm = at && !isNaN(at) ? ' · ' + String(at.getHours()).padStart(2, '0') + ':' + String(at.getMinutes()).padStart(2, '0') : '';""",
    """hm = at && !isNaN(at) ? ` · <span class="tm-when">${tmWhen(ac[id].at)}</span>` : '';""")
# the machine's own Team box says which machine it is
rep("""<input id="tm-me" value="${esc(tmMe())}" placeholder="Your name" aria-label="Your name" autocomplete="off"></div>`; }""",
    """<input id="tm-me" value="${esc(tmMe())}" placeholder="Your name" aria-label="Your name" autocomplete="off">${tmMachLabel(bTeam, DEV) ? `<span class="gm-muted tm-mine"><span>This machine:</span> <b>${esc(tmName(bTeam))} <span>${esc(tmMachLabel(bTeam, DEV))}</span></b></span>` : ''}</div>`; }""")
# Leads: the lead and the machines to choose from carry their machine name
rep("""`lead${L.who ? ': ' + esc(L.who) : ''} · machine ${esc(String(L.dev).slice(0, 4))}`""",
    """`lead · ${tmMachLabel(t, L.dev) ? '<span>' + esc(tmMachLabel(t, L.dev)) + '</span> · ' : ''}${L.who ? esc(L.who) + ' · ' : ''}machine ${esc(String(L.dev).slice(0, 4))}`""")
rep("""${S.map(m => `<option value="${esc(m.dev)}">${COLN[tmColMap()[m.dev] || m.col] ? COLN[tmColMap()[m.dev] || m.col] + ' · ' : ''}${esc(m.who || 'unnamed')} · machine ${esc(String(m.dev).slice(0, 4))}</option>`).join('')}""",
    """${S.map(m => `<option value="${esc(m.dev)}">${esc(tmMachLabel(t, m.dev))} · ${esc(m.who || 'unnamed')} · machine ${esc(String(m.dev).slice(0, 4))}</option>`).join('')}""")
END='.gi .gl .gly{width:11px;height:11px;margin-right:6px;vertical-align:-1px}\n'
rep(END,END+':root .tm-colsd .tm-ac{flex-wrap:wrap;row-gap:3px}:root .tm-colsd .tm-ac>span{white-space:normal;flex:1 1 100%}:root .tm-colsd .tm-ac select{flex:1 1 0}.tm-ml{color:var(--ink)}.tm-when,.tm-also{font-weight:400}.tm-fg{font-size:12px;white-space:nowrap}.tm-mine{display:block;margin-top:6px}.tm-mine b{color:var(--ink)}\n')
ls=s.split('\n'); jl=[n for n,l in enumerate(ls) if l.startswith('  const J = {')][0]; J=json.loads(ls[jl][len('  const J = '):-1])
NEW={"Forget":"削除","also in":"他のチームにも：","This machine:":"このマシン：","Could not forget this machine":"このマシンを削除できませんでした","Could not forget the machines":"マシンを削除できませんでした",
 "A machine is named by its team, its color and its number in that color, in the order the machines joined. The time is when it last opened the Navigator.":"マシンの名前は、チーム、色、その色の中での番号（参加順）で決まります。時刻は、最後にナビゲーターを開いた時です。"}
for k,v in NEW.items():
    if k not in J: J[k]=v
ls[jl]='  const J = '+json.dumps(J,ensure_ascii=False)+';'
pl=[n for n,l in enumerate(ls) if l.startswith('  const P = [')][0]; tail='].map(([r, t]) => [new RegExp(r), t]);'
MON=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
PAT=[["^Gold (\\d+)$","ゴールド $1"],["^Red (\\d+)$","レッド $1"],["^Blue (\\d+)$","ブルー $1"],["^Orange (\\d+)$","オレンジ $1"],["^TA (\\d+)$","TA $1"],["^Machine (\\d+)$","マシン $1"],
     ["^today (\\d\\d:\\d\\d)$","今日 $1"],["^yesterday (\\d\\d:\\d\\d)$","昨日 $1"],["^Forget the (\\d+) machines? with no name and no color$","名前も色もない $1 台のマシンを削除"],["^Click again to forget (\\d+) machines?$","もう一度クリックすると $1 台のマシンを削除します"],["^(\\d+) machines? forgotten$","$1 台のマシンを削除しました"]]
PAT+=[["^(\\d+) %s (\\d\\d:\\d\\d)$"%m,"%d月$1日 $2"%(i+1)] for i,m in enumerate(MON)]
ls[pl]=ls[pl][:-len(tail)]+','+','.join(json.dumps(x,ensure_ascii=False) for x in PAT)+tail
s='\n'.join(ls)
rep("tmSay(`${tmName(t)}: the lead is now ${m.who || 'machine ' + String(m.dev).slice(0, 4)}`)","tmSay(`${tmName(t)}: the lead is now ${m.who || tmMachLabel(t, m.dev) || 'machine ' + String(m.dev).slice(0, 4)}`)")
open(dst,'w',encoding='utf8').write(s); print('item 2 written',dst)
