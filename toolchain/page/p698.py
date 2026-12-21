#!/usr/bin/env python3
"""v698 (Jacques, 3 Dec 2026 11:08: 'a full review, top to bottom, left, right … in the white background, when you generate a red
   banner, the button was white and the text was white'; 11:09 'This is where the take the lead button is'): what the review found
   and could be put right without changing how anything works. Appearance and Japanese only.
   The review: tests/audit698.py (the trainer's walk, 68 views) and tests/audit698_roles.py (49 states: trainer, lead, member, a
   team with no lead, TA, judge; proposals, a race, the Scoreboard, Day 4), each on white and black, in English and Japanese,
   scanned by tests/audit_js.py for lettering that cannot be read, lettering that is cut, colours, and English left in the Japanese.
   1. 'Take the lead' (the red line 'No lead' of a team with no lead machine): on the white background its lettering was white on
      a pale grey button (contrast 1.17). The red line gives white to everything inside it and the button took it. Now the button's
      lettering is the page's ink colour (black on white, white on black).
   2. 'Actual size' (the canvas, after 'See everything'): white on pale grey on white, black on dark grey on black. Its 'on' look
      (the page's selected colours) lost its background to the general rule for buttons. Now it has both colours of the 'on' look.
   3. Day 4 Review (every team) and Scores (trainer): an empty band above the view, up to about 200 px, with a thin line at the
      left, whenever the view was shorter than the window. Since v695 these views hide the icon panel (body.bd-noleft), but the
      divider between panel and view stayed (an older rule displays it with !important) and took a row of its own. Now it is
      hidden with the panel.
   4. Trainer's Team window: after a label such as 'Machine 5-1' the word LEAD was cut to 'LE…'. The first column of a machine
      line is wider (8.6em to 11em, wide layout).
   5. Japanese: the Day 4 sheet kept 'Our sheet · Value' (and the four other passes), '← Value', 'Close →', 'Projection into a
      regulation'; the view of a team's project kept 'Their PAE, read in order', 'Their project notes', '← All teams', 'Clear their
      project', 'Work as Team 1'; the feedback table kept 'Average'. The status button was cut by a few pixels in Japanese
      ('チーム 1 · メンバー · サンドボックス'). 6 entries, 4 patterns (my translation, with the words of the lexicon), one width.
   6. Trainer's Team window: the line 'Lead' of a team showed the name the lead machine had when it took the lead (often none:
      '—'), while the team's heading and the machine's own line showed the name typed since. Both now show the machine's present
      name first, then the name kept with the lead, then the machine's code (heading) or a dash (line).
   Second part of the review (the views the two walks had not reached: the Scoreboard with scores, the Day 4 round after the lock,
   the Graph's Network picture, a question in a notebook, an opened Compliance statement, the icon key):
   7. The icon key (top right) on the black background: 'Open full size' was pale grey on the white card of the legend (contrast
      1.17). The card is white on both backgrounds; its link and its sub-title now keep the colours of the white background.
   8. Day 4, what a team reads after the lock ('What the other teams wrote about our presentation'): the pass names were coloured
      by the general colouring of USM words: Value gold, Threat red, Security blue, but Validation and Close grey, and no colour
      at all in Japanese. They now use the colours of the trainer's Scores view (rvPH): gold, red, blue, orange, and the page's
      ink for Close, in both languages.
   9. The same heading said '1 sheets'. Now '1 sheet'.
   10. After the lock a team still read 'The trainer has not named the performing team yet · locked', the three steps ('1 · Open
      the presenting team …') and 'Waiting for the trainer to name the presenting team.' Now: 'The round is locked', no steps, no
      waiting line. With a team still named, the line stays 'Performing now: Team n · locked'.
   11. Japanese: 'Answer' and 'An empty table.' (a notebook of the Workbench), 'sheet', 'The round is locked'.
   No new button, no database operation, no stored value. What a team machine shows after the lock changes (10); nothing else
   changes in what the tool does.
   usage: p698.py v697.html v698.html [version]"""
import sys, json
src, dst = sys.argv[1:3]; V = sys.argv[3] if len(sys.argv) > 3 else 'v698'
s = open(src, encoding='utf8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, f'{c} != {n} :: {a[:100]}'; s = s.replace(a, b)

CSS = '''/* v698 (3 Dec 2026, the full review): lettering that could not be read, an empty band, a cut word */
.tm-band .btn{color:var(--ink)}
.bd-fits .bd-fit.on:not([aria-pressed="true"]):not(:disabled):not(.qa){background:var(--sel);color:var(--sel-fg)}
body.bd-noleft .app>.appsplit{display:none!important}
html[lang="ja"] .tmhud{max-width:40ch}
.lbx .lbx-h a{color:#111}
.lbx .lbx-h .gm-muted{color:#5F5F5F}
'''
i = s.index('</style>'); s = s[:i] + CSS + s[i:]
rep(':root .tmpop.tm-wide .tm-roster :is(.tm-rmach,.tm-racct,.tm-leadrow){grid-template-columns:8.6em minmax(9em,1fr) 5.6em 5.4em 8.4em 190px 5.6em 3.6em}',
    ':root .tmpop.tm-wide .tm-roster :is(.tm-rmach,.tm-racct,.tm-leadrow){grid-template-columns:11em minmax(9em,1fr) 5.6em 5.4em 8.4em 190px 5.6em 3.6em}')

# ---- 6. the lead's name: the same in the heading and in the line 'Lead' (ld is the lead machine's own line in the list, L the record of the lead)
rep('<span class="tm-g5">${ld ? `<span>lead</span> <b>${esc(ld.who || String(ld.dev).slice(0, 4))}</b>`', '<span class="tm-g5">${ld ? `<span>lead</span> <b>${esc(ld.who || L.who || String(ld.dev).slice(0, 4))}</b>`')
rep("<span class=\"tm-c2\">${esc(L.who || '—')}</span><i class=\"tm-sep\"> · </i><span class=\"tm-c3\">${esc(String(L.dev).slice(0, 4))}</span>", "<span class=\"tm-c2\">${esc((ld && ld.who) || L.who || '—')}</span><i class=\"tm-sep\"> · </i><span class=\"tm-c3\">${esc(String(L.dev).slice(0, 4))}</span>")

# ---- 8. the pass names of the feedback a team reads after the lock: the colours of the trainer's Scores view, in both languages
rep("return `<tr><th>${usmColor(esc(p))}</th><td><b>${f1(avg(L.map(d => (+d.scores[k * 3] || 0)", "return `<tr><th>${rvPH(k)}</th><td><b>${f1(avg(L.map(d => (+d.scores[k * 3] || 0)")
# ---- 9. '1 sheets'
rep('<span class="gm-muted">· <b>${L.length}</b> <span>sheets</span> · <b>${f1(avg(L.map(d => +d.total || 0)))}</b> / 75</span>', '<span class="gm-muted">· <b>${L.length}</b> <span>${L.length === 1 ? \'sheet\' : \'sheets\'}</span> · <b>${f1(avg(L.map(d => +d.total || 0)))}</b> / 75</span>')
# ---- 10. after the lock: the line of the round, no steps, no waiting line
rep("${perf.length ? 'Performing now: ' + perf.map(tmName).map(esc).join(' and ') : 'The trainer has not named the performing team yet'}${rvLocked() ? ' · locked' : ''}",
    "${perf.length ? 'Performing now: ' + perf.map(tmName).map(esc).join(' and ') + (rvLocked() ? ' · locked' : '') : rvLocked() ? 'The round is locked' : 'The trainer has not named the performing team yet'}")
rep('return `${rvRoundBar()}${rvShowHtml(false)}${rvFeedbackHtml()}${d4 ? steps4 : steps + nameRow}<div class="bd-board">', 'return `${rvRoundBar()}${rvShowHtml(false)}${rvFeedbackHtml()}${d4 ? (rvLocked() ? \'\' : steps4) : steps + nameRow}<div class="bd-board">')
rep("${perf.length ? '' : `<p class=\"gm-muted\">${d4 ? 'Waiting for the trainer to name the presenting team.' : 'Waiting for the trainer to name the performing team.'}</p>`}</div>`; }",
    "${perf.length || rvLocked() ? '' : `<p class=\"gm-muted\">${d4 ? 'Waiting for the trainer to name the presenting team.' : 'Waiting for the trainer to name the performing team.'}</p>`}</div>`; }")

# ---- Japanese
ls = s.split('\n'); j = [k for k, l in enumerate(ls) if l.startswith('  const J = {')]; assert len(j) == 1; j = j[0]
PT = '.map(([r, t]) => [new RegExp(r), t]);'; assert ls[j + 1].startswith('  const P = [') and ls[j + 1].endswith(PT)
J = json.loads(ls[j][len('  const J = '):-1]); P = json.loads(ls[j + 1][len('  const P = '):-len(PT)])
NEW = {
 'Projection into a regulation': '規制への射影',
 'Their PAE, read in order': '相手のPAE（順に読む）',
 'Their project notes': '相手のプロジェクトのノート',
 '← All teams': '← 全チーム',
 'Average': '平均',
 'Clear their project': '相手のプロジェクトを消去',
 'Answer': '回答',
 'An empty table.': '空のテーブルです。',
 'sheet': 'シート',
 'The round is locked': 'ラウンドは締め切り済み',
}
for k, v in NEW.items(): assert k not in J, k; J[k] = v
PN = [['^Our sheet · (Value|Threat|Security|Validation|Close)$', '私たちのシート · $T1'],
      ['^← (Value|Threat|Security|Validation|Close)$', '← $T1'],
      ['^(Value|Threat|Security|Validation|Close) →$', '$T1 →'],
      ['^Work as (.+)$', '$T1 として作業']]
for r, t in PN: assert all(x[0] != r for x in P), r; P.append([r, t])
ls[j] = '  const J = ' + json.dumps(J, ensure_ascii=False) + ';'; ls[j + 1] = '  const P = ' + json.dumps(P, ensure_ascii=False) + PT
s = '\n'.join(ls); print('J added', len(NEW), 'P added', len(PN))
rep('>v697</span>', '>' + V + '</span>'); rep('<!-- build v697 -->', '<!-- build ' + V + ' -->')
open(dst, 'w', encoding='utf8').write(s); print('ok', len(s))
