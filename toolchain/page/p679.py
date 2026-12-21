#!/usr/bin/env python3
"""v679 (Jacques, 28 Nov 2026: 'I like the white text against black, but I need my USM' ... 'The words stay white, the number has the color' ... 'skip the pill idea'):
   on the black background a relationship number (2.1, 3.6, 4.1 ...) and a type code (TV, SPo, SPr, SA ...) are drawn in their USM colour again; the words stay white.
   10:45: 'any acronym has the USM color. So if you're threatening VD, then you're threatening a VD that's colored gold': a type code inside a phrase is coloured too.
   Since 21 Nov every red or blue text is white on black (--red-t, --blue-t); the numbers and codes went white with the words.
   How: a small pass that runs after the page (and the Japanese translator) has drawn: it tags the numbers and codes (class usm-k k-g|k-r|k-b|k-o); the colour is given by CSS on the black background only.
   Nothing changes on the white background. usage: p679.py v678.html v679.html"""
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, f'{c} != {n} :: {a[:90]}'; s = s.replace(a, b)

PASS = r"""  /* v679: USM colour on the numbers and codes, on the black background. A relationship number or a type code is tagged usm-k k-g|k-r|k-b|k-o; CSS colours the tag on black only.
     A number at the start of a phrase ('3.6 Secure', '2.1 threatens VA -> 3.6 secures VA') is split out of its text; the original text node is kept, and put back before the language changes, so the translator always sees whole phrases. */
  const K_NUM = /^[1-4]\.\d(?:\.\d)?$/, K_CODE = /^(DS|SS|AP|TV|SPo|SPe|SPr|SA|SC|SD|SH|VPe|VPr|VA|VC|VD|VH|AV|AR|CTV|DTV|HTV|V\*|S\*)(\.\d){0,2}$/, K_IN = /(^|[^A-Za-z0-9.\-])(?:([1-4]\.\d(?:\.\d)?)(?=\s)|((?:CTV|DTV|HTV|TV|SPo|SPe|SPr|SA|SC|SD|SH|SP|SS|VPe|VPr|VA|VC|VD|VH|VP|DS|AV|AR|AP|V\*|S\*)(?:\.\d){0,2})(?![A-Za-z0-9*\-]))/g;   /* a number before a word, or a type code standing as a word of its own ('2.1 threatens VD': 2.1 red, VD gold) */
  const kFamN = (n) => 'grbo'[+n[0] - 1], kFamC = (c) => /TV$/.test(c.split('.')[0]) ? 'r' : /^A[VRP]/.test(c) ? 'o' : /^S/.test(c) ? 'b' : 'g';
  const K_SPLIT = '.bd-lt:not(.bd-ev), .pv-rel, .pv-n, .el .rel, .mr-rel, .ctl-k, .ggn, [data-gk^="RN"] .gl, .nwlab.t-RN';
  const K_WHOLE = '.bd-num, .c-red, .c-blue, .c-gold, .c-orange, .bd-nt:not(.bd-in), li > b, .bd-el > b, .tag.tq-b, #bdpal b, #bd-fspal b, .bd-poph b';
  const kSolid = (e) => { let a = e; for (let i = 0; i < 3 && a && a.nodeType === 1; i++, a = a.parentElement) { if (a instanceof SVGElement) return false; const m = (getComputedStyle(a).backgroundColor.match(/[\d.]+/g) || []).map(Number); if (m.length >= 3 && (m[3] === undefined || m[3] > 0.5) && Math.max(m[0], m[1], m[2]) - Math.min(m[0], m[1], m[2]) > 90) return true; } return false; };
  const kTag = (e, f) => { e.classList.add('usm-k', 'k-' + f); };
  const kWhole = (e) => { if (e.__k === e.textContent) return; e.__k = e.textContent; e.classList.remove('usm-k', 'k-g', 'k-r', 'k-b', 'k-o');
    let own = ''; for (const c of e.childNodes) if (c.nodeType === 3) own += c.nodeValue; own = own.trim(); if (!own) return;
    const cls = e.classList.contains('c-red') ? 'r' : e.classList.contains('c-blue') ? 'b' : e.classList.contains('c-gold') ? 'g' : e.classList.contains('c-orange') ? 'o' : '';
    const f = K_NUM.test(own) ? (cls || kFamN(own)) : K_CODE.test(own) ? (cls || kFamC(own)) : ''; if (!f || kSolid(e)) return; kTag(e, f); };
  const kSplit = (e) => { if (e.__k === e.textContent) return; e.__k = e.textContent; if (e.querySelector('.usm-kw') || kSolid(e)) return; const svg = e instanceof SVGElement, NS = svg ? 'http://www.w3.org/2000/svg' : 'http://www.w3.org/1999/xhtml', TAG = svg ? 'tspan' : 'span';
    [...e.childNodes].forEach(n => { if (n.nodeType !== 3) return; const t = n.nodeValue; K_IN.lastIndex = 0; if (!K_IN.test(t)) return; K_IN.lastIndex = 0;
      const w = document.createElementNS(NS, TAG); w.setAttribute('class', 'usm-kw'); let i = 0, m; while ((m = K_IN.exec(t))) { const at = m.index + m[1].length, tok = m[2] || m[3]; if (at > i) w.appendChild(document.createTextNode(t.slice(i, at))); const k = document.createElementNS(NS, TAG); k.setAttribute('class', 'usm-k k-' + (m[2] ? kFamN(tok) : kFamC(tok))); k.textContent = tok; w.appendChild(k); i = at + tok.length; }
      if (i < t.length) w.appendChild(document.createTextNode(t.slice(i))); w.__n = n; e.replaceChild(w, n); }); e.__k = e.textContent; };
  let kT = 0, kBusy = false;
  const kRun = () => { kT = 0; kBusy = true; try { document.querySelectorAll(K_WHOLE).forEach(kWhole); document.querySelectorAll(K_SPLIT).forEach(kSplit); } catch(e) {} finally { kBusy = false; } };
  const kLater = () => { if (kBusy) return; clearTimeout(kT); kT = setTimeout(kRun, lang === 'ja' ? 350 : 120); };
  const kUndo = () => { document.querySelectorAll('.usm-kw').forEach(w => { const n = w.__n, p = w.parentNode; if (!p) return; if (n) { n.nodeValue = w.textContent; p.replaceChild(n, w); } else p.replaceChild(document.createTextNode(w.textContent), w); if (p.nodeType === 1) p.__k = null; }); };
  window.addEventListener('usm-lang', kUndo);   /* dispatched by set() before it translates: the phrases are whole again when the translator reads them */
  new MutationObserver(kLater).observe(document.body, { childList:true, subtree:true, characterData:true });
  setTimeout(kRun, 600);
"""
rep("  const btn = document.getElementById('langbtn'); if (btn) btn.addEventListener('click', () => { set(lang === 'ja' ? 'en' : 'ja'); btn.blur(); });",
    PASS + "  const btn = document.getElementById('langbtn'); if (btn) btn.addEventListener('click', () => { set(lang === 'ja' ? 'en' : 'ja'); btn.blur(); });")

END = '.gi .gl .gly{width:11px;height:11px;margin-right:6px;vertical-align:-1px}\n'
DK = (".usm-k.k-r{color:var(--red)!important;fill:var(--red)!important}", ".usm-k.k-b{color:var(--blue)!important;fill:var(--blue)!important}",
      ".usm-k.k-g{color:var(--gold)!important;fill:var(--gold)!important}", ".usm-k.k-o{color:var(--orange)!important;fill:var(--orange)!important}",
      ".bd-nt.usm-k .bd-tw{fill:#FFFFFF}", ":is([aria-pressed=\"true\"],.sc) .usm-k{color:inherit!important;fill:inherit!important}")
css = "/* v679: on the black background the relationship numbers and the type codes keep their USM colour; the words stay white */\n.usm-kw{display:contents}\n"
css += "".join(':root[data-theme="dark"] ' + r for r in DK) + "\n"
css += "@media (prefers-color-scheme: dark){" + "".join(':root:not([data-theme="light"]) ' + r for r in DK) + "}\n"
rep(END, END + css)

# --- v679c (Jacques, 11:26: 'the PAE side always has the number under the icon'): the chain icon is 2.6 times wider than the other icons, so its label starts further out
rep("const tx = p.x + (right ? p.r + 7 : left ? -(p.r + 7) : 0), ty = side ?", "const hw679 = nodeKind(GN.get(gr.items[0].k)) === 'PAE' ? p.r * 2.6 : p.r; const tx = p.x + (right ? hw679 + 7 : left ? -(hw679 + 7) : 0), ty = side ?")
# --- v679b (Jacques, 10:49: 'the center there is value side target ... What happened to its USM color codes?'): on the black background the centre card of the Connections map
#     is the node you are on, so it is solid in its USM colour, like every selected item (black lettering on gold and orange, white on red and blue). It was grey since 21 Nov.
FAM = "${(/^var\\(--(gold|red|blue|orange)\\)$/.exec(NC(n)) || [0, 'none'])[1]}"
rep('<rect class="gm0c" x="${cx - 82}"', '<rect class="gm0c f-' + FAM + '" x="${cx - 82}"')
rep("""<text class="gmt0${mono ? '' : ' w'}" x="${cx}" """, """<text class="gmt0${mono ? '' : ' w'}${n.t === 'P' ? '' : ' f-' + (/^var\\(--(gold|red|blue|orange)\\)$/.exec(NC(n)) || [0, 'none'])[1]}" x="${cx}" """)
DKC = (".gm0c.f-gold{fill:var(--gold)!important}", ".gm0c.f-red{fill:var(--red)!important}", ".gm0c.f-blue{fill:var(--blue)!important}", ".gm0c.f-orange{fill:var(--orange)!important}",
       ".gmt0.f-gold,.gmt0.f-orange{fill:#000000!important}", ".gmt0.f-red,.gmt0.f-blue{fill:#FFFFFF!important}")
css2 = "".join(':root[data-theme="dark"] ' + r for r in DKC) + "\n@media (prefers-color-scheme: dark){" + "".join(':root:not([data-theme="light"]) ' + r for r in DKC) + "}\n"
rep(END, END + css2)
rep('<!-- build v678 -->', '<!-- build v679 -->')
open(dst, 'w', encoding='utf8').write(s); print('ok', len(s))
