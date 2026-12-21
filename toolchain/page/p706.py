#!/usr/bin/env python3
"""v706 (Jacques, Monday 7 Dec 2026, 10:57, working on the canvas of his project on the black background):
   "What about making the number and the action control enable all those things to be white? Even the arrows between gold things could
    be white. And that could go across all phases to improve clarity on a black background. Stick with the icons exactly where they are.
    Arrows are white across the board. Actions are white across the board. That would really pop out because I'm having a challenge
    looking at them."
   usage: p706.py IN OUT      IN = proj/v705.html (test copy of 7 Dec), OUT = proj/v706.html

   ON THE BLACK BACKGROUND ONLY: every arrow drawn between USM icons is white: its line, its head, and its words (the number of the
   relationship and its action: "1.1 Enable", "2.1 Threaten", "3.6 Secure", "4.1 Validate", "Decomposes into" ...). The icons keep their
   USM colours and their places. This is everywhere the page draws icons and arrows with the canvas's own drawing code: the canvas of the
   project and of Build in every phase (value, threat, security, assurance), the canvases of the games, the pictures of a team's model
   (the trainer's view of every team's project, the BIA's picture of the model), a PAE drawn as a model (the answer of a game).
   THE WHITE BACKGROUND IS UNCHANGED: there an arrow and its words keep the colour of their family (gold, red, blue, orange).
   What it sets aside, on black, for these arrows: 21 Nov 2026 ("the numbers in front of names, icons, dots, lines and arrows stay blue")
   and 28 Nov 2026 ("The words stay white, the number has the color"). On black the family of an arrow is then read from its number
   (1.x value, 2.x threat, 3.x security, 4.x assurance) and from the icons at its two ends, no longer from its colour.
   HOW: styles only. Three rules, written twice as the page writes every rule for black (the black theme chosen in the page; and the
   form for a black theme taken from the system, which the page never uses: it is white unless black is chosen): the stroke
   of the arrow's line, the fill of the five arrowheads (the markers bdm-g, bdm-r, bdm-b, bdm-o, bdm-m), the fill of the words and of
   the number inside them. No code, no text, nothing stored. The version."""
import sys, json, re
IN, OUT = sys.argv[1], sys.argv[2]
s = open(IN, encoding='utf8').read(); assert '<!-- build v705 -->' in s and 'bIssKeep' in s and 'v706' not in s
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, f'{c} != {n} :: {a[:110]}'; s = s.replace(a, b)
ls = s.split('\n')
j = [k for k, l in enumerate(ls) if l.startswith('@media (prefers-color-scheme: dark){:root:not([data-theme="light"]) .usm-k.k-r{color:var(--red)!important;fill:var(--red)!important}')]; assert len(j) == 1, j
assert ls[j[0] - 1].startswith(':root[data-theme="dark"] .usm-k.k-r{') and ls[j[0] - 3].startswith('/* v679: on the black background the relationship numbers and the type codes keep their USM colour')
R = lambda W: (W + ' .bd-e > path:not(.bd-eh){stroke:#FFFFFF!important}' + W + ' marker[id^="bdm-"] > path{fill:#FFFFFF!important}'
               + W + ' .bd-e .bd-lt:not(.bd-ev),' + W + ' .bd-e .bd-lt:not(.bd-ev) .usm-k{fill:#FFFFFF!important}')
NEW = ['/* v706 (Jacques, 7 Dec 2026: "Arrows are white across the board. Actions are white across the board ... Stick with the icons exactly where they are", on the black background): on black every arrow drawn between USM icons is white, with its head and with its number and its action; the icons keep their USM colours. The white background is unchanged: there an arrow keeps the colour of its family */',
       R(':root[data-theme="dark"]'),
       '@media (prefers-color-scheme: dark){' + R(':root:not([data-theme="light"])') + '}']
ls[j[0] + 1:j[0] + 1] = NEW; s = '\n'.join(ls)
assert s.count('.bd-e > path:not(.bd-eh){stroke:#FFFFFF!important}') == 2 and s.count('marker[id^="bdm-"] > path{fill:#FFFFFF!important}') == 2
# ---- the number -------------------------------------------------------------------------------------------------------------------
rep('>v705</span>', '>v706</span>'); rep('<!-- build v705 -->', '<!-- build v706 -->')
open(OUT, 'w', encoding='utf8').write(s); print('written', OUT, len(s.encode('utf8')), 'bytes')
