#!/usr/bin/env python3
"""v709 (Jacques, Monday 7 Dec 2026, 12:14, on "Red words are red in this card only. In the other panels they stay white on black, as
   today. Say 'red everywhere' if you want it": "yes"; with his rule of 12:11: "On a black background, the acronyms and the numbers
   should always be USM colors, and any arrow or action term white.")
   usage: p709.py IN OUT      IN = proj/v708.html (test copy of 7 Dec), OUT = proj/v709.html

   ON THE BLACK BACKGROUND ONLY, IN THE OTHER PANELS (the card "About" and the arrows of the canvas follow the rule since v708).
   1. RED EVERYWHERE. A red USM word is red, where it was written in white since v679 (28 Nov 2026: "The words stay white, the number
      has the color"): the name under a threat icon of the canvas, the label THREAT of its zone, the word Threat before a threat in the
      Threat Registry, the threat and source tags of a PAE, the red words of a sentence (risk, threat, threats, threat classes ...),
      "Inherent risk" in the BIA, "malicious" in the games, the red "inferred" mark. How: the page's colour for red text (--red-t) is
      the USM red on black again, as it always was on white. What stays white on black, as today:
      - the Delete button of the canvas, which uses that colour and is not a USM word;
      - the two red tags of a PAE (Threat ..., Source ...): red text on their dark red chip cannot be read;
      - the action of the relationship label of the PAE view ("2.2 threatens SPr": the number red, the code blue, "threatens" white).
   2. THE ACTION TERMS OF A SENTENCE ARE WHITE (they would have turned red with point 1: threatens, threatened). usmColor, which colours
      the USM words of every sentence of the page, now marks the action terms (usm-act): threatens, threatened, protects, protected,
      resources, resourced, secures, secured, detects, detected, corrects, corrected, validates, reports, creates value. On black they
      are white; "validates", "reports" (orange) and "creates value" (gold) were in colour there. On white nothing changes: they keep
      their colour. Inside a title they keep their colour on black too (1 Dec 2026: "Adopt the USM colors, no exception on the titles").
   3. THE CONNECTORS OF THE PAE VIEW (the thin lines that join the icons of a PAE in Expressions and in the Graph: 2.x red, 3.x blue,
      4.x orange) are white on black: "any arrow ... white". The blue one could hardly be seen.
   The white background is unchanged. No new button, no new text, nothing stored."""
import sys, json, re
IN, OUT = sys.argv[1], sys.argv[2]
s = open(IN, encoding='utf8').read(); assert '<!-- build v708 -->' in s and 'USM_ACT' not in s and s.count('usm-act') == 4
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, f'{c} != {n} :: {a[:110]}'; s = s.replace(a, b)

# ---- 2. usmColor marks the action terms ---------------------------------------------------------------------------------------------------
rep("return esc(s).replace(USM_RX, m => `<span class=\"c-${usmTokCol(m)}\">${m}</span>`); }",
    "return esc(s).replace(USM_RX, m => `<span class=\"c-${usmTokCol(m)}${USM_ACT.test(m) ? ' usm-act' : ''}\">${m}</span>`); }\n"
    "  /* v709 (Jacques, 7 Dec 2026, 12:11: 'On a black background, the acronyms and the numbers should always be USM colors, and any arrow or action term white'): the action terms among the USM words of a sentence carry usm-act: white on black, in their colour on white */\n"
    "  var USM_ACT = /^(?:threatens|threatened|protects|protected|resources|resourced|secures|secured|detects|detected|corrects|corrected|validates|reports|creates value)$/i;")

# ---- 1. red everywhere on black; the two uses that are not USM words stay white ----------------------------------------------------------------
rep('{--red-t:#FFFFFF}', '{--red-t:var(--red)}', 2)
ls = s.split('\n'); j = [k for k, l in enumerate(ls) if l.startswith('/* v707, v708 (Jacques, 7 Dec 2026, on the card "About Value Code": 11:26')]; assert len(j) == 1, j
j = j[0]; assert ls[j + 2].startswith(':root[data-theme="dark"] .bd-about .bd-def{--red-t:var(--red)}') and ls[j + 3].startswith('@media (prefers-color-scheme: dark){:root:not([data-theme="light"]) .bd-about .bd-def{--red-t:var(--red)}')
TIT = ':is(h1,h2,h3,h4,h5,h6,.layer-h,.fam-h,.ggh,.rg-h,.wb-gh-r,.wb-gh-b,.bia-t th,.map thead .fam,.map tr.gh)'
assert s.count(TIT + '{--red-t:var(--red);--blue-t:var(--blue)}') == 1          # the list of the titles of the rule of 1 Dec 2026, as the page writes it
R = lambda W: (W + ' .bd-fit.bd-delset,' + W + ' .tag.tq-r,' + W + ' .tag.tq-s,' + W + ' svg.pv .pv-rel{--red-t:#FFFFFF}' + W + ' .usm-act:not(' + TIT + ' *){color:#FFFFFF}' + W + ' svg.pv .pv-e{stroke:#FFFFFF}')
ls[j + 4:j + 4] = ['/* v709 (Jacques, 7 Dec 2026, 12:14: "red everywhere": yes; 12:11: "any arrow or action term white"). On black a red USM word is red in every panel: the white that v679 gave to red text on black (28 Nov 2026) is taken back, where the rule that makes it red on black now stands (--red-t). These stay white on black: the Delete button of the canvas (not a USM word), the two red tags of a PAE (red on their dark red chip cannot be read), the action of the relationship label of the PAE view. The action terms of a sentence (usm-act) are white on black, except inside a title (1 Dec 2026: every title keeps its USM colours). The connectors of the PAE view are white on black */',
                   R(':root[data-theme="dark"]'), '@media (prefers-color-scheme: dark){' + R(':root:not([data-theme="light"])') + '}']
s = '\n'.join(ls)
# the card About had its own two rules for these (v707, v708): they now say the same as the rules of the page and are taken out
for W in (':root[data-theme="dark"]', ':root:not([data-theme="light"])'):
    rep(W + ' .bd-about .bd-def{--red-t:var(--red)}' + W + ' .bd-about .bd-def .usm-act{color:#FFFFFF}', '')
rep('On black: the red names of the sentence are red (elsewhere on black a red word in running text is still white: 28 Nov 2026), the action terms white; in the list',
    'On black: the red names of the sentence are red and the action terms white (in every panel since v709); in the list')
assert s.count('--red-t:#FFFFFF') == 2 and s.count('.usm-act') == 2 and s.count('svg.pv .pv-e{stroke:#FFFFFF}') == 2, (s.count('--red-t:#FFFFFF'), s.count('.usm-act'))

# ---- the number -------------------------------------------------------------------------------------------------------------------
rep('>v708</span>', '>v709</span>'); rep('<!-- build v708 -->', '<!-- build v709 -->')
open(OUT, 'w', encoding='utf8').write(s); print('written', OUT, len(s.encode('utf8')), 'bytes')
