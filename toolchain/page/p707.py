#!/usr/bin/env python3
"""v707 (Jacques, Monday 7 Dec 2026, 11:26, looking at the card "About Value Code" in the right panel of the canvas, black background):
   "If I look at the image that's open in the right panel, midway down, value code, the coloring is very inconsistent. Code data
    hardware should be gold. Threat should be red. And where it says it can link, 1.1 is gold, enabled is white, VA is white. It should
    be gold. All those things, VPE, VOP, what is VOP and VTL? Controllers and operators? But there's a whole bunch of USM inconsistent."
   usage: p707.py IN OUT      IN = proj/v706.html (test copy of 7 Dec), OUT = proj/v707.html

   ONLY THE CARD "About <icon>" of the right panel of the canvas (the project and Build): its sentence and its list "It can link".
   THE SENTENCE (both backgrounds; not in Japanese, where the sentence stays whole so that the dictionary can translate it, as before):
   1. "Code data hardware should be gold": a name is one piece in its colour: Value Code, Value Data, Value Hardware, Value Sub-Process,
      Value Sub-Sub-Process gold (only the word Value was); Security Code / Data / Hardware / Sub-Sub-Process blue. The words Code,
      Data, Hardware standing alone, and the actions enable, operate, control, take the colour of the side of the icon the card is
      about (gold on a value icon, blue on a security icon; none on a threat, a policy, an assurance icon: no side).
   2. A code is one piece: VPr.1, VPr.2, VPr.1.1, SPr.1, SPr.1.1 (the sentence coloured "VPr" and left ".1" white, and coloured the
      "1.1" of SPr.1.1 gold, as if it were the relationship 1.1). The codes the sentence did not know: SPe blue, AV and AR orange.
      The relationship 1 written "(1)" gold, like (1.1).
      The red words the sentence did not know: "threats", "exploit" (the name of the Threat Vector at L3 on the icon reference
      card) and "code, data or hardware threat vectors" as one piece (only "hardware threat" was coloured). On the cards of the
      Assurance Program, its two actions as the sentence writes them, "verifies" and "asserts", orange.
   3. "Threat should be red": on the black background the red USM words of the sentence (threat, threatened, threatens, code threat,
      Risk, Threat Vector ...) are red. Elsewhere on black a red USM word in running text stays white (28 Nov 2026: "The words stay
      white, the number has the color"). The blue USM words stay white on black (21 Nov 2026: "blue text on black is bad"; 29 Nov
      2026: "just coloring the number or the ID when it's blue on black and have the text white").
   THE LIST "It can link":
   4. "1.1 is gold, enabled is white, VA is white. It should be gold": on the black background a line takes the colour of the family
      of its relationship, number and action (1.x gold, 2.x red, 4.x orange; 3.x: the number blue, the action white, by the rule for
      blue), and every icon code takes its own USM colour (VA, VPe, VPr.1 gold; TV, CTV red; SPo, SPr, SA blue; AP, AV, AR orange),
      by the page's own way of colouring a code on black (v679: K_SPLIT). The white background is unchanged there (all in ink).
   5. "what is VOP and VTL?": VOp, VCtl, SOp, SCtl are the old Operator and Controller icons. Since 26 Oct 2026 ("Operator and
      Controller are relationships of one Person actor ... not subtypes") the page reads them as the Person (BALIAS); only this list
      still printed their names. It no longer does: a person is VPe or SPe. Likewise the list names the Verifier and the Reporter AV
      and AR (17 Nov 2026: "the Verifier and Reporter keys read AV / AR"; it wrote VER and REP), and no longer names VAL, a type
      that no palette offers: the line reads "1 creates value".
   What a link may join is unchanged (bCands is not touched): the list is what is shown. No new button, no new text, nothing stored."""
import sys, json, re
IN, OUT = sys.argv[1], sys.argv[2]
s = open(IN, encoding='utf8').read(); assert '<!-- build v706 -->' in s and 'bAboutCol' not in s and '.bd-e > path:not(.bd-eh){stroke:#FFFFFF!important}' in s
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, f'{c} != {n} :: {a[:110]}'; s = s.replace(a, b)

# ---- the sentence ---------------------------------------------------------------------------------------------------------------------
rep("  function bAboutHtml(n){ const d = BDEF[n.t]; if (!d) return '';",
    "  /* v707 (Jacques, 7 Dec 2026, on the card \"About Value Code\": 'the coloring is very inconsistent. Code data hardware should be gold'): the sentence of the card after usmColor. A name is one piece in its colour (Value Code, Value Sub-Process; usmColor coloured the word Value only), a code too (VPr.1, SPr.1.1), SPe, AV, AR, the relationship (1), and the red words threats, exploit and 'code, data or hardware threat vectors' are coloured, and the words Code, Data, Hardware and the actions enable, operate, control take the colour of the side of the icon the card is about (verifies, asserts orange on an assurance icon). Not in Japanese: the sentence stays whole there, for the dictionary */\n"
    "  function bAboutCol(h, b){ if (window.USM_LANG === 'ja') return h; const sp = (c, t) => '<span class=\"c-' + c + '\">' + t + '</span>';\n"
    "    h = h.replace(/<span class=\"c-(gold|blue)\">(Value|Security)<\\/span> (Code|Data|Hardware|Sub-Sub-Process|Sub-Process)(?![A-Za-z-])/g, (m, c, a, w) => sp(c, a + ' ' + w));\n"
    "    h = h.replace(/<span class=\"c-(gold|red|blue|orange)\">([A-Za-z]{2,4})<\\/span>\\.(?:<span class=\"c-(?:gold|red|blue|orange)\">(\\d(?:\\.\\d)*)<\\/span>|(\\d(?:\\.\\d)*))(?!\\w)/g, (m, c, k, n1, n2) => sp(c, k + '.' + (n1 || n2)));\n"
    "    h = h.replace(/(^|[\\s(])(SPe|AV|AR)(?=[\\s,.;:)]|$)(?![^<]*>)/g, (m, a, w) => a + sp(w === 'SPe' ? 'blue' : 'orange', w)).replace(/\\(1\\)/g, '(' + sp('gold', '1') + ')');\n"
    "    h = h.replace(/code, data (or|and) <span class=\"c-red\">hardware threat<\\/span> vectors/g, (m, w) => sp('red', 'code, data ' + w + ' hardware threat vectors')).replace(/(^|[\\s(])(threats|exploit)(?=[\\s,.;:)]|$)(?![^<]*>)/g, (m, a, w) => a + sp('red', w));\n"
    "    if (b.c === 'ap') h = h.replace(/(^|[\\s(])(verifies|asserts)(?=[\\s,.;:)]|$)(?![^<]*>)/g, (m, a, w) => a + sp('orange', w));\n"
    "    const side = b.c === 'thr' ? '' : b.side === 'V' ? 'gold' : b.side === 'S' ? 'blue' : '';\n"
    "    return side ? h.replace(/(^|[\\s(])(Code|Data|Hardware|enables|enabled|enable|operates|operated|controls|controlled)(?=[\\s,.;:)]|$)(?![^<]*>)/g, (m, a, w) => a + sp(side, w)) : h; }\n"
    "  function bAboutHtml(n){ const d = BDEF[n.t]; if (!d) return '';")
rep('<p class="bd-def">${usmColor(d[0])}</p>', '<p class="bd-def">${bAboutCol(usmColor(d[0]), b)}</p>')

# ---- the list "It can link" -------------------------------------------------------------------------------------------------------------
rep("for (const u of Object.keys(BT)) { if (u === t) continue; try { bCands({ t, id: -1 }, { t: u, id: -2 })",
    "for (const u of Object.keys(BT)) { if (u === t) continue; if (BALIAS[u]) continue; /* v707 (Jacques, 7 Dec 2026: 'what is VOP and VTL?'): VOp, VCtl, SOp and SCtl are read as the Person since 26 Oct 2026 (BALIAS); the list still printed their names beside VPe and SPe */ try { bCands({ t, id: -1 }, { t: u, id: -2 })")
rep("    const fmt = (S) => [...S].join(', ');\n    return Object.entries(out).sort((a, b) => a[0].localeCompare(b[0], undefined, { numeric: true })).map(([n, v]) => `<li><b>${esc(n)}</b> ${esc(REL_VERB[n].toLowerCase())}${v.to.size ? ` → ${esc(fmt(v.to))}` : ''}${v.from.size ? `${v.to.size ? ' ·' : ''} ← ${esc(fmt(v.from))}` : ''}</li>`).join(''); }",
    "    const fmt = (S) => [...S].filter(u => u !== 'VAL').map(u => u === 'VER' ? 'AV' : u === 'REP' ? 'AR' : u).join(', '); /* v707: the codes of the icon reference card: the Verifier and the Reporter are AV and AR (17 Nov 2026); VAL, a type no palette offers, is not named */\n"
    "    return Object.entries(out).sort((a, b) => a[0].localeCompare(b[0], undefined, { numeric: true })).map(([n, v]) => { const T = fmt(v.to), F = fmt(v.from), f = /^[1-4]/.test(n) ? 'grbo'[+n[0] - 1] : ''; /* v707: the line carries the family of its relationship (bd-cf-g|r|b|o): on black its number and its action take that colour */ return `<li${f ? ` class=\"bd-cf-${f}\"` : ''}><b>${esc(n)}</b> ${esc(REL_VERB[n].toLowerCase())}${T ? ` → ${esc(T)}` : ''}${F ? `${T ? ' ·' : ''} ← ${esc(F)}` : ''}</li>`; }).join(''); }")
rep("const K_SPLIT = '.bd-lt:not(.bd-ev), .pv-rel, .pv-n, .el .rel, .mr-rel, .ctl-k, .ggn, [data-gk^=\"RN\"] .gl, .nwlab.t-RN';",
    "const K_SPLIT = '.bd-lt:not(.bd-ev), .pv-rel, .pv-n, .el .rel, .mr-rel, .ctl-k, .ggn, [data-gk^=\"RN\"] .gl, .nwlab.t-RN, .bd-about .bd-can li'; /* v707: the icon codes of \"It can link\" (VA, VPe, TV, SPo ...) take their USM colour on black like every other code (Jacques, 7 Dec 2026: 'VA is white. It should be gold') */")

# ---- the styles: on black, the red words of the sentence are red; a line of the list takes the colour of its family ---------------------
ls = s.split('\n'); j = [k for k, l in enumerate(ls) if l.startswith('@media (prefers-color-scheme: dark){:root:not([data-theme="light"]) .bd-e > path:not(.bd-eh){stroke:#FFFFFF!important}')]; assert len(j) == 1, j
R = lambda W: (W + ' .bd-about .bd-def{--red-t:var(--red)}' + W + ' .bd-about .bd-can li.bd-cf-g{color:var(--gold)}' + W + ' .bd-about .bd-can li.bd-cf-r{color:var(--red)}' + W + ' .bd-about .bd-can li.bd-cf-o{color:var(--orange)}')
ls[j[0] + 1:j[0] + 1] = ['/* v707 (Jacques, 7 Dec 2026, on the card "About Value Code": "Threat should be red ... 1.1 is gold, enabled is white, VA is white. It should be gold"): on black, in the card About, the red USM words of the sentence are red (elsewhere on black a red word in running text stays white: 28 Nov 2026), and a line of "It can link" takes the colour of the family of its relationship (1.x gold, 2.x red, 4.x orange; 3.x stays white with its number blue: blue text on black, 21 and 29 Nov 2026). The white background is unchanged */',
                         R(':root[data-theme="dark"]'), '@media (prefers-color-scheme: dark){' + R(':root:not([data-theme="light"])') + '}']
s = '\n'.join(ls)
assert s.count('.bd-about .bd-def{--red-t:var(--red)}') == 2 and s.count('li.bd-cf-') == 6 + 0 and s.count('bd-cf-') == 6 + 2, (s.count('li.bd-cf-'), s.count('bd-cf-'))

# ---- the number -------------------------------------------------------------------------------------------------------------------
rep('>v706</span>', '>v707</span>'); rep('<!-- build v706 -->', '<!-- build v707 -->')
open(OUT, 'w', encoding='utf8').write(s); print('written', OUT, len(s.encode('utf8')), 'bytes')
