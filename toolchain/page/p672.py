#!/usr/bin/env python3
"""p672.py: v671 -> v672 (25 Nov 2026). Quiet update, page only, date lines not moved.
Jacques, 18:18: "does trim space work? Make Space worked well but now I want the opposite."
Trim space only trims the empty canvas around the icons; it does not move them. New button "Less space": the exact
opposite of Make space (the layout is drawn in by the same factor about its centre), one Undo step, and it stops
before two icons would sit on each other. Trim space gets a title that says what it does.
usage: python3 nav/p672.py proj/v671.html proj/v672.html"""
import sys, json
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:110]); s = s.replace(a, b)
rep("""can be placed next to what they concern">Make space</button>' : ''}""",
    """can be placed next to what they concern">Make space</button><button class="bd-fit" type="button" data-bd-grow="less" title="The opposite of Make space: the layout is drawn in, every icon keeps its place, the gaps shrink">Less space</button>' : ''}""")
rep("""data-bd-grow="fit" title="Bring the view back to your icons">Trim space</button>""",
    """data-bd-grow="fit" title="Cut the empty canvas around your icons. It does not move the icons: use Less space for that">Trim space</button>""")
rep("    if (d === 'space') { if (!bSpread(1.35)) return;",
    "    if (d === 'less') { const ns = BD.nodes.filter(n => !n.fixed); if (ns.length < 2) return; let dm = Infinity; for (let i = 0; i < ns.length; i++) for (let j = i + 1; j < ns.length; j++) { const q = Math.hypot(ns[i].x - ns[j].x, ns[i].y - ns[j].y); if (q < dm) dm = q; }\n"
    "      const MIN = 4 * BR, k = Math.max(1 / 1.35, dm > 0 ? MIN / dm : 1); if (!(k < 0.985)) { bToast('The icons are as close as they can be without sitting on each other.', true); return; }\n"
    "      if (!bSpread(k)) return; const c = bViewCentre(); { const xs = BD.nodes.map(n => n.x), ys = BD.nodes.map(n => n.y), r = Math.round, x0 = r(Math.min(0, ...xs.map(x => x - BR - 70))), x1 = r(Math.max(BW, ...xs.map(x => x + BR + 70))), y0 = r(Math.min(0, ...ys.map(y => y - BR - 40))), y1 = r(Math.max(BH, ...ys.map(y => y + BR + 60))); BD.vb = { x:x0, y:y0, w:x1 - x0, h:y1 - y0 }; if (BD.vb.w === BW && BD.vb.h === BH && !x0 && !y0) BD.vb = null; }\n"
    "      bRedraw(true); bScrollTo(c.x, c.y); bToast(k > 1 / 1.35 + 0.001 ? 'Less space: the layout is drawn in as far as it goes without icons sitting on each other; Ctrl+Z undoes.' : 'Less space: the layout is drawn in by a quarter, every icon in its place; press again for more; Ctrl+Z undoes.'); return; }\n"
    "    if (d === 'space') { if (!bSpread(1.35)) return;")
ls = s.split('\n'); jl = [n for n, l in enumerate(ls) if l.startswith('  const J = {')][0]; J = json.loads(ls[jl][len('  const J = '):-1])
for k, v in {"Less space": "間隔を詰める",
             "The opposite of Make space: the layout is drawn in, every icon keeps its place, the gaps shrink": "「余白を広げる」の逆です：配置を内側に寄せます。各アイコンの位置関係は保たれ、間隔だけが狭くなります",
             "Cut the empty canvas around your icons. It does not move the icons: use Less space for that": "アイコンの周りの空いたキャンバスを切り詰めます。アイコンは動きません。動かすには「間隔を詰める」を使います",
             "The icons are as close as they can be without sitting on each other.": "アイコンは、重ならない範囲でこれ以上近づけられません。",
             "Less space: the layout is drawn in as far as it goes without icons sitting on each other; Ctrl+Z undoes.": "間隔を詰めました：アイコンが重ならない範囲まで配置を寄せました。Ctrl+Z で元に戻せます。",
             "Less space: the layout is drawn in by a quarter, every icon in its place; press again for more; Ctrl+Z undoes.": "間隔を詰めました：配置を4分の1だけ内側に寄せました。各アイコンの位置関係は保たれます。もう一度押すとさらに寄せます。Ctrl+Z で元に戻せます。"}.items():
    if k not in J: J[k] = v
ls[jl] = '  const J = ' + json.dumps(J, ensure_ascii=False) + ';'; s = '\n'.join(ls)
assert s.count('<!-- build v671 -->') == 1; s = s.replace('<!-- build v671 -->', '<!-- build v672 -->')
open(dst, 'w', encoding='utf8').write(s); print('written', dst)
