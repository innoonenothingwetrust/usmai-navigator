#!/usr/bin/env python3
"""v708 (Jacques, Monday 7 Dec 2026, on the three points put to him with the pictures of v707):
   12:11, on "Actions": "It seems that, against a white background, all action terms can be color. And even the acronyms, because we
          have no contrast issue. On a black background, the acronyms and the numbers should always be USM colors, and any arrow or
          action term white."
   12:14, on "Blue ... In the list the blue codes are hard to read ... Say 'blue codes white' to change that": "yes"
   12:14, on "Say 'red everywhere' if you want it": "yes"     (red everywhere is the next step, v709; it is not in this build)
   usage: p708.py IN OUT      IN = proj/v707.html (test copy of 7 Dec), OUT = proj/v708.html

   THE RULE OF 12:11, where today's test copies had touched the colours: the card "About <icon>" of the right panel (v707) and the arrows
   of the canvas (v706).
   THE CARD "About", ON BLACK
   1. The sentence: the action terms are white (threatens, threatened, protects, secures, detects, corrects, resources, validates,
      reports, creates value, enables, operates, controls, verifies, asserts). v707 had given them the colour of their family.
      The names keep their colour (Value Code, Code, Data, Hardware gold; threat, code threat, Risk, Threat Vector red; Assurance
      Program orange; the blue names white, 21 and 29 Nov 2026). The numbers keep their colour.
   2. "It can link": the number of a line in its USM colour (the "1" of "1 creates value" too), the action and the arrow white, every
      code in its USM colour. v707 had given the action and the arrow the colour of the line.
   3. "blue codes white": in the card, the blue codes (SS, SPo, SPe, SPr, SA, SC, SD, SH, with their levels, and S*) are white on
      black, in the sentence and in the list. The blue numbers (3.1 ... 3.9.2) stay blue: "the numbers should always be USM colors".
   THE CARD "About", ON WHITE: "all action terms can be color. And even the acronyms"
   4. "It can link" (all in ink until now): a line takes the colour of its relationship, number, action and arrow (1.x gold, 2.x red,
      3.x blue, 4.x orange), and every code its own USM colour. The sentence is as in v707 (names, codes, numbers, actions in colour).
   THE ARROWS OF THE CANVAS, ON BLACK (v706: "Arrows are white across the board. Actions are white across the board")
   5. The number of an arrow is in its USM colour again ("1.1" gold, "2.1" red, "3.6" blue, "4.1" orange): "the acronyms and the
      numbers should always be USM colors". Its line, its head and its action stay white. (At 10:57 he had said "making the number and
      the action ... white"; v706 had made the number white.) The white background is unchanged.
   HOW: one more step in bAboutCol (the action terms and the blue codes of the sentence carry a mark: usm-act, usm-cb), and styles.
   No new button, no new text, nothing stored."""
import sys, json, re
IN, OUT = sys.argv[1], sys.argv[2]
s = open(IN, encoding='utf8').read(); assert '<!-- build v707 -->' in s and 'bAboutCol' in s and 'usm-act' not in s and 'usm-cb' not in s
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, f'{c} != {n} :: {a[:110]}'; s = s.replace(a, b)

# ---- the sentence of the card: the action terms and the blue codes carry a mark ----------------------------------------------------------
rep("    return side ? h.replace(/(^|[\\s(])(Code|Data|Hardware|enables|enabled|enable|operates|operated|controls|controlled)(?=[\\s,.;:)]|$)(?![^<]*>)/g, (m, a, w) => a + sp(side, w)) : h; }",
    "    if (side) h = h.replace(/(^|[\\s(])(Code|Data|Hardware|enables|enabled|enable|operates|operated|controls|controlled)(?=[\\s,.;:)]|$)(?![^<]*>)/g, (m, a, w) => a + sp(side, w));\n"
    "    /* v708 (Jacques, 7 Dec 2026, 12:11: 'On a black background, the acronyms and the numbers should always be USM colors, and any arrow or action term white'; 12:14: 'blue codes white': yes): the action terms of the sentence carry usm-act (white on black, in colour on white), the blue codes carry usm-cb (white on black, blue on white) */\n"
    "    return h.replace(/<span class=\"c-(gold|red|blue|orange)\">(threatens|threatened|protects|protected|resources|resourced|secures|secured|detects|detected|corrects|corrected|validates|reports|creates value|enables|enabled|enable|operates|operated|controls|controlled|verifies|asserts)<\\/span>/gi, '<span class=\"c-$1 usm-act\">$2</span>').replace(/<span class=\"c-blue\">((?:SS|SPo|SPe|SPr|SA|SC|SD|SH)(?:\\.\\d){0,2}|S\\*)<\\/span>/g, '<span class=\"c-blue usm-cb\">$1</span>'); }")
rep("/* v707: the line carries the family of its relationship (bd-cf-g|r|b|o): on black its number and its action take that colour */",
    "/* v707, v708: the line carries the family of its relationship (bd-cf-g|r|b|o): on white the line takes that colour, number, action and arrow; on black its number only, the action and the arrow are white (Jacques, 7 Dec 2026, 12:11) */")

# ---- the styles of the card ---------------------------------------------------------------------------------------------------------
ls = s.split('\n'); j = [k for k, l in enumerate(ls) if l.startswith('/* v707 (Jacques, 7 Dec 2026, on the card "About Value Code": "Threat should be red')]; assert len(j) == 1, j
j = j[0]; assert ls[j + 1].startswith(':root[data-theme="dark"] .bd-about .bd-def{--red-t:var(--red)}') and ls[j + 2].startswith('@media (prefers-color-scheme: dark){:root:not([data-theme="light"]) .bd-about .bd-def{--red-t:var(--red)}') and ls[j + 1].count('li.bd-cf-') == 3
F = (('g', 'gold'), ('r', 'red'), ('b', 'blue'), ('o', 'orange'))
BASE = ''.join('.bd-about .bd-can li.bd-cf-%s{color:var(--%s)}' % f for f in F) + ''.join('.bd-about .bd-can .usm-k.k-%s{color:var(--%s)}' % f for f in F)
R = lambda W: (W + ' .bd-about .bd-def{--red-t:var(--red)}' + W + ' .bd-about .bd-def .usm-act{color:#FFFFFF}' + W + ' .bd-about .bd-def .usm-cb{color:#FFFFFF!important}'
               + W + ' .bd-about .bd-can li{color:inherit}' + ''.join(W + ' .bd-about .bd-can li.bd-cf-%s > b{color:var(--%s)}' % f for f in F)
               + W + ' .bd-about .bd-can .usm-kw .usm-k.k-b{color:#FFFFFF!important}')
ls[j:j + 3] = ['/* v707, v708 (Jacques, 7 Dec 2026, on the card "About Value Code": 11:26 "Code data hardware should be gold. Threat should be red ... VA is white. It should be gold"; 12:11 "against a white background, all action terms can be color. And even the acronyms ... On a black background, the acronyms and the numbers should always be USM colors, and any arrow or action term white"; 12:14 "blue codes white": yes). The card About. On white, a line of "It can link" takes the colour of its relationship, number, action and arrow, and every code its own colour. On black: the red names of the sentence are red (elsewhere on black a red word in running text is still white: 28 Nov 2026), the action terms white; in the list the number and the codes in their colour, the action and the arrow white; the blue codes white, in the sentence and in the list (the blue numbers stay blue) */',
               BASE, R(':root[data-theme="dark"]'), '@media (prefers-color-scheme: dark){' + R(':root:not([data-theme="light"])') + '}']
s = '\n'.join(ls)

# ---- the arrows of the canvas on black: the number in its USM colour again -----------------------------------------------------------------
for W in (':root[data-theme="dark"]', ':root:not([data-theme="light"])'):
    rep(W + ' .bd-e .bd-lt:not(.bd-ev),' + W + ' .bd-e .bd-lt:not(.bd-ev) .usm-k{fill:#FFFFFF!important}', W + ' .bd-e .bd-lt:not(.bd-ev){fill:#FFFFFF!important}')
rep('on black every arrow drawn between USM icons is white, with its head and with its number and its action; the icons keep their USM colours. The white background is unchanged: there an arrow keeps the colour of its family */',
    'on black every arrow drawn between USM icons is white, with its head and its action; the icons keep their USM colours. The white background is unchanged: there an arrow keeps the colour of its family. v708 (12:11, "the acronyms and the numbers should always be USM colors, and any arrow or action term white"): the number of the arrow keeps its USM colour (v706 had made it white too) */')
assert s.count('.usm-k{fill:#FFFFFF!important}') == 0 and s.count('.bd-e .bd-lt:not(.bd-ev){fill:#FFFFFF!important}') == 2 and s.count('usm-act') == 4 and s.count('usm-cb') == 4, (s.count('usm-act'), s.count('usm-cb'))

# ---- the number -------------------------------------------------------------------------------------------------------------------
rep('>v707</span>', '>v708</span>'); rep('<!-- build v707 -->', '<!-- build v708 -->')
open(OUT, 'w', encoding='utf8').write(s); print('written', OUT, len(s.encode('utf8')), 'bytes')
