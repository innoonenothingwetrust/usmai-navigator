#!/usr/bin/env python3
"""v710 (Jacques, Monday 7 Dec 2026, 13:47, on '"blue numbers white" on black, or not: the blue numbers on the arrows (3.1, 3.6) are
   hard to read.': "yes")
   usage: p710.py IN OUT      IN = proj/v709.html (test copy of 7 Dec), OUT = proj/v710.html

   ON THE BLACK BACKGROUND ONLY: THE BLUE NUMBERS ARE WHITE.
   A relationship number of the blue family (3.1 ... 3.9.2) is white wherever the page writes it on black: on the arrows of the canvas
   and of every picture drawn with the canvas's code (the small pictures of the team models, the answer picture of a game, the BIA), in
   the PAE view, in the relationship lines of a PAE, in the checks of the canvas, in the lists of the Graph, and in the list "It can
   link" of the card About. The numbers of the three other families keep their USM colour (1.x gold, 2.x red, 4.x orange).
   HOW: the page already tags every number and every code it colours on black (usm-k k-g|k-r|k-b|k-o, v679). The tag of a NUMBER now
   also carries k-num, and one style writes the blue numbers (k-b k-num) in white on black.
   WHAT STAYS AS IT IS:
   - the blue codes outside the card About (SPo.1, SA, SD ... under an icon, in a list) are blue on black; in the card they are white
     since v708 ("blue codes white");
   - on a selected item (the light chip of the Graph's lists, a pressed button) the number is not on black: it keeps what it has today;
   - the white background: nothing changes.
   No new button, no new text, nothing stored."""
import sys, json, re
IN, OUT = sys.argv[1], sys.argv[2]
s = open(IN, encoding='utf8').read(); assert '<!-- build v709 -->' in s and 'k-num' not in s
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, f'{c} != {n} :: {a[:110]}'; s = s.replace(a, b)

# ---- 1. the tag of a number carries k-num ------------------------------------------------------------------------------------------------
rep("  const kTag = (e, f) => { e.classList.add('usm-k', 'k-' + f); };",
    "  const kTag = (e, f, n) => { e.classList.add('usm-k', 'k-' + f); if (n) e.classList.add('k-num'); };   /* v710 (Jacques, 7 Dec 2026: 'blue numbers white', on black): k-num marks a relationship number (3.6), apart from a code (SA) */")
rep("e.classList.remove('usm-k', 'k-g', 'k-r', 'k-b', 'k-o');", "e.classList.remove('usm-k', 'k-g', 'k-r', 'k-b', 'k-o', 'k-num');")
rep("if (!f || kSolid(e)) return; kTag(e, f); };", "if (!f || kSolid(e)) return; kTag(e, f, K_NUM.test(own)); };")
rep("k.setAttribute('class', 'usm-k k-' + (m[2] ? kFamN(tok) : kFamC(tok)));", "k.setAttribute('class', 'usm-k k-' + (m[2] ? kFamN(tok) + ' k-num' : kFamC(tok)));")

# ---- 2. the style: on black a blue number is white ---------------------------------------------------------------------------------------
ls = s.split('\n'); j = [k for k, l in enumerate(ls) if l.startswith('/* v709 (Jacques, 7 Dec 2026, 12:14: "red everywhere": yes')]; assert len(j) == 1, j
j = j[0]; assert ls[j + 1].startswith(':root[data-theme="dark"] .bd-fit.bd-delset,') and ls[j + 2].startswith('@media (prefers-color-scheme: dark){:root:not([data-theme="light"]) .bd-fit.bd-delset,')
SEL = ':is([aria-pressed="true"],[aria-selected="true"],.sc,.cur,.on)'          # a selected item: a light chip in the dark theme, not the black background
R = lambda W: W + ' .usm-k.k-b.k-num:not(' + SEL + ' *){color:#FFFFFF!important;fill:#FFFFFF!important}'
ls[j + 3:j + 3] = ['/* v710 (Jacques, 7 Dec 2026, 13:47: "blue numbers white" on black: yes; "the blue numbers on the arrows (3.1, 3.6) are hard to read"). On black a relationship number of the blue family (3.1 ... 3.9.2: usm-k k-b k-num) is white, wherever the page writes it: the arrows of the canvas and of the pictures drawn with its code, the PAE view, the relationship lines of a PAE, the checks, the lists of the Graph, the list "It can link". Not on a selected item (a light chip in the dark theme: the number is not on black there). The blue codes outside the card About stay blue. The white background is unchanged */',
                   R(':root[data-theme="dark"]'), '@media (prefers-color-scheme: dark){' + R(':root:not([data-theme="light"])') + '}']
s = '\n'.join(ls)
# the list "It can link" of the card About: the number of a 3.x line before the tag is set (v708 had it blue)
for W in (':root[data-theme="dark"]', ':root:not([data-theme="light"])'):
    rep(W + ' .bd-about .bd-can li.bd-cf-b > b{color:var(--blue)}', W + ' .bd-about .bd-can li.bd-cf-b > b{color:#FFFFFF}')
rep('the blue codes white, in the sentence and in the list (the blue numbers stay blue) */', 'the blue codes white, in the sentence and in the list (the blue numbers white too since v710) */')
assert s.count('.usm-k.k-b.k-num:not(') == 2 and s.count("'k-num'") == 2 and s.count("' k-num'") == 1 and s.count('li.bd-cf-b > b{color:#FFFFFF}') == 2

# ---- the number -------------------------------------------------------------------------------------------------------------------
rep('>v709</span>', '>v710</span>'); rep('<!-- build v709 -->', '<!-- build v710 -->')
open(OUT, 'w', encoding='utf8').write(s); print('written', OUT, len(s.encode('utf8')), 'bytes')
