#!/usr/bin/env python3
"""v681 (Jacques, 28 Nov 2026, on his E1 slide 'THE CHECKS: ALL GREEN TO WIN', then 'yes to all'):
   (1) a person is an operator OR a controller, not both (value side and security side). One person may still operate several processes or
       control several components, and several people may control one component (separation of duties).
       New links are refused with the reason; a person who already does both is listed in Issues with two fixes, and fails check 8.
   (2) check 5 is obligatory: EVERY Value Asset (Security Asset in E2) has its three components, one of each. Check 7 reads on the components.
       The checks follow the order of the slide and are 8 in E1 and 8 in E2 (E3 = 8 + 8 + 5 = 21).
   (3) security side: a person or an asset dropped on a decomposed Security Process is refused like on the value side (it used to draw 3.7).
   (4) the three example projects follow the new rules: every asset has its code, data and hardware; a second security person controls.
   usage: p681.py v680.html v681.html"""
import sys, json
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, f'{c} != {n} :: {a[:110]}'; s = s.replace(a, b)
def cut(a, z, new, keep_z=True):
    """replace from the unique start a up to the first z after it"""
    global s
    assert s.count(a) == 1, (s.count(a), a[:90]); i = s.index(a); j = s.index(z, i); s = s[:i] + new + (s[j:] if keep_z else s[j + len(z):])

# ---------- (1) operator or controller: link rules
rep("  const bOpBlocked = (x) => /^(1\\.1|1\\.2|3\\.3|3\\.4)$/.test(x.n) && bProcDecomp(bNode(x.t)) && !(bNode(x.f) || {}).ext;",
    "  const bOpBlocked = (x) => /^(1\\.1|1\\.2|3\\.3|3\\.4)$/.test(x.n) && bProcDecomp(bNode(x.t)) && !(bNode(x.f) || {}).ext;\n"
    "  /* v681 (Jacques, 28 Nov 2026: 'You're either an operator or a controller'): a person who controls does not get an operate arrow, and the reverse. A person who already does both (a model from before the rule) keeps its arrows and is listed in Issues. */\n"
    "  const bRoleOf = (id, M) => { let op = false, ct = false; ((M || BD).edges || []).forEach(e => { if (e.f !== id) return; if (e.n === '1.2' || e.n === '3.4') op = true; else if (e.n === '1.3' || e.n === '3.5') ct = true; }); return { op, ct }; };\n"
    "  const bRoleBlocked = (x) => { const p = bNode(x.f); if (!p || !BT[p.t] || BT[p.t].c !== 'per') return false; const r = bRoleOf(p.id); return (/^(1\\.2|3\\.4)$/.test(x.n) && r.ct && !r.op) || (/^(1\\.3|3\\.5)$/.test(x.n) && r.op && !r.ct); };\n"
    "  /* v681: a person or an asset brought to a decomposed process of its own side is refused on the security side too (it used to fall through to '3.7 secures') */\n"
    "  const bDownOnly = (a, b) => { const A = BT[a.t], B = BT[b.t]; if (!A || !B || a.ext || B.c !== 'proc' || A.side !== B.side) return false; if ((A.c === 'per' || A.c === 'asset') && bProcDecomp(b)) return true; if (A.c === 'per') { const r = bRoleOf(a.id); return r.ct && !r.op; } return false; };")
rep("return bCands(a, b).map(n => ({ f:a.id, t:b.id, n })).concat(bCands(b, a).map(n => ({ f:b.id, t:a.id, n }))).filter(x => !bCtlBlocked(x) && !bOpBlocked(x)); }",
    "if (bDownOnly(a, b)) return []; return bCands(a, b).map(n => ({ f:a.id, t:b.id, n })).concat(bCands(b, a).map(n => ({ f:b.id, t:a.id, n }))).filter(x => !bCtlBlocked(x) && !bOpBlocked(x) && !bRoleBlocked(x)); }")
rep("    const A = BT[a.t], B = BT[b.t];\n    const thr = A.c === 'thr' ? A : B.c === 'thr' ? B : null, oth = thr === A ? B : A;",
    "    { const P = [a, b].find(n => BT[n.t] && BT[n.t].c === 'per'), O = P && (P === a ? b : a), o = O && BT[O.t]; if (P && o && o.side === BT[P.t].side) { const r = bRoleOf(P.id), sec = o.side === 'S', pn = P.label || 'This person';\n"
    "        if (o.c === 'proc' && r.ct && !r.op && BT[P.t].role !== 'ctl') return `${pn} controls an asset, so it cannot also operate a process: a person is an operator or a controller, not both. Use another person to operate ${O.label || 'this process'} (${sec ? '3.4' : '1.2'}).`;\n"
    "        if ((o.c === 'asset' || o.c === 'comp') && r.op && !r.ct && BT[P.t].role !== 'op') return `${pn} operates a process, so it cannot also control an asset: a person is an operator or a controller, not both. Use another person to control ${O.label || 'this asset'} (${sec ? '3.5' : '1.3'}).`; } }\n"
    "    const A = BT[a.t], B = BT[b.t];\n    const thr = A.c === 'thr' ? A : B.c === 'thr' ? B : null, oth = thr === A ? B : A;")

# ---------- (1) Issues: the kind, the reason, the candidates, the fix
rep("['cmp', 'Three components'], ['ctl', 'Controlled by a person (1.3)']];", "['cmp', 'Three components'], ['ctl', 'Controlled by a person (1.3)'], ['role', 'Operator or controller']];")
rep("    S.lowAssets.forEach(a => { if (!S.controlled(a.id)) add('ctl', a, [a.id], /^V[CDH]$/.test(a.t) ? 'is a component with no person controlling it' : 'has no person controlling it'); });\n    return I; }",
    "    S.lowAssets.forEach(a => { if (!S.controlled(a.id)) add('ctl', a, [a.id], /^V[CDH]$/.test(a.t) ? 'is a component with no person controlling it' : 'has no person controlling it'); });\n"
    "    /* v681: operator or controller, not both (value and security people) */ S.M.nodes.forEach(n => { const b = BT[n.t]; if (!b || b.c !== 'per') return; const r = bRoleOf(n.id, S.M); if (r.op && r.ct) add('role', n, [n.id], 'both operates a process and controls an asset: a person is an operator or a controller, not both'); });\n"
    "    return I; }")
rep("One person may control several components, and may also operate a process.' };",
    "One person may control several components, and several people may control one. A person who controls does not also operate a process.', role:'A person is an operator or a controller, not both. One person may operate several processes; one person may control several components; several people may control one component (separation of duties).' };")
rep("    if (x.k === 'op') { const ppl = BD.nodes.filter(n => n.t === 'VPe'); return uniq([...sibs.flatMap(k => S.operators(k)), ...par.flatMap(p => S.operators(p)), ...S.enablers(id).flatMap(a => S.controllers(a.id)), ...ppl]); }",
    "    if (x.k === 'op') { const ppl = BD.nodes.filter(n => n.t === 'VPe'); return uniq([...sibs.flatMap(k => S.operators(k)), ...par.flatMap(p => S.operators(p)), ...ppl]).filter(n => { const r = bRoleOf(n.id); return !(r.ct && !r.op); }); }")
rep("    if (x.k === 'ctl') { const ppl = BD.nodes.filter(n => n.t === 'VPe'), procs = E.filter(e => e.n === '1.1' && e.f === id).map(e => e.t); return uniq([...procs.flatMap(p => S.controllers(p)), ...procs.flatMap(p => S.operators(p)), ...ppl]); }",
    "    if (x.k === 'ctl') { const ppl = BD.nodes.filter(n => n.t === 'VPe'), own = E.filter(e => /^(1\\.1|⊃|⊂)$/.test(e.n) && (e.f === id || e.t === id)).map(e => e.f === id ? e.t : e.f), sib = own.flatMap(a => S.parts(a).map(q => q.id)); return uniq([...sib.flatMap(q => S.controllers(q)), ...ppl]).filter(n => { const r = bRoleOf(n.id); return !(r.op && !r.ct); }); }")
rep("act = `<p class=\"bd-issdo\"><b>Do:</b> pick who controls this ${/^V[CDH]$/.test(x.n.t) ? 'component' : 'asset'}${C.length ? '; the person who operates the process it enables is suggested first' : ''}.</p>${pick('Controlled by (1.3)', 'a new person')}`;",
    "act = `<p class=\"bd-issdo\"><b>Do:</b> pick who controls this ${/^V[CDH]$/.test(x.n.t) ? 'component' : 'asset'}${C.length ? ', a controller already on the canvas or a new person' : ''}.</p>${pick('Controlled by (1.3)', 'a new person')}`;\n"
    "    else if (x.k === 'role') act = `<p class=\"bd-issdo\"><b>Do:</b> keep this person in one role. A new person takes over the other arrows: name it afterwards.</p><span class=\"bd-alts\"><button class=\"bd-alt\" type=\"button\" data-bd-issdo=\"rolesplit|${x.n.id}|op\">Keep as operator · a new person controls</button><button class=\"bd-alt\" type=\"button\" data-bd-issdo=\"rolesplit|${x.n.id}|ctl\">Keep as controller · a new person operates</button></span>`;")
rep("    if ((what === 'ctldown' || what === 'ctloff') && p) { const ed = BD.edges.find(e => e.id === +cid && e.n === '1.3' && e.t === p.id);",
    "    if (what === 'rolesplit' && p && BT[p.t] && BT[p.t].c === 'per') { const mv = cid === 'op' ? /^(1\\.3|3\\.5)$/ : /^(1\\.2|3\\.4)$/, L = BD.edges.filter(e => e.f === p.id && mv.test(e.n)); if (!L.length) return; const m = { id:BD.seq++, t:p.t, x:p.x + 150, y:p.y + 50, label:'' }; BD.nodes.push(m); bAvoid(m); L.forEach(e => { e.f = m.id; }); BD.hl = null; BD.sel = 'n' + m.id; bRedraw(true); bSidePanels(); bFind([m.id]); bToast(cid === 'op' ? `A new person now controls what ${p.label || p.t} controlled: name it · Ctrl+Z undoes.` : `A new person now operates what ${p.label || p.t} operated: name it · Ctrl+Z undoes.`); return; }\n"
    "    if ((what === 'ctldown' || what === 'ctloff') && p) { const ed = BD.edges.find(e => e.id === +cid && e.n === '1.3' && e.t === p.id);")

# ---------- (2) the checks of Day 1 / E1, in the order of the slide: 1 root, 2 processes, 3 sub-processes, 4 enabled, 5 three components, 6 operated, 7 controlled, 8 operator or controller
OPV = "        [S.leaves.length > 0 && S.leaves.every(p => S.operated(p.id)), S.leaves.length ? `Every lowest process operated by a person (1.2) · ${S.leaves.filter(p => S.operated(p.id)).length} of ${S.leaves.length}` : 'Every lowest process operated by a person (1.2)', S.leaves.filter(p => !S.operated(p.id)).map(p => p.id)],"
assert s.count(OPV) == 0 or True
cut("        [S.leaves.length > 0 && S.leaves.every(p => S.operated(p.id)), S.leaves.length ? `Every lowest process operated by a person (1.2) · ", "    { d:2, t:'Day 2 · Threat & risk'",
    "        /* v681 (Jacques, 28 Nov 2026, E1 slide): every Value Asset has its three components (no longer 'if decomposed'); control is read on the components; a person is an operator or a controller. Order of the slide. */\n"
    "        (() => { const VA = S.assets.filter(a => a.t === 'VA' && !a.ext), ok = (a) => { const P = S.parts(a.id); return ['VC', 'VD', 'VH'].every(t => P.filter(q => q.t === t).length === 1); }, bad = VA.filter(a => !ok(a)); return [VA.length > 0 && !bad.length, VA.length ? `Every Value Asset has its three components, one of each (${VA.length - bad.length} of ${VA.length})` : 'Every Value Asset has its three components: one Value Code, one Value Data, one Value Hardware', bad.map(a => a.id)]; })(),\n"
    "        [S.leaves.length > 0 && S.leaves.every(p => S.operated(p.id)), S.leaves.length ? `Every lowest process operated by a person (1.2) · ${S.leaves.filter(p => S.operated(p.id)).length} of ${S.leaves.length}` : 'Every lowest process operated by a person (1.2)', S.leaves.filter(p => !S.operated(p.id)).map(p => p.id)], // ruling of 26 Oct 2026: operation lands on the lowest sub-process\n"
    "        (() => { const C = S.assets.filter(a => /^V[CDH]$/.test(a.t)), over = S.assets.filter(a => a.t === 'VA' && S.parts(a.id).length && S.controlled(a.id)), bad = C.filter(a => !S.controlled(a.id)); return [C.length > 0 && !bad.length && !over.length, C.length ? `Every code, data and hardware controlled by a person (1.3) · ${C.length - bad.length} of ${C.length}` : 'Every code, data and hardware controlled by a person (1.3)', bad.concat(over).map(a => a.id)]; })(),\n"
    "        (() => { const P = S.M.nodes.filter(n => BT[n.t] && BT[n.t].c === 'per' && BT[n.t].side === 'V'), bad = P.filter(n => { const r = bRoleOf(n.id, S.M); return r.op && r.ct; }); return [P.length > 0 && !bad.length, bad.length ? `A person operates or controls, not both · ${bad.length} ${bad.length === 1 ? 'person does' : 'people do'} both` : 'A person operates or controls, not both; one person may operate several processes or control several components', bad.map(n => n.id)]; })()]; } },\n")

# ---------- (2) E2, the mirror
cut("      [S.leaves.length > 0 && S.leaves.every(p => S.operated(p.id)), S.leaves.length ? `Every lowest security process operated by a person (3.4) · ", "  function raceChecks(id, M){",
    "      (() => { const SA = S.assets.filter(a => a.t === 'SA' && !a.ext), bad2 = SA.filter(a => !okA(a)); return [SA.length > 0 && !bad2.length, SA.length ? `Every Security Asset has its three components, one of each (${SA.length - bad2.length} of ${SA.length})` : 'Every Security Asset has its three components: one Security Code, one Security Data, one Security Hardware', bad2.map(a => a.id)]; })(),\n"
    "      [S.leaves.length > 0 && S.leaves.every(p => S.operated(p.id)), S.leaves.length ? `Every lowest security process operated by a person (3.4) · ${S.leaves.filter(p => S.operated(p.id)).length} of ${S.leaves.length}` : 'Every lowest security process operated by a person (3.4)', S.leaves.filter(p => !S.operated(p.id)).map(p => p.id)],\n"
    "      (() => { const C = S.assets.filter(a => /^S[CDH]$/.test(a.t)), bad2 = C.filter(a => !S.controlled(a.id)); return [C.length > 0 && !bad2.length && !over.length, C.length ? `Every security code, data and hardware controlled by a person (3.5) · ${C.length - bad2.length} of ${C.length}` : 'Every security code, data and hardware controlled by a person (3.5)', bad2.concat(over).map(a => a.id)]; })(),\n"
    "      (() => { const P = S.M.nodes.filter(n => BT[n.t] && BT[n.t].c === 'per' && BT[n.t].side === 'S'), bad2 = P.filter(n => { const r = bRoleOf(n.id, S.M); return r.op && r.ct; }); return [P.length > 0 && !bad2.length, bad2.length ? `A security person operates or controls, not both · ${bad2.length} ${bad2.length === 1 ? 'person does' : 'people do'} both` : 'A security person operates or controls, not both; one person may operate several processes or control several components', bad2.map(n => n.id)]; })()]; }\n")

# the written lists of the race view
rep("'Every lowest sub-process enabled by a Value Asset (1.1)', 'Every lowest process operated by a person (1.2)', 'Every lowest asset controlled by a person (1.3)', 'Every decomposed asset has its three components, one of each: Value Code, Value Data, Value Hardware'] },",
    "'Every lowest sub-process enabled by a Value Asset (1.1)', 'Every Value Asset has its three components: one Value Code, one Value Data, one Value Hardware', 'Every lowest process operated by a person (1.2)', 'Every code, data and hardware controlled by a person (1.3)', 'A person operates or controls, not both; one person may operate several processes or control several components'] },")
rep("'Every lowest security sub-process enabled by a Security Asset (3.3)', 'Every lowest security process operated by a person (3.4)', 'Every lowest security asset controlled by a person (3.5)', 'Every decomposed security asset has its three components, one of each: Security Code, Security Data, Security Hardware'] },",
    "'Every lowest security sub-process enabled by a Security Asset (3.3)', 'Every Security Asset has its three components: one Security Code, one Security Data, one Security Hardware', 'Every lowest security process operated by a person (3.4)', 'Every security code, data and hardware controlled by a person (3.5)', 'A security person operates or controls, not both; one person may operate several processes or control several components'] },")

# ---------- (4) the three example projects follow the rules
# an asset of an example that had no components gets them, named after the asset; its controller controls the three
rep("        else { const ctl = add('VPe', p[5], 590, y + 110); L(ctl, va, '1.3'); B.el[va] = { sens:x[4] }; if (BIA_EXX[key][0] === i) {",
    "        else { const ctl = add('VPe', p[5], 550, y + 300); ['VC', 'VH', 'VD'].forEach((t, j) => { const c = add(t, p[1] + ' · ' + (t === 'VC' ? 'Code' : t === 'VD' ? 'Data' : 'Hardware'), 380 + j * 170, y + 170); L(c, va, '1.1'); L(ctl, c, '1.3'); }); lane = 470; B.el[va] = { sens:x[4] }; if (BIA_EXX[key][0] === i) {")
# security side of the worked target: the two Security Assets get their components, a second Security Person controls them, the first only operates
rep("L(spe, spr1, '3.4'); L(spe, spr2, '3.4'); L(spe, sa1, '3.5'); L(spe, sa2, '3.5');",
    "L(spe, spr1, '3.4'); L(spe, spr2, '3.4'); { const sct = add('SPe', 'Security platform administrators', 1570, y + 260); [[sa1, F[4][1], y + 70], [sa2, F[5][1], y + 450]].forEach(([sa, nm, yy]) => ['SC', 'SD', 'SH'].forEach((t, j) => { const c = add(t, nm + ' · ' + (t === 'SC' ? 'Code' : t === 'SD' ? 'Data' : 'Hardware'), 1380, yy - 115 + j * 115); L(c, sa, '3.3'); L(sct, c, '3.5'); })); }")
rep("return { nodes, edges, seq:seq + 10, vb:{ x:0, y:0, w:1420, h:y + 40 }, notes }; }", "return { nodes, edges, seq:seq + 10, vb:{ x:0, y:0, w:1700, h:y + 60 }, notes }; }")

# the name of a component made of the asset's name and ' · Code / Data / Hardware' is drawn in Japanese when the asset's name is in the dictionary
rep("const k = String(t || '').replace(/\\s+/g, ' ').trim(); if (Object.prototype.hasOwnProperty.call(window.USM_J, k)) { const j = window.USM_J[k], per = Math.max(5, Math.floor(w / 1.8));",
    "const k = String(t || '').replace(/\\s+/g, ' ').trim(), HJ = (x) => Object.prototype.hasOwnProperty.call(window.USM_J, x), cm = /^(.+) · (Code|Data|Hardware)$/.exec(k), kj = HJ(k) ? window.USM_J[k] : cm && HJ(cm[1]) && HJ(cm[2]) ? window.USM_J[cm[1]] + ' · ' + window.USM_J[cm[2]] : null; if (kj != null) { const j = kj, per = Math.max(5, Math.floor(w / 1.8));")

# the goal of Day 1 says it too: every asset has its components; one set of people operates, another controls
OLDG = "the Value Assets that enable them and, where an asset can be decomposed, its code, data and hardware, and the people who operate the lowest processes and control the lowest assets."
NEWG = "the Value Assets that enable them, each with its code, data and hardware, the people who operate the lowest processes, and the people who control the code, data and hardware."
assert s.count(OLDG) == 2; s = s.replace(OLDG, NEWG)

# ---------- Japanese
ls = s.split('\n'); jl = [n for n, l in enumerate(ls) if l.startswith('  const J = {')][0]; J = json.loads(ls[jl][len('  const J = '):-1])
def addJ(k, v):
    assert k not in J, k; J[k] = v
OLD = [k for k in J if k.endswith('One person may control several components, and may also operate a process.')]
assert len(OLD) == 1
addJ(OLD[0].replace('One person may control several components, and may also operate a process.', 'One person may control several components, and several people may control one. A person who controls does not also operate a process.'),
     J[OLD[0]].replace('1人が複数のコンポーネントをコントロールでき、プロセスを運用することもできます。', '1人が複数のコンポーネントをコントロールでき、1つのコンポーネントを複数の人がコントロールすることもできます。コントロールする人は、プロセスを運用しません。'))
assert J[OLD[0]] != list(J.values())[-1]
GK = [k for k in J if k.endswith(NEWG)]; assert len(GK) == 1
J[GK[0]] = '対象を完成させます。分離できるところまで掘り下げます：組織が創出する価値、価値プロセスとそのサブプロセス、それらを支える価値資産とそれぞれのコード・データ・ハードウェア、最下層プロセスを運用する人、そしてコード・データ・ハードウェアをコントロールする人。'
for k, v in {
 'Every Value Asset has its three components: one Value Code, one Value Data, one Value Hardware': 'すべての価値資産に3つのコンポーネントがある：価値コード1つ、価値データ1つ、価値ハードウェア1つ',
 'Every code, data and hardware controlled by a person (1.3)': 'すべてのコード・データ・ハードウェアを人がコントロールする（1.3）',
 'A person operates or controls, not both; one person may operate several processes or control several components': '人は運用するかコントロールするかのどちらかで、両方ではない。1人が複数のプロセスを運用でき、複数のコンポーネントをコントロールできる',
 'Every Security Asset has its three components: one Security Code, one Security Data, one Security Hardware': 'すべてのセキュリティ資産に3つのコンポーネントがある：セキュリティコード1つ、セキュリティデータ1つ、セキュリティハードウェア1つ',
 'Every security code, data and hardware controlled by a person (3.5)': 'すべてのセキュリティコード・データ・ハードウェアを人がコントロールする（3.5）',
 'A security person operates or controls, not both; one person may operate several processes or control several components': 'セキュリティ側の人間は運用するかコントロールするかのどちらかで、両方ではない。1人が複数のプロセスを運用でき、複数のコンポーネントをコントロールできる',
 'Operator or controller': '運用者かコントローラー',
 'both operates a process and controls an asset: a person is an operator or a controller, not both': 'はプロセスの運用と資産のコントロールの両方をしています：人は運用者かコントローラーのどちらかで、両方ではありません',
 'A person is an operator or a controller, not both. One person may operate several processes; one person may control several components; several people may control one component (separation of duties).': '人は運用者かコントローラーのどちらかで、両方ではありません。1人が複数のプロセスを運用でき、1人が複数のコンポーネントをコントロールでき、1つのコンポーネントを複数の人がコントロールできます（職務の分離）。',
 'keep this person in one role. A new person takes over the other arrows: name it afterwards.': 'この人の役割を1つにします。もう一方の矢印は新しい人が引き継ぎます。あとで名前を付けてください。',
 'Keep as operator · a new person controls': '運用者として残す · 新しい人がコントロールする',
 'Keep as controller · a new person operates': 'コントローラーとして残す · 新しい人が運用する',
 'pick who controls this asset, a controller already on the canvas or a new person.': 'この資産をコントロールする人を選びます。キャンバス上のコントローラー、または新しい人。',
 'pick who controls this component, a controller already on the canvas or a new person.': 'このコンポーネントをコントロールする人を選びます。キャンバス上のコントローラー、または新しい人。',
 'pick who controls this component.': 'このコンポーネントをコントロールする人を選びます。',
 'Security platform administrators': 'セキュリティ基盤の管理者',
}.items():
    if k in J: continue
    addJ(k, v)
ls[jl] = '  const J = ' + json.dumps(J, ensure_ascii=False) + ';'; s = '\n'.join(ls)
PEND = "]].map(([r, t]) => [new RegExp(r), t]);\n  window.USM_J = J;"
assert s.count(PEND) == 1
NEWP = [
 ["^Every Value Asset has its three components, one of each \\((\\d+) of (\\d+)\\)$", "すべての価値資産に3つのコンポーネントが1つずつある（$2 中 $1）"],
 ["^Every Security Asset has its three components, one of each \\((\\d+) of (\\d+)\\)$", "すべてのセキュリティ資産に3つのコンポーネントが1つずつある（$2 中 $1）"],
 ["^Every code, data and hardware controlled by a person \\(1\\.3\\) · (\\d+) of (\\d+)$", "すべてのコード・データ・ハードウェアを人がコントロールする（1.3） · $2 中 $1"],
 ["^Every security code, data and hardware controlled by a person \\(3\\.5\\) · (\\d+) of (\\d+)$", "すべてのセキュリティコード・データ・ハードウェアを人がコントロールする（3.5） · $2 中 $1"],
 ["^A person operates or controls, not both · (\\d+) (?:person does|people do) both$", "人は運用するかコントロールするかのどちらかで、両方ではない · $1 人が両方をしている"],
 ["^A security person operates or controls, not both · (\\d+) (?:person does|people do) both$", "セキュリティ側の人間は運用するかコントロールするかのどちらかで、両方ではない · $1 人が両方をしている"],
 ["^\\((.+)\\) both operates a process and controls an asset: a person is an operator or a controller, not both$", "（$1）はプロセスの運用と資産のコントロールの両方をしています：人は運用者かコントローラーのどちらかで、両方ではありません"],
 ["^(.+) controls an asset, so it cannot also operate a process: a person is an operator or a controller, not both\\. Use another person to operate (.+) \\((1\\.2|3\\.4)\\)\\.$", "$1 は資産をコントロールしているため、プロセスを運用することはできません：人は運用者かコントローラーのどちらかで、両方ではありません。$2 の運用（$3）には別の人を使ってください。"],
 ["^(.+) operates a process, so it cannot also control an asset: a person is an operator or a controller, not both\\. Use another person to control (.+) \\((1\\.3|3\\.5)\\)\\.$", "$1 はプロセスを運用しているため、資産をコントロールすることはできません：人は運用者かコントローラーのどちらかで、両方ではありません。$2 のコントロール（$3）には別の人を使ってください。"],
 ["^A new person now controls what (.+) controlled: name it · Ctrl\\+Z undoes\\.$", "$1 がコントロールしていたものを、新しい人がコントロールします。名前を付けてください · Ctrl+Z で元に戻せます。"],
 ["^A new person now operates what (.+) operated: name it · Ctrl\\+Z undoes\\.$", "$1 が運用していたものを、新しい人が運用します。名前を付けてください · Ctrl+Z で元に戻せます。"],
]
s = s.replace(PEND, "]," + ",".join(json.dumps(p, ensure_ascii=False) for p in NEWP) + "].map(([r, t]) => [new RegExp(r), t]);\n  window.USM_J = J;")

rep('<!-- build v680 -->', '<!-- build v681 -->')
open(dst, 'w', encoding='utf8').write(s); print('ok', len(s))
