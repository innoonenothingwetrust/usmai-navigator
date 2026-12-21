#!/usr/bin/env python3
"""v691 (Jacques, 1 Dec 2026 07:17-07:28): the component threats CTV · DTV · HTV stand, and take a new drawing:
   the exploit icon (a diamond around an inner diamond) with the INNER diamond one third filled instead of the solid core:
   left = code, middle = data, right = hardware. Before: a plain diamond one third filled.
   One function draws every icon of the page (icSvg), so the palette, the canvas, the icon key, the PAE cards and Answer (TA) follow.
   Nothing else changes: no name, no code, no relationship, no stored value. usage: p691.py v690.html v691.html [version]"""
import sys
src, dst = sys.argv[1:3]; V = sys.argv[3] if len(sys.argv) > 3 else 'v691'
s = open(src, encoding='utf8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, f'{c} != {n} :: {a[:100]}'; s = s.replace(a, b)
rep("""    if (band !== undefined && band !== '') { // component band: thirds of the square's width, clipped to the shape
      const w = shape === 'dia' ? 2.3 * r : 1.7 * r, x0 = cx - w / 2 + band * w / 3, id = 'cp' + Math.random().toString(36).slice(2, 8);
      s = `<defs>""",
"""    if (band !== undefined && band !== '' && shape === 'dia') { // v691 (Jacques, 1 Dec 2026): a component threat is the exploit icon with its inner diamond one third filled (code left, data middle, hardware right)
      const r2 = r * 0.64, w = 2.3 * r2, x0 = cx - w / 2 + band * w / 3, id = 'cp' + Math.random().toString(36).slice(2, 8);
      s = `<defs><clipPath id="${id}"><polygon points="${icPts('dia', cx, cy, r2)}"/></clipPath></defs>` + s + `<rect x="${x0.toFixed(1)}" y="${(cy - 1.3 * r2).toFixed(1)}" width="${(w / 3).toFixed(1)}" height="${(2.6 * r2).toFixed(1)}" clip-path="url(#${id})" style="fill:${col}"/><polygon points="${icPts('dia', cx, cy, r2)}" style="fill:none;stroke:${col};stroke-width:${(sw * 0.7).toFixed(1)};stroke-linejoin:round"/>`;
    }
    else if (band !== undefined && band !== '') { // component band: thirds of the square's width, clipped to the shape
      const w = shape === 'dia' ? 2.3 * r : 1.7 * r, x0 = cx - w / 2 + band * w / 3, id = 'cp' + Math.random().toString(36).slice(2, 8);
      s = `<defs>""")
rep('>v690</span>', '>' + V + '</span>'); rep('<!-- build v690 -->', '<!-- build ' + V + ' -->')
open(dst, 'w', encoding='utf8').write(s); print('ok', len(s))
