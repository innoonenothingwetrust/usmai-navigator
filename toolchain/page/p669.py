#!/usr/bin/env python3
"""p669.py: v668 -> v669 (25 Nov 2026). Quiet update, page only, date lines not moved.
1. Leads list: the team, its state, the Release/Hold link and the "Assign the lead…" selector line up from row to row
   (Jacques, 12:46: "yes" to "I can align them in the next batch").
usage: python3 nav/p669.py proj/v668.html proj/v669.html"""
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:100]); s = s.replace(a, b)
END = '.gi .gl .gly{width:11px;height:11px;margin-right:6px;vertical-align:-1px}\n'
CSS = (':root .tmpop .tm-leadrow{display:grid;grid-template-columns:7.5em minmax(0,1fr) auto;column-gap:8px;row-gap:3px;align-items:center;margin:5px 0}'
       ':root .tmpop .tm-leadrow>span:first-child{grid-column:1;color:var(--ink)}'
       ':root .tmpop .tm-leadrow>span.gm-muted{grid-column:2;min-width:0}'
       ':root .tmpop .tm-leadrow>.lnk{grid-column:3;justify-self:end}'
       ':root .tmpop .tm-leadrow>select{grid-column:1 / -1;min-width:0;width:100%;max-width:none;margin:0}'
       ':root .tmpop.tm-wide .tm-leadrow{grid-template-columns:7.5em minmax(0,1fr) 5em 230px}'
       ':root .tmpop.tm-wide .tm-leadrow>select{grid-column:4;max-width:none}\n')
rep(END, END + CSS)

# 2. the explanations under the three lists fold away behind "How this works" (Jacques, 12:45 and 12:47:
#    "Is all that text at the bottom necessary?" / "Can that paragraph at the end be a pop-up? ... Maybe it opens up")
import json
HOW = lambda inner: '<details class="tm-how"><summary>How this works</summary>' + inner + '</details>'
A1 = '<p class="gm-muted">The first machine to join a team is its lead and the only writer of the team project, unless you hold the team first: then the lead is taken on purpose, with “Take the lead”. You can assign the lead to any laptop that has joined the team, and a lead can hand over to a teammate from its own Team box. Members on their own laptops work in sandboxes and propose.</p>'
rep(A1 + '</details>', HOW(A1) + '</details>')
A2 = '<p class="gm-muted" style="margin:6px 0 0;font-size:12px">An account you assign is on that team in every browser, locked, with no code. Not assigned: the account chooses its team itself and can change it.</p>'
rep(A2 + '</details>', HOW(A2) + '</details>')
A3 = '<p class="gm-muted" style="margin:6px 0 0;font-size:12px">Each machine answers “What color are you?” in its own Team box. What you set here wins. TA: that machine follows its team read-only.</p><p class="gm-muted" style="margin:6px 0 0;font-size:12px">A machine is named by its team, its color and its number in that color, in the order the machines joined. The time is when it last opened the Navigator.</p>'
rep(A3, HOW(A3))
CSS2 = (':root .tmpop details.tm-how{margin:6px 0 0}:root .tmpop details.tm-how>summary{font-size:12px;color:var(--muted);cursor:pointer;width:max-content;max-width:100%}'
        ':root .tmpop details.tm-how>p{margin:4px 0 0!important;font-size:12px}\n')
rep(END, END + CSS2)
ls = s.split('\n'); jl = [n for n, l in enumerate(ls) if l.startswith('  const J = {')][0]; J = json.loads(ls[jl][len('  const J = '):-1])
if 'How this works' not in J: J['How this works'] = '使い方'
ls[jl] = '  const J = ' + json.dumps(J, ensure_ascii=False) + ';'; s = '\n'.join(ls)


# 3. machine names carry the number of the team: "Gold 8-1", "Machine 8-2", "TA 8" (Jacques, 12:49: "Team 8, it should be
#    machine 8-1, machine 8-2, machine 8-3, so we can see what team it belongs to just by its name")
rep("return k === 'ta' ? (G.length > 1 ? 'TA ' + i : 'TA') : k ? COLN[k] + ' ' + i : 'Machine ' + i; }",
    "const tn = TEAMS.indexOf(t) + 1; return k === 'ta' ? (G.length > 1 ? 'TA ' + tn + '-' + i : 'TA ' + tn) : k ? COLN[k] + ' ' + tn + '-' + i : 'Machine ' + tn + '-' + i; }")
rep("A machine is named by its team, its color and its number in that color, in the order the machines joined. The time is when it last opened the Navigator.",
    "A machine is named by its color, the number of its team and its number in that color, in the order the machines joined: Gold 8-1. The time is when it last opened the Navigator.", 2)
ls = s.split('\n'); jl = [n for n, l in enumerate(ls) if l.startswith('  const J = {')][0]; J = json.loads(ls[jl][len('  const J = '):-1])
OLDK = "A machine is named by its team, its color and its number in that color, in the order the machines joined. The time is when it last opened the Navigator."
J.pop(OLDK, None)
J["A machine is named by its color, the number of its team and its number in that color, in the order the machines joined: Gold 8-1. The time is when it last opened the Navigator."] = "マシンの名前は、色、チームの番号、その色の中での番号（参加順）で決まります（例：ゴールド 8-1）。時刻は、最後にナビゲーターを開いた時です。"
ls[jl] = '  const J = ' + json.dumps(J, ensure_ascii=False) + ';'
pl = [n for n, l in enumerate(ls) if l.startswith('  const P = [')][0]; tail = '].map(([r, t]) => [new RegExp(r), t]);'
PAT = [["^Gold (\\d+)-(\\d+)$", "ゴールド $1-$2"], ["^Red (\\d+)-(\\d+)$", "レッド $1-$2"], ["^Blue (\\d+)-(\\d+)$", "ブルー $1-$2"], ["^Orange (\\d+)-(\\d+)$", "オレンジ $1-$2"], ["^TA (\\d+)-(\\d+)$", "TA $1-$2"], ["^Machine (\\d+)-(\\d+)$", "マシン $1-$2"]]
ls[pl] = ls[pl][:-len(tail)] + ',' + ','.join(json.dumps(x, ensure_ascii=False) for x in PAT) + tail
s = '\n'.join(ls)

# 4. the three lists read as lists, not as a terminal: the page's own type, a readable size, and each team as a shaded heading
#    (Jacques, 12:49: "it seems DOS-like ... small text ... Highlight the Team 1, Team 2, Team 3, because I get lost")
CSS3 = (':root .tmpop details.wb-fws>summary{font:600 13.5px var(--f-body);color:var(--ink);padding:5px 0;cursor:pointer}'
        ':root .tmpop .tm-nm,:root .tmpop .tm-nm span,:root .tmpop .tm-ac>span,:root .tmpop .tm-leadrow span{font-family:var(--f-body);font-size:13px;letter-spacing:0}'
        ':root .tmpop .tm-colt{margin:10px 0 4px;padding:5px 9px;border-radius:6px;background:var(--bt);color:var(--ink);font:600 13.5px var(--f-body)}'
        ':root .tmpop .tm-colt b{font-weight:700}'
        ':root .tmpop .tm-colsd .tm-ac{margin:5px 0 0 9px}'
        ':root .tmpop .tm-leadrow>span:first-child{font-weight:600}'
        ':root .tmpop .tm-colsd .tm-ac .tm-fg{flex:0 0 44px;text-align:right}:root .tmpop .tm-colsd .tm-ac select:last-child{margin-right:52px}'
        ':root .tmpop .tm-ac>span .tm-ml{font-weight:700}\n')
rep(END, END + CSS3)


# 5. machine names in the USM colours (Jacques, 14:31: "Feel free to color them with the USM colors. That goes for any other aspect of the teams")
#    A coloured machine name is a chip in the exact colour, with black ink on gold and orange and white ink on red and blue,
#    the same on both backgrounds. A machine with no colour, and a TA machine, stay plain ink. The round dot is then redundant in the list.
rep("  function tmMachName(t, dev){", "  function tmMachChip(t, dev){ const l = tmMachLabel(t, dev); if (!l) return ''; const x = tmSeatsOf(t).find(z => z.dev === dev), k = x ? tmMachKind(x) : ''; return `<b class=\"tm-ml${COLS.includes(k) ? ' tm-chip c-' + k : ''}\">${esc(l)}</b>`; }\n  function tmMachName(t, dev){")
rep("""<b class="tm-ml">${esc(tmMachLabel(t, x.dev))}</b> · <b>""", """${tmMachChip(t, x.dev)} · <b>""")
rep("""${tmMachLabel(t, L.dev) ? '<span>' + esc(tmMachLabel(t, L.dev)) + '</span> · ' : ''}""", """${tmMachLabel(t, L.dev) ? tmMachChip(t, L.dev) + ' · ' : ''}""")
rep("""<b>${esc(tmName(bTeam))} <span>${esc(tmMachLabel(bTeam, DEV))}</span></b>""", """<b>${esc(tmName(bTeam))}</b> ${tmMachChip(bTeam, DEV)}""")
CSS5 = (':root .tm-ml.tm-chip{display:inline-block;padding:0 7px;border-radius:5px;line-height:1.55;font-weight:700;letter-spacing:0}'
        ':root .tm-ml.tm-chip.c-gold{background:#FFC000;color:#000}:root .tm-ml.tm-chip.c-orange{background:#FF9900;color:#000}'
        ':root .tm-ml.tm-chip.c-red{background:#C00000;color:#fff}:root .tm-ml.tm-chip.c-blue{background:#0000FF;color:#fff}'
        ':root .tmpop .tm-colsd .tm-ac .tm-dot{display:none}:root .tmpop .tm-leadrow .tm-ml{font-family:var(--f-body);font-size:13px}\n')
rep(END, END + CSS5)

assert s.count('<!-- build v668 -->') == 1; s = s.replace('<!-- build v668 -->', '<!-- build v669 -->')
open(dst, 'w', encoding='utf8').write(s); print('written', dst)
