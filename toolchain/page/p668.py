#!/usr/bin/env python3
"""p668.py: v667 -> v668 (25 Nov 2026). Quiet update, page only, date lines not moved.
Jacques, 25 Nov 11:49: "Can you make the team window size flexible? I can widen it to shorten it."
The Team window can be resized by dragging its left edge, its bottom edge or its bottom-left corner (it is anchored top right).
The size is remembered in the browser. When it is wide, a machine's line and its selector share one row, so the list is shorter.
Double-click an edge to go back to the usual size.
usage: python3 nav/p668.py proj/v667.html proj/v668.html"""
import sys, json
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:100]); s = s.replace(a, b)

# 1. size applied each time the window is (re)built
rep("pop.style.right = Math.max(8, innerWidth - r.right) + 'px'; hud.setAttribute('aria-expanded', 'true'); }",
    "pop.style.right = Math.max(8, innerWidth - r.right) + 'px'; hud.setAttribute('aria-expanded', 'true'); tmPopSize(pop); }")

# 2. the resize machinery, before tmPopOpen
JS = r'''  /* v668: the Team window can be resized from its left edge, its bottom edge and its bottom-left corner; the size is remembered in this browser */
  function tmPopSizeGet(){ try { const o = JSON.parse(localStorage.getItem('usm-tmpop-size') || 'null'); return o && typeof o === 'object' ? o : null; } catch(e) { return null; } }
  function tmPopSize(pop, o){ pop = pop || $('tmpop'); if (!pop) return; o = o === undefined ? tmPopSizeGet() : o; const r = pop.getBoundingClientRect(), right = innerWidth - r.right, maxW = Math.max(300, innerWidth - right - 8), maxH = Math.max(200, innerHeight - r.top - 8);
    if (o && o.w) pop.style.width = Math.round(Math.min(maxW, Math.max(300, o.w))) + 'px'; else pop.style.width = '';
    if (o && o.h) { const h = Math.round(Math.min(maxH, Math.max(200, o.h))); pop.style.height = h + 'px'; pop.style.maxHeight = h + 'px'; } else { pop.style.height = ''; pop.style.maxHeight = ''; }
    pop.classList.toggle('tm-wide', pop.getBoundingClientRect().width >= 600); }
  function tmPopEdge(e){ const pop = $('tmpop'); if (!pop) return null; const r = pop.getBoundingClientRect(); if (e.clientX < r.left - 4 || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom + 4) return null; const L = e.clientX <= r.left + 9, B = e.clientY >= r.bottom - 9 && e.clientX < r.right - 18; return L && (B || e.clientY >= r.bottom - 22) ? 'lb' : L ? 'l' : B ? 'b' : null; }
  document.addEventListener('pointermove', e => { if (TM.rz) { const z = TM.rz, o = { w: z.w, h: z.h }; if (z.k !== 'b') o.w = z.w0 + (z.x - e.clientX); if (z.k !== 'l') o.h = z.h0 + (e.clientY - z.y); z.w = o.w; z.h = o.h; tmPopSize(null, o); e.preventDefault(); return; } const pop = $('tmpop'); if (!pop) return; const k = tmPopEdge(e); pop.style.cursor = k === 'lb' ? 'nesw-resize' : k === 'l' ? 'ew-resize' : k === 'b' ? 'ns-resize' : ''; }, true);
  document.addEventListener('pointerdown', e => { if (e.button) return; const k = tmPopEdge(e); if (!k) return; const pop = $('tmpop'), r = pop.getBoundingClientRect(), o = tmPopSizeGet() || {}; TM.rz = { k, x: e.clientX, y: e.clientY, w0: r.width, h0: r.height, w: o.w || 0, h: o.h || 0 }; document.documentElement.classList.add('tm-rzing'); e.preventDefault(); e.stopPropagation(); }, true);
  document.addEventListener('pointerup', e => { if (!TM.rz) return; const z = TM.rz; TM.rz = null; document.documentElement.classList.remove('tm-rzing'); const o = {}; if (z.w) o.w = Math.round(z.w); if (z.h) o.h = Math.round(z.h); try { localStorage.setItem('usm-tmpop-size', JSON.stringify(o)); } catch(x) {} tmPopSize(); TM.rzAt = Date.now(); }, true);
  document.addEventListener('click', e => { if (TM.rzAt && Date.now() - TM.rzAt < 80) { e.stopPropagation(); e.preventDefault(); } }, true);
  document.addEventListener('dblclick', e => { if (!tmPopEdge(e)) return; try { localStorage.removeItem('usm-tmpop-size'); } catch(x) {} tmPopSize(null, null); e.preventDefault(); e.stopPropagation(); }, true);
  window.addEventListener('resize', () => { if ($('tmpop')) tmPopSize(); });
'''
A = "  function tmPopOpen(){ tmPopClose();"
rep(A, JS + A)

# 3. styles
END = '.gi .gl .gly{width:11px;height:11px;margin-right:6px;vertical-align:-1px}\n'
CSS = (':root .tmpop{min-width:300px;max-width:calc(100vw - 16px);touch-action:auto;'
       'background-image:linear-gradient(45deg,transparent 0 3px,var(--muted) 3px 4px,transparent 4px 6px,var(--muted) 6px 7px,transparent 7px);background-repeat:no-repeat;background-size:11px 11px;background-position:left 3px bottom 3px}'
       ':root.tm-rzing,:root.tm-rzing *{user-select:none!important}'
       ':root .tmpop.tm-wide .tm-colsd .tm-ac{flex-wrap:nowrap}:root .tmpop.tm-wide .tm-colsd .tm-ac>span{flex:1 1 auto}:root .tmpop.tm-wide .tm-colsd .tm-ac select{flex:0 0 190px}'
       ':root .tmpop.tm-wide .wb-tgrid{grid-template-columns:repeat(4,minmax(0,1fr))}'
       ':root .tmpop.tm-wide .tm-accts .tm-ac{flex-wrap:nowrap}:root .tmpop.tm-wide .tm-accts .tm-ac>span{flex:1 1 auto}:root .tmpop.tm-wide .tm-accts .tm-ac select{flex:0 0 230px}\n')
rep(END, END + CSS)

# 4. a word of help in the title of the window (tooltip only; nothing new on screen but the small grip)
rep("""pop.setAttribute('aria-label', 'Team'); pop.innerHTML""", """pop.setAttribute('aria-label', 'Team'); pop.title = ''; pop.innerHTML""")


# ---------------------------------------------------------------- 5. a Find box in the trainer's Team window
# Jacques, 25 Nov 11:55: "Can there be a search field somewhere to find things more quickly?"
rep("""<b>${TM.view ? 'Viewing ' + esc(tmName(TM.view)) : 'Team'}</b><button class="askpop-x" type="button" data-tmpop-x="1\"""",
    """<b>${TM.view ? 'Viewing ' + esc(tmName(TM.view)) : 'Team'}</b>${TM.owner ? `<input id="tm-find" type="search" autocomplete="off" placeholder="Find a team, a machine, a name…" aria-label="Find a team, a machine, a name…" value="${esc(TM.find || '')}"><span id="tm-find-n" class="gm-muted"></span>` : ''}<button class="askpop-x" type="button" data-tmpop-x="1\"""")
rep("hud.setAttribute('aria-expanded', 'true'); tmPopSize(pop); }", "hud.setAttribute('aria-expanded', 'true'); tmPopSize(pop); tmFindApply(pop); }")
FJS = r"""  /* v668: Find in the trainer's Team window: it keeps the teams, accounts, leads and machines that hold every word typed */
  function tmFindApply(pop){ pop = pop || $('tmpop'); if (!pop || !TM.owner) return; const q = String(TM.find || '').toLowerCase().split(/\s+/).filter(Boolean), on = q.length > 0, hit = t => { const k = t.split(/[^\p{L}\p{N}]+/u).filter(Boolean); return q.every(w => /^\d+$/.test(w) ? k.includes(w) : /^[\x00-\x7f]+$/.test(w) ? k.some(x => x.startsWith(w)) || (/[^a-z0-9]/.test(w) && t.includes(w)) : t.includes(w)); }; let n = 0;
    /* a number must be a whole number of the line ("3" finds Team 3, not 10:38 or the mark z3hw); a word must start a word; Japanese is found anywhere */
    const txt = el => { const a = []; const walk = x => { x.childNodes.forEach(c => { if (c.nodeType === 3) a.push(c.nodeValue); else if (c.nodeType === 1) { if (c.tagName === 'SELECT') a.push((c.selectedOptions[0] || {}).textContent || ''); else walk(c); } }); }; walk(el); return a.join(' ').toLowerCase(); };
    const sec = (sel, rows) => { const d = pop.querySelector(sel); if (!d) return; let m = 0; rows(d, x => { m += x; }); n += m; if (on) d.open = m > 0; d.classList.toggle('tm-none', on && !m); };
    pop.querySelectorAll('.wb-tgrid [data-tm-view]').forEach(b => { const ok = !on || hit(txt(b)); b.hidden = !ok; if (on && ok) n++; });
    sec('details.tm-leads', (d, add) => d.querySelectorAll('.tm-leadrow').forEach(r => { const ok = !on || hit(txt(r)); r.hidden = !ok; if (on && ok) add(1); }));
    sec('details.tm-accts', (d, add) => d.querySelectorAll('.tm-ac').forEach(r => { const ok = !on || hit(txt(r)); r.hidden = !ok; if (on && ok) add(1); }));
    sec('details.tm-colsd', (d, add) => { let head = null, ht = '', any = 0; const close = () => { if (head) head.hidden = on && !any; }; [...d.children].forEach(c => { if (c.classList.contains('tm-colt')) { close(); head = c; ht = (c.querySelector('b') || c).textContent.toLowerCase(); any = 0; } else if (c.classList.contains('tm-ac')) { const ok = !on || hit(ht + ' ' + txt(c)); c.hidden = !ok; if (ok) any++; if (on && ok) add(1); } }); close(); });
    if (on && !TM.findSaved) TM.findSaved = { l: !!TM.lopen, a: !!TM.aopen, c: !!TM.copen };
    if (!on && TM.findSaved) { const v = TM.findSaved; TM.findSaved = null; TM.lopen = v.l; TM.aopen = v.a; TM.copen = v.c; [['details.tm-leads', v.l], ['details.tm-accts', v.a], ['details.tm-colsd', v.c]].forEach(([s, o]) => { const d = pop.querySelector(s); if (d) d.open = o; }); }
    const c = $('tm-find-n'); if (c) c.textContent = !on ? '' : n ? n + ' found' : 'Nothing found'; }
  document.addEventListener('input', e => { if (e.target && e.target.id === 'tm-find') { TM.find = e.target.value; tmFindApply(); } }, true);
  document.addEventListener('search', e => { if (e.target && e.target.id === 'tm-find') { TM.find = e.target.value; tmFindApply(); } }, true);
"""
rep(A, FJS + A)
# while Find is on, the sections it opened must not be remembered as opened by hand
rep("if (det) TM.nopen = det.open; const dac = pop.querySelector('details.tm-accts'); if (dac) TM.aopen = dac.open; const dco = pop.querySelector('details.tm-colsd'); if (dco) TM.copen = dco.open;",
    "if (det) TM.nopen = det.open; const dac = pop.querySelector('details.tm-accts'); if (dac && !TM.findSaved) TM.aopen = dac.open; const dco = pop.querySelector('details.tm-colsd'); if (dco && !TM.findSaved) TM.copen = dco.open;")
rep(END, END + ':root .tmpop [hidden]{display:none!important}:root .tmpop-h #tm-find{flex:1 1 120px;min-width:90px;max-width:260px;font:inherit;font-size:12.5px;padding:4px 8px;border:0;border-radius:6px;background:var(--bt);color:var(--ink)}:root .tmpop-h #tm-find:focus{outline:0;background:var(--bt-h)}:root .tmpop-h #tm-find-n{font-size:12px;white-space:nowrap}:root .tmpop details.tm-none>summary{opacity:.45}\n')
ls = s.split('\n'); jl = [n for n, l in enumerate(ls) if l.startswith('  const J = {')][0]; J = json.loads(ls[jl][len('  const J = '):-1])
for k, v in {"Find a team, a machine, a name…": "チーム、マシン、名前を検索…", "Nothing found": "見つかりません"}.items():
    if k not in J: J[k] = v
ls[jl] = '  const J = ' + json.dumps(J, ensure_ascii=False) + ';'
pl = [n for n, l in enumerate(ls) if l.startswith('  const P = [')][0]; tail = '].map(([r, t]) => [new RegExp(r), t]);'
ls[pl] = ls[pl][:-len(tail)] + ',' + json.dumps(["^(\\d+) found$", "$1 件"], ensure_ascii=False) + tail
s = '\n'.join(ls)

assert s.count('<!-- build v667 -->') == 1; s = s.replace('<!-- build v667 -->', '<!-- build v668 -->')
open(dst, 'w', encoding='utf8').write(s); print('written', dst)
