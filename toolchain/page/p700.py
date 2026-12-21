#!/usr/bin/env python3
"""v700 (Jacques, 4 Dec 2026 12:07, with a screenshot of the master v699, Workbench > Work period > my project: the left panel
   'Issues · 0 — No issue in the value model: ... every asset its controller.', the main panel 'Check · Day 1 · 6 of 8' with
   'Every Value Asset has its three components, one of each (0 of 3)' and 'Every code, data and hardware controlled by a person (1.3)'
   in red: "Here we have a view in the left panel that there are no issues, and in my main panel at the top, it says I have 2 left.
   And I think that is related to the fact that we added the rule that you had to decompose your assets to its components. This is a
   little bug, right?")
   It is a bug, and his reading of the cause is right. On 28 Nov (v681, his E1 slide, 'yes to all') the rule became: every Value
   Asset has its three components (no longer 'if decomposed'); control is read on the components. v681 changed the checks of Day 1
   and of the races. It did NOT change the Issues list, which still applied the rule of 11 and 12 Nov (an asset may stay whole;
   a whole asset is controlled itself). So a model with whole assets, each with its person, had Issues 0 and Day 1 6 of 8.
   IN THE PROJECT (Workbench > Work period, where the Day 1 check is), the Issues list now applies the rule of 28 Nov, as the check does:
   1. Kind 'Three components': a Value Asset with NO component is an issue too ('has no components: it needs its code, its data and
      its hardware'), with the three '＋ Add Value Code / Data / Hardware' buttons the list already had for an asset with one or two
      components. (External Digital Systems are left out, as in the check.)
   2. Kind 'Controlled by a person (1.3)': read on the components only. A Value Asset is no longer asked for a controller of its
      own (the list used to say 'has no person controlling it' and offer to link a person to the asset, which the rule of 28 Nov
      makes an error as soon as the asset has its components).
   3. The three sentences that stated the old rule say the new one: the rule under 'Three components', the rule under
      'Controlled by a person (1.3)', and the sentence shown when there is no issue.
   4. Japanese for the new sentences (my translation, with the words of the lexicon).
   IN FREE BUILD (the Build menu) NOTHING CHANGES: there is no Day 1 check there, and a picture at Level 1 or Level 2 draws an asset
   whole, with its person on the asset (the Manual of v682: 'In free Build an asset may still be drawn whole, for a Level 1 or
   Level 2 picture'; the default example of Build is such a picture). The list and its sentences stay there as they were.
   (A first build of v700 applied the rule in free Build as well; it was replaced before any full run.)
   5. The '＋ Add Value …' buttons on an asset at the bottom edge of the canvas: the canvas gets room below first (as its '+▼' button
      gives), so that the three components land in a row under their asset instead of being scattered. Only for an asset that has
      no component yet, a case the list did not offer before.
   The Day 4 sheet's line 'the tool finds N rule breaks on this canvas' reads a team's project: it counts a whole asset as a rule break.
   NOT changed: the checks (Day 1, E1, E2, E3), the canvas link rules (a person can still be linked to an asset that has no
   component yet; once the asset has its components the list offers 'Move the control to the components', as before), the security
   side (the Issues list reads the value model only), the icon descriptions.
   No new button kind, no new input, no listener, no database operation, no stored value.
   usage: p700.py v699.html v700.html [version]"""
import sys, json, re
src, dst = sys.argv[1:3]; V = sys.argv[3] if len(sys.argv) > 3 else 'v700'
s = open(src, encoding='utf8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, f'{c} != {n} :: {a[:100]}'; s = s.replace(a, b)

NONE = 'has no components: it needs its code, its data and its hardware'
WHY_CMP = 'Every Value Asset has its three components: one Value Code, one Value Data and one Value Hardware. No asset stays whole, and none has two of a kind.'
WHY_CTL = 'Each code, data and hardware is controlled by a person (1.3): who configures and changes it. Control lands on the three components and not on the Value Asset: a person on the asset is an error. One person may control several components, and several people may control one. A person who controls does not also operate a process.'
NOISS = 'No issue in the value model: every parent has two or more children, every lowest process its asset and its operator, every asset its three components, every component its controller.'
for x in (NONE, WHY_CMP, WHY_CTL, NOISS): assert "'" not in x and '"' not in x and '`' not in x

# ---- 0. where the rule of 28 Nov applies: the project (bWork), and a team's project read by the Day 4 sheet (wk = true). Free Build: as before
OLDWHY_CMP = 'A Value Asset decomposes into exactly three components: one Value Code, one Value Data and one Value Hardware. Where an asset is decomposed, all three are there, one of each.'
OLDWHY_CTL = 'Each lowest asset is controlled by a person (1.3): who configures and changes it. An asset with no components is controlled itself. Where a Value Asset is decomposed into code, data and hardware, control lands on each component and not on the asset: a person on the asset is then an error. One person may control several components, and several people may control one. A person who controls does not also operate a process.'
OLDNOISS = 'No issue in the value model: every parent has two or more children, every lowest process its asset and its operator, every asset its controller.'
rep("function bIssues(M){ const S = bShape(M), E = S.M.edges, I = [], add = (k, n, ids, t) => I.push({ k, n, ids, t });",
    "function bIssues(M, wk){ const S = bShape(M), E = S.M.edges, I = [], add = (k, n, ids, t) => I.push({ k, n, ids, t }), D1 = wk == null ? bWork : !!wk; /* v700 (Jacques, 4 Dec 2026: 'Here we have a view in the left panel that there are no issues, and in my main panel at the top, it says I have 2 left'): D1 = the rule of 28 Nov (v681) applies, as in the Day 1 check — in the project every Value Asset has its three components and control is read on the components. In free Build an asset may still be drawn whole (a Level 1 or Level 2 picture) and is then controlled itself, as before */")
rep("bIssues(BIAV.M).length", "bIssues(BIAV.M, true).length")

# ---- 1. 'Three components': in the project an asset with no component at all is an issue as well
rep("S.assets.filter(a => a.t === 'VA').forEach(a => { const P = S.parts(a.id); if (!P.length) return; const miss = ['VC', 'VD', 'VH'].filter(t => !P.some(q => q.t === t)); if (miss.length) { add('cmp', a, [a.id], 'is decomposed but has no ' + miss.map(t => BT[t].n).join(' and no ')); I[I.length - 1].miss = miss; }",
    "S.assets.filter(a => a.t === 'VA').forEach(a => { const P = S.parts(a.id); if (!P.length && !(D1 && !a.ext)) return; const miss = ['VC', 'VD', 'VH'].filter(t => !P.some(q => q.t === t)); if (miss.length) { add('cmp', a, [a.id], P.length ? 'is decomposed but has no ' + miss.map(t => BT[t].n).join(' and no ') : '" + NONE + "'); I[I.length - 1].miss = miss; }")

# ---- 2. 'Controlled by a person (1.3)': in the project, read on the components only
rep("S.lowAssets.forEach(a => { if (!S.controlled(a.id)) add('ctl', a, [a.id],",
    "S.lowAssets.forEach(a => { if (D1 && a.t === 'VA') return; /* v700: in the project a Value Asset is not asked for a controller of its own; it is asked for its components, above */ if (!S.controlled(a.id)) add('ctl', a, [a.id],")

# ---- 2b. the '＋ Add Value Code / Data / Hardware' buttons, now offered for an asset that has no component yet (a case the list never
#      offered before): the first component goes under the asset, as before in the code; where the asset sits at the bottom edge of
#      the canvas that place is outside it and the three components were scattered around. The canvas gets room below first, as its
#      own '+▼' button gives (tests/probe_place700.py). Nothing changes for an asset that already has one or two components.
rep("label:'' }; BD.nodes.push(m); bAvoid(m); const down = e0 && e0.f === p.id;",
    "label:'' }; /* v700: the first component of an asset goes under it; an asset at the bottom edge of the canvas gets room below first, as the +▼ button gives, so that its components land in a row under it */ if (!P.length) { let g = 0; while (m.y > bLim().y1 && g++ < 3) { const v = Object.assign({}, VB()); v.h += GROW_Y; BD.vb = v; } } BD.nodes.push(m); bAvoid(m); const down = e0 && e0.f === p.id;")

# ---- 3. the three sentences: in the project the rule of 28 Nov; in free Build the sentences stay as they were
assert s.count("cmp:'" + OLDWHY_CMP + "'") == 1 and s.count("ctl:'" + OLDWHY_CTL + "'") == 1
rep("several people may control one component (separation of duties).' };",
    "several people may control one component (separation of duties).' }; const ISS_WHY_D1 = { cmp:'" + WHY_CMP + "', ctl:'" + WHY_CTL + "' }; /* v700: the rule sentences shown in the project (rule of 28 Nov); free Build keeps those of ISS_WHY */")
rep("<p class=\"gm-muted bd-isswhy\">${usmColor(ISS_WHY[k] || '')}</p>",
    "<p class=\"gm-muted bd-isswhy\">${usmColor((bWork && ISS_WHY_D1[k]) || ISS_WHY[k] || '')}</p>")
rep("if (!all.length) return '<p class=\"gm-note\"><i class=\"ck\">✓</i> " + OLDNOISS + "</p>';",
    "if (!all.length) return '<p class=\"gm-note\"><i class=\"ck\">✓</i> ' + (bWork ? '" + NOISS + "' : '" + OLDNOISS + "') + '</p>';")

# ---- 4. Japanese
ls = s.split('\n'); j = [k for k, l in enumerate(ls) if l.startswith('  const J = {')]; assert len(j) == 1; j = j[0]
PT = '.map(([r, t]) => [new RegExp(r), t]);'; assert ls[j + 1].startswith('  const P = [') and ls[j + 1].endswith(PT)
J = json.loads(ls[j][len('  const J = '):-1]); P = json.loads(ls[j + 1][len('  const P = '):-len(PT)])
NEW = {
 NONE: 'にはコンポーネントがありません：コード・データ・ハードウェアが必要です',
 WHY_CMP: 'すべての価値資産に3つのコンポーネントがあります：価値コード1つ、価値データ1つ、価値ハードウェア1つ。分離しないままの資産は認められません。同じ種類は1つだけです。',
 WHY_CTL: '各コード・データ・ハードウェアは人がコントロールします（1.3）：設定し変更する人です。コントロールは3つのコンポーネントに置き、価値資産には置きません。資産に人を結ぶのは誤りです。1人が複数のコンポーネントをコントロールでき、1つのコンポーネントを複数の人がコントロールすることもできます。コントロールする人は、プロセスを運用しません。',
 NOISS: '価値モデルに課題はありません：すべての親に子が2つ以上、すべての最下層プロセスに資産と運用者、すべての資産に3つのコンポーネント、すべてのコンポーネントにコントロールする人が揃っています。',
}
for k, v in NEW.items(): assert k not in J, k; J[k] = v
# the line of the list as the page shows it: ' (name of the asset) has no components: …'
PN = [['^\\((.+)\\) ' + re.escape(NONE).replace('\\ ', ' ') + '$', '（$1）' + NEW[NONE]]]
for r, t in PN: assert not any(x[0] == r for x in P), r; re.compile(r); P.append([r, t])
ls[j] = '  const J = ' + json.dumps(J, ensure_ascii=False) + ';'; ls[j + 1] = '  const P = ' + json.dumps(P, ensure_ascii=False) + PT
s = '\n'.join(ls); print('J added', len(NEW), '· P added', len(PN), '· J', len(J), '· P', len(P))

# ---- the same reading as the page's translator, to try the new entries here (tests/t_k700.py tries them in the page)
RX = [(re.compile(r), t) for r, t in P]
def tr(x):
    k = re.sub(r'\s+', ' ', x).strip()
    if not k: return None
    if k in J: return J[k]
    for r, t in RX:
        m = r.search(k)
        if m: return r.sub(lambda mm: re.sub(r'\$(\d)', lambda q: mm.group(int(q.group(1))) or '', t), k, count=1)
    return None
TRY = [NONE, ' (Mission planning system) ' + NONE, WHY_CMP, WHY_CTL, NOISS]
for x in TRY:
    t = tr(x); print('   ', x[:70], '=>', (t or '')[:70]); assert t and t != x and not re.search(r'[A-Za-z]{4,}', t.replace('Mission planning system', '')), x
rep('>v699</span>', '>' + V + '</span>'); rep('<!-- build v699 -->', '<!-- build ' + V + ' -->')
open(dst, 'w', encoding='utf8').write(s); print('ok', len(s))
