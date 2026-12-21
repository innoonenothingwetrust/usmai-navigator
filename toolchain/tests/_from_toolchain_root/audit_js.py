"""audit_js.py (3 Dec 2026, Jacques: 'a full review, top to bottom, left, right'): one scan of the page as it stands on the screen.
It returns, for the view shown:
  low   : lettering whose contrast with what is behind it is under 3 (under 1.6 = cannot be read), grouped by element kind and colours
  clip  : lettering that is cut by its box (hidden overflow), grouped by element kind
  col   : every saturated colour in use (text, background, border, SVG fill and stroke), with a count and one example
  ctl   : the text of every control and heading (to find English left in the Japanese)
  txt   : every piece of lettering on the screen, one entry per text node (3 Dec 2026, second pass: English left in Japanese sentences)
  ph, tt: the hints inside the fields (placeholder) and the hover texts (title)
  img   : pictures that did not load
  hscroll: how far the page is wider than the window"""
AUDIT = r"""(() => {
  const parse = (c) => { c = String(c || ''); const m = c.match(/[\d.]+(?:e-?\d+)?/g) || []; const k = /^color\(srgb/.test(c) ? 255 : 1; return [(+m[0] || 0) * k, (+m[1] || 0) * k, (+m[2] || 0) * k, m.length > 3 ? +m[3] : 1]; };
  const lum = (c) => { const f = (v) => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }; return 0.2126 * f(c[0]) + 0.7152 * f(c[1]) + 0.0722 * f(c[2]); };
  const ratio = (a, b) => { const la = lum(a), lb = lum(b); return (Math.max(la, lb) + 0.05) / (Math.min(la, lb) + 0.05); };
  const over = (top, under) => { const a = top[3]; return [top[0] * a + under[0] * (1 - a), top[1] * a + under[1] * (1 - a), top[2] * a + under[2] * (1 - a), 1]; };
  const hex = (c) => '#' + [c[0], c[1], c[2]].map(v => Math.round(v).toString(16).padStart(2, '0')).join('').toUpperCase();
  const cls = (e) => { const c = (e.className && e.className.baseVal !== undefined ? e.className.baseVal : e.className) || ''; return e.tagName.toLowerCase() + (e.id ? '#' + e.id : '') + (c ? '.' + String(c).trim().split(/\s+/).slice(0, 3).join('.') : ''); };
  const where = (e) => { const p = []; let a = e; while (a && a !== document.body && p.length < 3) { p.push(cls(a)); a = a.parentElement; } return p.join(' < '); };
  let canvas = parse(getComputedStyle(document.body).backgroundColor); if (canvas[3] < 1) { const h = parse(getComputedStyle(document.documentElement).backgroundColor); canvas = h[3] > 0 ? over(canvas, over(h, [255, 255, 255, 1])) : over(canvas, [255, 255, 255, 1]); }
  const bgOf = (e) => { const st = []; let a = e, img = false; while (a && a.nodeType === 1) { const cs = getComputedStyle(a); if (cs.backgroundImage && cs.backgroundImage !== 'none') img = true; const b = parse(cs.backgroundColor); if (b[3] > 0) { st.push(b); if (b[3] >= 1) break; } a = a.parentElement; } let base = canvas; for (let i = st.length - 1; i >= 0; i--) base = over(st[i], base); return [base, img]; };
  const opac = (e) => { let o = 1, a = e; while (a && a.nodeType === 1) { o *= parseFloat(getComputedStyle(a).opacity || '1'); a = a.parentElement; } return o; };
  const shapeFill = (s) => { if (!(s instanceof SVGElement) || !/^(rect|path|circle|polygon|ellipse)$/.test(s.tagName)) return null; const cs = getComputedStyle(s); if (!cs.fill || cs.fill === 'none') return null; const f = parse(cs.fill); const al = f[3] * parseFloat(cs.fillOpacity || '1') * parseFloat(cs.opacity || '1'); if (al < 0.5) return null; return [f[0], f[1], f[2], 1]; };
  const svgBg = (e) => { const t = e.tagName === 'tspan' ? (e.closest('text') || e) : e; let tb; try { tb = t.getBBox(); } catch (x) { tb = null; } if (tb) { const cx = tb.x + tb.width / 2, cy = tb.y + tb.height / 2; let s = t.previousElementSibling; while (s) { const f = shapeFill(s); if (f) { let bb; try { bb = s.getBBox(); } catch (x) { bb = null; } if (bb && cx >= bb.x - 1 && cx <= bb.x + bb.width + 1 && cy >= bb.y - 1 && cy <= bb.y + bb.height + 1) return f; } s = s.previousElementSibling; } } const sv = e.ownerSVGElement; return sv ? bgOf(sv)[0] : null; };
  const out = { low: {}, clip: {}, col: {}, ctl: [], txt: [], ph: [], tt: [], img: [], hscroll: Math.max(0, document.documentElement.scrollWidth - innerWidth), n: 0, svgSkipped: 0, faded: 0 };
  const addCol = (kind, c, e) => { if (c[3] <= 0) return; const sat = Math.max(c[0], c[1], c[2]) - Math.min(c[0], c[1], c[2]); if (sat < 24) return; const k = kind + ' ' + hex(c) + (c[3] < 1 ? ' a' + c[3].toFixed(2) : ''); const o = out.col[k] || (out.col[k] = { n: 0, ex: where(e) }); o.n++; };
  const vis = (e, cs, r) => r.width > 0 && r.height > 0 && cs.visibility !== 'hidden' && cs.display !== 'none';
  document.querySelectorAll('body *').forEach(e => {
    const tag = e.tagName.toLowerCase(); if (/^(script|style|option|title|defs|noscript|template)$/.test(tag)) return;
    const cs = getComputedStyle(e), r = e.getBoundingClientRect(); if (!vis(e, cs, r)) return;
    const svg = e instanceof SVGElement;
    if (svg) { if (/^(rect|path|circle|polygon|ellipse|line|polyline)$/.test(tag)) { if (cs.fill && cs.fill !== 'none') addCol('fill', parse(cs.fill), e); if (cs.stroke && cs.stroke !== 'none' && parseFloat(cs.strokeWidth) > 0) addCol('stroke', parse(cs.stroke), e); } }
    else { addCol('bg', parse(cs.backgroundColor), e); if (parseFloat(cs.borderTopWidth) > 0 && cs.borderTopStyle !== 'none') addCol('border', parse(cs.borderTopColor), e); if (tag === 'img' && e.complete && !e.naturalWidth) out.img.push((e.getAttribute('src') || '').slice(0, 80)); }
    if (!svg) { const ph = e.getAttribute('placeholder'); if (ph) out.ph.push(ph.slice(0, 200)); const tt = e.getAttribute('title'); if (tt) out.tt.push(tt.slice(0, 200)); }
    for (const n of e.childNodes) if (n.nodeType === 3) { const t1 = n.textContent.replace(/\s+/g, ' ').trim(); if (t1.length > 2 && !(svg && !/^(text|tspan)$/.test(tag))) out.txt.push(t1.slice(0, 200)); }
    let own = ''; for (const n of e.childNodes) if (n.nodeType === 3) own += n.textContent; own = own.replace(/\s+/g, ' ').trim(); if (!own) return;
    if (svg && !/^(text|tspan)$/.test(tag)) return;
    out.n++;
    const tc0 = parse(svg ? cs.fill : (cs.webkitTextFillColor && cs.webkitTextFillColor !== cs.color ? cs.webkitTextFillColor : cs.color)); addCol('text', tc0, e);
    if (!svg && /^(button|summary|th|h1|h2|h3|h4|h5|h6|label|legend|a)$/.test(tag) || e.matches('.sec,.btn,.fbtn,.lnk,[role=tab],.crumb,.tab,.seg button')) { if (own.length < 160) out.ctl.push(own); }
    const fade = opac(e); if (fade < 0.4) { out.faded++; return; }
    let bg, img = false; if (svg) { bg = svgBg(e); if (!bg) { out.svgSkipped++; return; } } else { const b = bgOf(e); bg = b[0]; img = b[1]; }
    const op = fade * tc0[3], tc = over([tc0[0], tc0[1], tc0[2], op], bg), ra = ratio(tc, bg);
    if (ra < 3 && !img) { const dis = !!(e.disabled || e.closest('[disabled],[aria-disabled=true]')); const k = where(e) + ' | ' + hex(tc) + ' on ' + hex(bg) + (dis ? ' | disabled' : ''); const o = out.low[k] || (out.low[k] = { r: Math.round(ra * 100) / 100, n: 0, t: [], fs: Math.round(parseFloat(cs.fontSize)), box: [Math.round(r.left), Math.round(r.top + scrollY), Math.round(r.width), Math.round(r.height)] }); o.n++; if (o.t.length < 3 && !o.t.includes(own.slice(0, 50))) o.t.push(own.slice(0, 50)); }
    if (!svg) { const ox = cs.overflowX, cut = e.scrollWidth - e.clientWidth; if (cut > 2 && /hidden|clip/.test(ox) && e.clientWidth > 0) { const k = where(e); const o = out.clip[k] || (out.clip[k] = { n: 0, t: [], ell: cs.textOverflow === 'ellipsis', w: e.clientWidth, full: e.scrollWidth }); o.n++; if (o.t.length < 4 && !o.t.includes(own.slice(0, 60))) o.t.push(own.slice(0, 60)); if (e.clientWidth / e.scrollWidth < o.w / o.full) { o.w = e.clientWidth; o.full = e.scrollWidth; } } }
  });
  out.ctl = [...new Set(out.ctl)]; out.txt = [...new Set(out.txt)]; out.ph = [...new Set(out.ph)]; out.tt = [...new Set(out.tt)];
  return out;
})()"""
