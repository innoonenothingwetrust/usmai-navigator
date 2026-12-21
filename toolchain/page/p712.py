#!/usr/bin/env python3
"""v712 (Jacques, Monday 7 Dec 2026, 19:14, with a picture of step A2 of the BIA on the course copy, v711:
   "I find it alot of effort to answer all the Operational -- Regulatory 1-5 values. Especially when I have to do it all twice. Also,
   should be able to select the categories that are part of the BIA. Having to fill out all of them at low threat levels does male
   sense. The categories are for DS impact, or VP1. At lower levels, it is nonsensical. Need to move the BIA to the VP level. Threats
   lower have more local impact. What do you think?"   19:20, on my proposal: "go".   19:22: "Two VPs with all the same children with
   same threats".   19:23: "I want this completed tonight before the Japanese wake up tomoorw".)
   usage: p712.py IN OUT      IN = proj/v711.html (published 7 Dec 2026, 18:07), OUT = proj/v712.html

   THE BIA, STEP A2: THE IMPACT IS SCORED ONCE, ON THE VALUE PROCESS.
   1. The five impact categories (Operational, Financial, Geographic, Reputational, Legal & regulatory) are scored on the Value Process
      (T1, T2 ...): one row "Impact of this Value Process on the business" under its row, with the five choices in their columns.
      II of the Value Process = the average of the categories that are scored, rounded to a whole score.
   2. A category left at "-" is not part of the BIA: it is not in the average. (Until v711 all five were required.)
   3. A threat line has one choice: its likelihood (IL). Its inherent risk = IL x the II of its Value Process. A process is still the
      plain average of the lines under it; sub-processes take the II of their Value Process.
   4. A3 (Security, Validation, robustness), the map, C and the presentation are unchanged: protection stays on the threat line.
   WHAT WAS SCORED BEFORE IS KEPT. A Value Process that has no category of its own shows, for each category, the average (rounded) of
   what its threat lines hold: the three example projects, and a BIA made with v711. Nothing is written until a choice is made.
   A BIA MADE WITH v712 CAN STILL BE READ BY v711 (a way back): when a category of a Value Process is chosen, and at each save, the
   threat lines under it take the same five values in the stored document, where v711 looks for them. v712 itself reads the
   Value Process only. (A category left at "-" is a line v711 calls incomplete.)
   Texts: the lede, the guide and the note of A2, in English and in Japanese (8 dictionary entries). "Copy as text" gives the impact
   on the line of the Value Process. No new stored document; no change outside the BIA."""
import sys, json
IN, OUT = sys.argv[1], sys.argv[2]
s = open(IN, encoding='utf8').read(); assert '<!-- build v711 -->' in s and 'v712' not in s
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, f'{c} != {n} :: {a[:120]}'; s = s.replace(a, b)

# ---- 1. the calculation: the II of a line is the II of its Value Process
rep(r'''  function biaCalc0(r){ r = r || {}; const c = BIA_CAT.map(x => biaN(r[x[0]])), full = c.every(Boolean), avg = full ? c.reduce((a, b) => a + b, 0) / 5 : 0, ii = full ? Math.round(avg) : 0, il = biaN(r.il),''',
    r'''  /* v712 (Jacques, 7 Dec 2026: 'The categories are for DS impact, or VP1. At lower levels, it is nonsensical. Need to move the BIA to the VP level'; 'should be able to select the categories that are part of the BIA'; 'go'): the five impact categories are scored once, on the Value Process (B.proc[id].o f g r l); a category left empty is not part of the BIA; a threat line carries its likelihood only and takes the II of its Value Process (p.ii, set by biaStruct). A Value Process with no category of its own shows the rounded average of what its lines hold (a BIA made before v712, and the example projects): read only, nothing written. When a category of a Value Process is chosen, and at each save, its lines take the same values in the stored document, so that v711 can still read it. */
  const biaUnder = (r) => { const Q = []; (function w(y){ y.pts.forEach(p => { if (!Q.some(z => z.key === p.key)) Q.push(p); }); y.kids.forEach(w); })(r); return Q; };
  function biaImp(B, r){ const own = B.proc[r.n.id] || {}, has = BIA_CAT.some(k => biaN(own[k[0]])), vals = {}; if (has) BIA_CAT.forEach(k => { vals[k[0]] = biaN(own[k[0]]); }); else { const Q = biaUnder(r); BIA_CAT.forEach(k => { const v = Q.map(p => biaN((B.pt[p.key] || {})[k[0]])).filter(Boolean); vals[k[0]] = v.length ? Math.round(v.reduce((a, b) => a + b, 0) / v.length) : 0; }); } const c = BIA_CAT.map(k => vals[k[0]]).filter(Boolean), avg = c.length ? c.reduce((a, b) => a + b, 0) / c.length : 0; return { own:has, vals, n:c.length, avg, ii:c.length ? Math.round(avg) : 0 }; }
  function biaMirror(B, r){ const P = B.proc[r.n.id] || {}; biaUnder(r).forEach(p => { const q = (B.pt[p.key] = B.pt[p.key] || {}); BIA_CAT.forEach(k => { const v = biaN(P[k[0]]); if (v) q[k[0]] = v; else delete q[k[0]]; }); }); }
  function biaCalc0(r, ip){ r = r || {}; const avg = 0, ii = biaN(ip), il = biaN(r.il),''')
rep(r'''function biaPt(B, p){ const q = B.pt[p.key] || {}, c = biaCalc0(q), sa =''', r'''function biaPt(B, p){ const q = B.pt[p.key] || {}, c = biaCalc0(q, p.ii), sa =''')
rep(r'''.map((n, i) => walk(n, 0, 'T' + (i + 1)));''',
    r'''.map((n, i) => walk(n, 0, 'T' + (i + 1)));
    roots.forEach(r => { r.imp = biaImp(B, r); (function w(y){ y.rt = r; y.pts.forEach(p => { p.ii = r.imp.ii; }); y.kids.forEach(w); })(r); }); /* v712: the impact of each Value Process, and the II every line under it takes */''')

# ---- 2. saving: the lines under a Value Process that has its own categories mirror them (the way back to v711)
rep(r'''function biaPut(B, quiet){ if (BIAV) return; const has =''',
    r'''function biaPut(B, quiet){ if (BIAV) return; if (!quiet) { try { biaStruct(B).roots.forEach(r => { if (r.imp.own) biaMirror(B, r); }); } catch(e) {} } const has =''')
rep(r'''if (!o || !k) return null; o[k] = t.tagName === 'SELECT' && !['crit', 'sens', 'dec'].includes(k) ? (t.value ? +t.value : '') : t.value;''',
    r'''if (!o || !k) return null; /* v712: a category of a Value Process. What it showed from its lines becomes its own first; then the choice; then its lines mirror it */ let rI = null; if (t.dataset.biaP && BIA_CAT.some(c => c[0] === k)) { try { rI = biaStruct(B).roots.find(r => String(r.n.id) === String(t.dataset.biaP)) || null; if (rI && !rI.imp.own) BIA_CAT.forEach(c => { if (rI.imp.vals[c[0]]) o[c[0]] = rI.imp.vals[c[0]]; }); } catch(e) { rI = null; } } o[k] = t.tagName === 'SELECT' && !['crit', 'sens', 'dec'].includes(k) ? (t.value ? +t.value : '') : t.value; if (rI) biaMirror(B, rI);''')

# ---- 3. step A2: the row of the impact under the Value Process; a threat line has its likelihood only
LEDE = 'A2 scores the inherent risk, before any protection: the impact of each Value Process, in the categories that apply, and the likelihood of each threat on the canvas. The tool multiplies, and averages up into the process.'
rep('<p class="lede">A2 scores the inherent risk, before any protection: for each threat on the canvas, its likelihood and its impact in five categories. The tool multiplies, and averages up into the process.</p>', '<p class="lede">' + LEDE + '</p>')
LABEL = 'Impact of this Value Process on the business'; TITLE = 'The impact of its Value Process'
rep(r'''<td class="bia-n">–</td><td class="bia-n">${x.c.ir ? `<b>${x.c.ir}</b>${x.c.ir >= 13 ? ' <span class="bia-hi">high</span>' : ''}` : '–'}</td></tr>${x.low && !x.pts.length ? none(x, 9) : ''}''',
    r'''<td class="bia-n"${!x.d && x.imp && x.imp.ii ? ` title="average ${x.imp.avg.toFixed(1)}"` : ''}>${!x.d && x.imp && x.imp.ii ? x.imp.ii : '–'}</td><td class="bia-n">${x.c.ir ? `<b>${x.c.ir}</b>${x.c.ir >= 13 ? ' <span class="bia-hi">high</span>' : ''}` : '–'}</td></tr>${x.d || !x.imp ? '' : `<tr class="bia-imp"><td></td><td class="bia-pn" style="padding-left:22px"><b>''' + LABEL + r'''</b></td><td></td>${BIA_CAT.map(k => `<td>${biaSel(pa(x.n.id), k[0], x.imp.vals[k[0]] || '', bia15, k[1] + ': ' + k[2])}</td>`).join('')}<td></td><td></td></tr>`}${x.low && !x.pts.length ? none(x, 9) : ''}''')
rep(r'''const q = Q(p.key), c = biaCalc0(q); return `<tr><td></td>${ptn(x, p)}<td>${biaSel(ta(p.key), 'il', q.il, BIA_IL, 'Inherent likelihood', 'wide')}</td>${BIA_CAT.map(k => `<td>${biaSel(ta(p.key), k[0], q[k[0]], bia15, k[1] + ': ' + k[2])}</td>`).join('')}<td class="bia-n" title="${c.ii ? 'average ' + c.avg.toFixed(1) : ''}">${c.ii || '–'}</td>''',
    r'''const q = Q(p.key), c = biaCalc0(q, p.ii); return `<tr><td></td>${ptn(x, p)}<td>${biaSel(ta(p.key), 'il', q.il, BIA_IL, 'Inherent likelihood', 'wide')}</td><td colspan="5"></td><td class="bia-n" title="''' + TITLE + r'''">${c.ii || '–'}</td>''')
NOTE = 'The impact is scored once, on the Value Process: II is the average of its categories, rounded to a whole score. A category left at – is not part of the BIA. High risk: 13 or more. A threat on an asset shared by two processes is one line, counted in both.'
rep('<p class="gm-muted">II is the average of the five categories, rounded to a whole score. High risk: 13 or more. A threat on an asset shared by two processes is one line, counted in both.</p>', '<p class="gm-muted">' + NOTE + '</p>')
G0 = 'Inherent means with no protection. The impact is scored once, on the Value Process; every threat attached in the project is one line, scored for its likelihood.'
G1 = 'Score the impact (II) on the Value Process: what the business loses if this process fails.'
G2 = 'Use the categories that apply: a category left at – is not part of the BIA.'
G5 = 'The tool multiplies each likelihood by the impact of its Value Process, then averages the lines up into the process.'
rep("a2:['Inherent means with no protection. Every threat attached in the project is one line, scored where it lands.', ['Open the threat: its register in the Threat Registry is the threat’s history.', 'Score the likelihood (IL) of that threat.', 'Score its impact in the five categories: what it does to the process this element serves.', 'The tool multiplies, then averages the lines up into the process.']],",
    "a2:['" + G0 + "', ['" + G1 + "', '" + G2 + "', 'Open the threat: its register in the Threat Registry is the threat’s history.', 'Score the likelihood (IL) of that threat.', '" + G5 + "']],")

# ---- 4. the other places that read the risk of a line: A3, the list of B, the presentation, "Copy as text"
rep(r'''const q = Q(p.key), c = biaCalc0(q); return `<tr class="bia-r1">''', r'''const q = Q(p.key), c = biaCalc0(q, p.ii); return `<tr class="bia-r1">''')
rep(r'''${x.pts.map(p => { const c = biaCalc0(Q(p.key)); return `<li>''', r'''${x.pts.map(p => { const c = biaCalc0(Q(p.key), p.ii); return `<li>''')
rep(r'''const c = biaCalc0(Q(p.key)); return `<tr>${ptn(y, p)}''', r'''const c = biaCalc0(Q(p.key), p.ii); return `<tr>${ptn(y, p)}''')
rep(r'''L.push(`${pad}${x.id} ${x.name}${p.val ? ': ' + p.val : ''} · critical ${p.crit || '-'}`);''',
    r'''L.push(`${pad}${x.id} ${x.name}${p.val ? ': ' + p.val : ''} · critical ${p.crit || '-'}`); if (!x.d && x.imp && x.imp.ii) L.push(`${pad}  impact II ${x.imp.ii} (${BIA_CAT.filter(k => x.imp.vals[k[0]]).map(k => k[1][0] + x.imp.vals[k[0]]).join(' ')})`);''')
rep(r'''const q = B.pt[pt.key] || {}, c = biaCalc0(q); L.push(''', r'''const q = B.pt[pt.key] || {}, c = biaCalc0(q, pt.ii); L.push(''')
rep(r'''IL ${c.il} × II ${c.ii} (${BIA_CAT.map(k => k[1][0] + biaN(q[k[0]])).join(' ')}) = inherent risk ${c.ir}''', r'''IL ${c.il} × II ${c.ii} = inherent risk ${c.ir}''')
assert s.count('biaCalc0(') == 7 and s.count('biaCalc0(q)') == 0 and s.count('biaCalc0(Q(p.key))') == 0, s.count('biaCalc0(')

# ---- 5. Japanese
ls = s.split('\n'); j = [k for k, l in enumerate(ls) if l.startswith('  const J = {')]; assert len(j) == 1; j = j[0]
PT = '.map(([r, t]) => [new RegExp(r), t]);'; assert ls[j + 1].startswith('  const P = [') and ls[j + 1].endswith(PT)
J = json.loads(ls[j][len('  const J = '):-1]); nJ = len(J)
assert J['Value Process'] == '価値プロセス' and J['Score the likelihood (IL) of that threat.'] == 'その脅威の発生可能性（IL）を採点します。' and J['Operational: maximum downtime'] == '業務：最大停止時間'
NEW = {
 LEDE: 'A2 では、保護のない状態の固有リスクを採点します：価値プロセスごとに該当する区分で影響度を、キャンバス上の脅威ごとに発生可能性を。ツールが掛け算し、プロセスへ平均します。',
 LABEL: 'この価値プロセスが事業に与える影響度',
 TITLE: 'その価値プロセスの影響度',
 NOTE: '影響度は価値プロセスで 1 回だけ採点します：II はその区分の平均を整数に丸めた値です。「–」のままの区分は BIA に含まれません。高リスク：13 以上。2 つのプロセスが共有する資産への脅威は 1 行で、両方に数えます。',
 G0: '「固有」とは保護のない状態のこと。影響度は価値プロセスで 1 回だけ採点します。プロジェクトで付けた脅威はそれぞれ 1 行で、発生可能性を採点します。',
 G1: '価値プロセスで影響度（II）を採点します：このプロセスが止まると事業が何を失うか。',
 G2: '該当する区分を使います：「–」のままの区分は BIA に含まれません。',
 G5: 'ツールが各発生可能性にその価値プロセスの影響度を掛け、行をプロセスへ平均します。',
}
for k, v in NEW.items(): assert k not in J, k; J[k] = v
ls[j] = '  const J = ' + json.dumps(J, ensure_ascii=False) + ';'
s = '\n'.join(ls); assert len(J) == nJ + len(NEW)

# ---- 6. the version
rep('>v711</span>', '>v712</span>'); rep('<!-- build v711 -->', '<!-- build v712 -->')
open(OUT, 'w', encoding='utf8').write(s); print('written', OUT, len(s.encode('utf8')), 'bytes ·', len(s.split('\n')), 'lines · dictionary', len(J))
