#!/usr/bin/env python3
"""v711 (Jacques, Monday 7 Dec 2026, 16:29, an hour after v710 was published and locked: "What if I say I think the white lines across the
   board is a bad idea? Because then I just get a huge amount of white lines. I can't even tell which ones are threat lines and protection
   lines, so I think we have to go back to USM colored lines.")
   usage: p711.py IN OUT      IN = proj/v710.html (published 7 Dec 2026, 15:16), OUT = proj/v711.html

   ON THE BLACK BACKGROUND ONLY: THE LINES ARE IN THEIR USM COLOUR AGAIN.
   1. An arrow drawn between USM icons has the colour of its family again, its line and its head (1.x gold, 2.x red, 3.x blue, 4.x orange;
      an arrow of structure as before): the canvas of the project and of Build in every phase, the canvases of the games, the pictures of
      a team's model, the BIA's picture of the model, a PAE drawn as a model (the answer of a game). As on the white background, and as
      on black until v704.
   2. The connectors of the PAE view (the thin lines that join the icons of a PAE in Expressions and in the Graph) have their colour
      again: 2.x red, 3.x blue, 4.x orange. On black they are drawn at full strength and slightly thicker (16:39: "Would a slightly
      thicker line also help"; shown five ways, A to E; 16:42: "d" = slightly thicker and full strength): blue and orange 2 px
      (1.4 on white), red 2.6 px (2 on white), and no transparency (on white 45%, 55% and 70% of the colour, unchanged). At part
      strength the blue one could hardly be seen on black; at full strength the three are the exact USM blue, red and orange.
   WHAT STAYS OF 7 DECEMBER, on black: the action of an arrow is white (12:11: "any ... action term white"); the number of an arrow is in
   its USM colour, the blue numbers white (13:47); red words are red; the action terms of a sentence are white; the card About.
   THE WHITE BACKGROUND IS UNCHANGED.
   HOW: styles only. The three pieces of style that made lines white on black leave the page: of v706 the stroke of the arrow's line
   and the fill of the five arrowheads; of v709 the stroke of the PAE view's connectors. One style is added, for point 2: on black
   the width and the full strength of the PAE view's connectors. Each is written twice in the page (the black theme chosen in the
   page; the form for a black theme taken from the system). No code, no text, nothing stored."""
import sys
IN, OUT = sys.argv[1], sys.argv[2]
s = open(IN, encoding='utf8').read(); assert '<!-- build v710 -->' in s and 'v711' not in s
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, f'{c} != {n} :: {a[:110]}'; s = s.replace(a, b)
for W in (':root[data-theme="dark"]', ':root:not([data-theme="light"])'):
    A = W + ' .bd-e .bd-lt:not(.bd-ev){fill:#FFFFFF!important}'                  # stays: the action of an arrow is white on black
    rep(W + ' .bd-e > path:not(.bd-eh){stroke:#FFFFFF!important}' + W + ' marker[id^="bdm-"] > path{fill:#FFFFFF!important}' + A, A)
    rep(W + ' svg.pv .pv-e{stroke:#FFFFFF}', '')
assert s.count('stroke:#FFFFFF!important') == 0 and s.count('marker[id^="bdm-"] > path{fill:#FFFFFF') == 0 and s.count('.pv-e{stroke:#FFFFFF}') == 0 and s.count('.bd-e .bd-lt:not(.bd-ev){fill:#FFFFFF!important}') == 2
ls = s.split('\n'); j = [k for k, l in enumerate(ls) if l.startswith('/* v710 (Jacques, 7 Dec 2026, 13:47: "blue numbers white" on black: yes')]; assert len(j) == 1, j
j = j[0]; assert ls[j + 1].startswith(':root[data-theme="dark"] .usm-k.k-b.k-num:not(') and ls[j + 2].startswith('@media (prefers-color-scheme: dark){:root:not([data-theme="light"]) .usm-k.k-b.k-num:not(')
PV = lambda W: W + ' svg.pv .pv-eb,' + W + ' svg.pv .pv-eo{stroke-width:2px}' + W + ' svg.pv .pv-er{stroke-width:2.6px}' + W + ' svg.pv .pv-e{stroke-opacity:1}'
ls[j + 3:j + 3] = ['/* v711 (Jacques, 7 Dec 2026, 16:29: "the white lines across the board is a bad idea ... I can\'t even tell which ones are threat lines and protection lines, so I think we have to go back to USM colored lines"). On black the line and the head of an arrow, and the connectors of the PAE view, are in the colour of their family again, as on white: the styles that made them white are taken out of the two lines of v706 and of the two lines of v709 (no style is added). What stays on black: the action of an arrow is white, its number is in its USM colour, the blue numbers white. 16:42, "d": on black the connectors of the PAE view are slightly thicker (blue and orange 2 px, red 2.6 px) and at full strength: at 45% the blue one could hardly be seen. The white background is unchanged */',
                   PV(':root[data-theme="dark"]'), '@media (prefers-color-scheme: dark){' + PV(':root:not([data-theme="light"])') + '}']
s = '\n'.join(ls)
assert s.count('svg.pv .pv-e{stroke-opacity:1}') == 2 and s.count('svg.pv .pv-er{stroke-width:2.6px}') == 2 and s.count('svg.pv .pv-eo{stroke-width:2px}') == 2
# ---- the number -------------------------------------------------------------------------------------------------------------------
rep('>v710</span>', '>v711</span>'); rep('<!-- build v710 -->', '<!-- build v711 -->')
open(OUT, 'w', encoding='utf8').write(s); print('written', OUT, len(s.encode('utf8')), 'bytes')
