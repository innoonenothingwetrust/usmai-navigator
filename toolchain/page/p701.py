#!/usr/bin/env python3
"""v701 (Jacques, 4 Dec 2026 15:25: "agree", on my advice "yes to the first" of three points left open after v700; the first was
   "list them": 'if the canvas has no Digital System, the Day 1 check shows "A Digital System at the root" and 7 of 8, while the left
   panel still says "Issues · 0". The same happens with a second Digital System. On your word: the Issues list names these two cases
   too, in the project only.')
   IN THE PROJECT (Workbench > Work period, where the Day 1 check is; D1 of v700), the Issues list now names both:
   1. No Digital System on the canvas: every top Value Process is listed under "In a Digital System" with the sentence the list
      already had ('is not composed in a Digital System'). Until now such a process was listed only once a Digital System existed.
      The "Do:" of that line gets a button, "＋ Add a Digital System": it places one Digital System at the root of the top Value
      Processes and composes every top Value Process that is in none in it (the rule of Day 1: one Digital System at the root,
      every Value Process composed in it). Where it stands: above them, 160 up and half-way between them, when they stand in a
      row (or there is one); left of them, 200 out and half-way down, when they stand in a column, as the example projects are
      drawn. The row of canvas buttons (Make space … zoom) lies over the top of the canvas: when the spot is nearer than 160 to
      the top edge (100 to the left edge), the canvas gets room on that side first, as its "+▲" ("◀+") button gives.
   2. A second Digital System (External Digital Systems do not count, as in the check): each Digital System but the root is listed
      under the same group: 'is a second Digital System: the value model has one, at its root'. The root is the one with the most
      Value Processes composed in it (the first placed when equal). "Do:" offers "Move its N Value Processes into DS · name" while
      something is composed in it, then "Remove this Digital System"; the sentence also says to tick External · third party when
      it is a provider.
   3. The rule shown under the group "In a Digital System" in the project says both: 'The value model has one Digital System at
      its root, and every Value Process is composed in it.'
   4. Japanese for the new texts (my translation, with the words of the lexicon). Five older patterns of the Issues list wrote
      "Value Code / Data / Hardware" in English inside a Japanese sentence (the button read "＋ Value Code を追加"): they now write
      価値コード, 価値データ, 価値ハードウェア.
   IN FREE BUILD (the Build menu) NOTHING CHANGES: no Day 1 check there; a picture may have no Digital System or show two.
   The Day 4 sheet's line 'the tool finds N rule breaks on this canvas' reads a team's project with the project rule (v700), so it
   counts these too.
   NOT changed: the checks, the link rules, the other kinds of issue, the security side, the races.
   New in the source: three buttons of the Issues list ("＋ Add a Digital System", "Move its N Value Process(es) into …", "Remove
   this Digital System"), handled by the existing bIssDo through the existing attribute data-bd-issdo. They change the canvas model
   in memory (BD.nodes, BD.edges, BD.vb), which is saved as every other change of the canvas is saved. No new listener, no new
   database call, no new stored value.
   usage: p701.py v700.html v701.html [version]"""
import sys, json, re
src, dst = sys.argv[1:3]; V = sys.argv[3] if len(sys.argv) > 3 else 'v701'
s = open(src, encoding='utf8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, f'{c} != {n} :: {a[:100]}'; s = s.replace(a, b)

SECOND = 'is a second Digital System: the value model has one, at its root'
WHY_DS = 'The value model has one Digital System at its root, and every Value Process is composed in it.'
DO_MOVE = 'keep one Digital System: move what is composed in it into the other one. If it is a provider outside your organisation, select it and tick External · third party on the right instead.'
DO_DEL = 'remove it: nothing is composed in it. If it is a provider outside your organisation, select it and tick External · third party on the right instead.'
B_NEW = '＋ Add a Digital System'
B_DEL = 'Remove this Digital System'
T_DEL = 'Digital System removed · Ctrl+Z undoes.'
for x in (SECOND, WHY_DS, DO_MOVE, DO_DEL, B_NEW, B_DEL, T_DEL): assert "'" not in x and '"' not in x and '`' not in x and '$' not in x

# ---- 1. no Digital System: in the project a top Value Process in no Digital System is listed even when the canvas has none
rep("if (p.t === 'VPr' && !par.length && !S.dsOf(p.id) && S.ds.length) add('ds', p, [p.id], 'is not composed in a Digital System');",
    "if (p.t === 'VPr' && !par.length && !S.dsOf(p.id) && (S.ds.length || D1)) add('ds', p, [p.id], 'is not composed in a Digital System'); /* v701 (Jacques, 4 Dec 2026, 'agree' to 'list them'): in the project the line is there when the canvas has no Digital System at all, as the Day 1 check says 'A Digital System at the root' */")

# ---- 2. a second Digital System: in the project every Digital System but the root is listed (External Digital Systems are not in S.ds)
rep("if (ps.length === 1) { add('two', d, [d.id, ps[0].id], 'is composed of only one Value Process'); I[I.length - 1].child = ps[0]; } });",
    "if (ps.length === 1) { add('two', d, [d.id, ps[0].id], 'is composed of only one Value Process'); I[I.length - 1].child = ps[0]; } }); /* v701: the Day 1 check says 'N Digital Systems · the root is one'; the list names each one but the root (the one with the most Value Processes composed in it; the first placed when equal) */ if (D1 && S.ds.length > 1) { const cnt = (d) => S.vprTop.filter(p => S.dsOf(p.id) && S.dsOf(p.id).id === d.id).length, root = S.ds.slice().sort((a, b) => cnt(b) - cnt(a) || a.id - b.id)[0]; S.ds.forEach(d => { if (d.id === root.id) return; add('ds', d, [d.id], '" + SECOND + "'); I[I.length - 1].extra = { root, n: E.filter(e => e.n === '⊂' && e.f === d.id).length }; }); }")

# ---- 3. the rule under the group, in the project
rep("const ISS_WHY_D1 = { cmp:'", "const ISS_WHY_D1 = { ds:'" + WHY_DS + "', cmp:'")

# ---- 4. what to do: the buttons
rep("else if (x.k === 'ds') act = C.length ? `<p class=\"bd-issdo\"><b>Do:</b> compose it in the Digital System.</p>${pick('Composed in', '')}` : `<p class=\"bd-issdo\"><b>Do:</b> place a Digital System and compose this process in it.</p>`;",
    "else if (x.k === 'ds' && x.extra) act = x.extra.n ? `<p class=\"bd-issdo\"><b>Do:</b> " + DO_MOVE + "</p><span class=\"bd-alts\"><button class=\"bd-alt\" type=\"button\" data-bd-issdo=\"dsmove|${x.n.id}|${x.extra.root.id}\">Move its ${x.extra.n} Value Process${x.extra.n === 1 ? '' : 'es'} into ${esc(nmT(x.extra.root))}</button></span>` : `<p class=\"bd-issdo\"><b>Do:</b> " + DO_DEL + "</p><span class=\"bd-alts\"><button class=\"bd-alt\" type=\"button\" data-bd-issdo=\"dsdel|${x.n.id}|${x.extra.root.id}\">" + B_DEL + "</button></span>`; /* v701 */\n"
    "    else if (x.k === 'ds') act = C.length ? `<p class=\"bd-issdo\"><b>Do:</b> compose it in the Digital System.</p>${pick('Composed in', '')}` : `<p class=\"bd-issdo\"><b>Do:</b> place a Digital System and compose this process in it.</p><span class=\"bd-alts\"><button class=\"bd-alt\" type=\"button\" data-bd-issdo=\"newds|${x.n.id}|0\">" + B_NEW + "</button></span>`;")

# ---- 5. the three actions, in the existing handler of the list's buttons
rep("function bIssDo(what, pid, cid){ if (BD.frozen) { bToast('Your model is frozen. Unfreeze it to change it.', true); return; } const p = bNode(+pid);",
    "function bIssDo(what, pid, cid){ if (BD.frozen) { bToast('Your model is frozen. Unfreeze it to change it.', true); return; } const p = bNode(+pid);\n"
    "    /* v701: the canvas has no Digital System — one is placed at the root of the top Value Processes (above a row of them, 160 up; left of a column of them, 200 out, as the example projects are drawn) and every top Value Process that is in none is composed in it. The row of canvas buttons covers the first 130 or so units under the top edge at a laptop window, and the ◀+ button the left edge: when the spot is nearer than 160 to the top (100 to the left), the canvas gets room on that side first, as its +▲ (◀+) button gives */\n"
    "    if (what === 'newds') { const S0 = bShape(), T = S0.vprTop.filter(q => !S0.dsOf(q.id)); if (!p || S0.ds.length || !T.length) return; const xs = T.map(q => q.x), ys = T.map(q => q.y), avg = (a) => Math.round(a.reduce((u, w) => u + w, 0) / a.length), col = Math.max(...ys) - Math.min(...ys) > Math.max(...xs) - Math.min(...xs), m = { id:BD.seq++, t:'DS', x:col ? Math.min(...xs) - 200 : avg(xs), y:col ? avg(ys) : Math.min(...ys) - 160, label:'' }; if (!col && m.y < VB().y + 160) { const v = Object.assign({}, VB()); v.y -= GROW_Y; v.h += GROW_Y; BD.vb = v; m.y = Math.max(m.y, v.y + 160); } if (col && m.x < VB().x + 100) { const v = Object.assign({}, VB()); v.x -= GROW_X; v.w += GROW_X; BD.vb = v; m.x = Math.max(m.x, v.x + 100); } BD.nodes.push(m); bAvoid(m); T.forEach(q => BD.edges.push({ id:BD.seq++, f:m.id, t:q.id, n:'⊂' })); BD.hl = null; BD.sel = 'n' + m.id; bRedraw(true); bSidePanels(); bScrollTo(m.x, m.y); bToast(`Digital System added: ${T.length} Value Process${T.length === 1 ? '' : 'es'} composed in it. Name it on the right · Ctrl+Z undoes.`); setTimeout(() => { const l = $('bd-label'); if (l) l.focus(); }, 0); return; }\n"
    "    /* v701: a second Digital System — what is composed in it moves to the root; an empty one is removed with its arrows */\n"
    "    if (what === 'dsmove' || what === 'dsdel') { const r = bNode(+cid); if (!p || !r || p.t !== 'DS' || r.t !== 'DS' || p.ext || r.id === p.id) return; const mine = BD.edges.filter(e => e.n === '⊂' && e.f === p.id);\n"
    "      if (what === 'dsmove') { if (!mine.length) return; mine.forEach(e => { e.f = r.id; }); const seen = new Set(); BD.edges = BD.edges.filter(e => { if (e.n !== '⊂' || e.f !== r.id) return true; if (seen.has(e.t)) return false; seen.add(e.t); return true; }); BD.hl = null; BD.sel = 'n' + p.id; bRedraw(true); bSidePanels(); bFind([p.id]); bToast(`${mine.length} Value Process${mine.length === 1 ? '' : 'es'} moved into ${r.label || 'the other Digital System'} · Ctrl+Z undoes.`); return; }\n"
    "      if (mine.length) return; BD.edges = BD.edges.filter(e => e.f !== p.id && e.t !== p.id); BD.nodes = BD.nodes.filter(m => m.id !== p.id); BD.hl = null; BD.sel = 'n' + r.id; bRedraw(true); bSidePanels(); bFind([r.id]); bToast('" + T_DEL + "'); return; }")

# ---- 6. Japanese
ls = s.split('\n'); j = [k for k, l in enumerate(ls) if l.startswith('  const J = {')]; assert len(j) == 1; j = j[0]
PT = '.map(([r, t]) => [new RegExp(r), t]);'; assert ls[j + 1].startswith('  const P = [') and ls[j + 1].endswith(PT)
J = json.loads(ls[j][len('  const J = '):-1]); P = json.loads(ls[j + 1][len('  const P = '):-len(PT)])
TICK = '組織の外の提供者である場合は、代わりにそれを選択し、右側で「外部 · 第三者」にチェックを入れます。'
NEW = {
 SECOND: 'は2つ目のデジタルシステムです：価値モデルのデジタルシステムは根に1つだけです',
 WHY_DS: '価値モデルは根にデジタルシステムを1つ持ち、すべての価値プロセスがその中に構成されます。',
 DO_MOVE: 'デジタルシステムは1つにします：その中に構成されているものを、もう一方に移します。' + TICK,
 DO_DEL: '削除します：その中には何も構成されていません。' + TICK,
 B_NEW: '＋ デジタルシステムを追加',
 B_DEL: 'このデジタルシステムを削除',
 T_DEL: 'デジタルシステムを削除しました · Ctrl+Z で元に戻せます。',
}
for k, v in NEW.items(): assert k not in J, k; J[k] = v
PN = [
 ['^\\((.+)\\) ' + re.escape(SECOND).replace('\\ ', ' ') + '$', '（$1）' + NEW[SECOND]],
 ['^Move its (\\d+) Value Process(?:es)? into (.+)$', 'その価値プロセス $1 個を $2 に移す'],
 ['^(\\d+) Value Process(?:es)? moved into (.+) · Ctrl\\+Z undoes\\.$', '価値プロセス $1 個を $2 に移しました · Ctrl+Z で元に戻せます。'],
 ['^Digital System added: (\\d+) Value Process(?:es)? composed in it\\. Name it on the right · Ctrl\\+Z undoes\\.$', 'デジタルシステムを追加しました：価値プロセス $1 個をその中に構成しました。右側で名前を付けてください · Ctrl+Z で元に戻せます。'],
]
for r, t in PN: assert not any(x[0] == r for x in P), r; re.compile(r); P.append([r, t])
# five older patterns wrote "Value Code / Data / Hardware" in English inside a Japanese sentence ("＋ Value Code を追加"): the captured word is now
# read through the dictionary ($T: Code コード, Data データ, Hardware ハードウェア) after 価値, as the lexicon writes it (価値コード, 価値データ, 価値ハードウェア)
FIX = [
 ('＋ Value $1 を追加', '＋ 価値$T1を追加'),
 ('Value $1 を $2 に追加しました。右側で名前を付けてください · Ctrl+Z で元に戻せます。', '価値$T1を $2 に追加しました。右側で名前を付けてください · Ctrl+Z で元に戻せます。'),
 ('には Value $2 コンポーネントが $1 つあります：各種類ちょうど1つです', 'には価値$T2のコンポーネントが $1 つあります：各種類ちょうど1つです'),
 ('$3 から他の Value $2 を $1 件取り除きました。$4 を残しました · Ctrl+Z で元に戻せます。', '$3 から他の価値$T2を $1 件取り除きました。$4 を残しました · Ctrl+Z で元に戻せます。'),
 ('（$1）には Value $3 コンポーネントが $2 つあります：各種類ちょうど1つです', '（$1）には価値$T3のコンポーネントが $2 つあります：各種類ちょうど1つです'),
]
for old, new in FIX:
    ix = [k for k, x in enumerate(P) if x[1] == old]; assert len(ix) == 1, (len(ix), old); P[ix[0]][1] = new
for w, t in (('Code', 'コード'), ('Data', 'データ'), ('Hardware', 'ハードウェア')): assert J.get(w) == t, w
ls[j] = '  const J = ' + json.dumps(J, ensure_ascii=False) + ';'; ls[j + 1] = '  const P = ' + json.dumps(P, ensure_ascii=False) + PT
s = '\n'.join(ls); print('J added', len(NEW), '· P added', len(PN), '· P corrected', len(FIX), '· J', len(J), '· P', len(P))

# ---- the same reading as the page's translator, to try the new entries here (tests/t_k701.py tries them in the page)
RX = [(re.compile(r), t) for r, t in P]
def tr(x):
    k = re.sub(r'\s+', ' ', x).strip()
    if not k: return None
    if k in J: return J[k]
    for r, t in RX:
        m = r.search(k)
        if m: return r.sub(lambda mm: re.sub(r'\$(\d)', lambda q: mm.group(int(q.group(1))) or '', re.sub(r'\$T(\d)', lambda q: J.get(mm.group(int(q.group(1))) or '', mm.group(int(q.group(1))) or ''), t)), k, count=1)
    return None
TRY = [SECOND, ' (Legacy platform) ' + SECOND, WHY_DS, DO_MOVE, DO_DEL, B_NEW, B_DEL, T_DEL, 'Move its 2 Value Processes into DS · Programme delivery', 'Move its 1 Value Process into DS',
       '＋ Add Value Code', '＋ Add Value Hardware', 'Value Data added to Programme delivery. Name it on the right · Ctrl+Z undoes.', 'has 2 Value Code components: exactly one of each', '(Programme delivery) has 2 Value Data components: exactly one of each',
       '1 Value Process moved into Programme delivery · Ctrl+Z undoes.', 'Digital System added: 3 Value Processes composed in it. Name it on the right · Ctrl+Z undoes.']
for x in TRY:
    t = tr(x); print('   ', x[:64], '=>', (t or '')[:64]); assert t and t != x and not re.search(r'[A-Za-z]{4,}', t.replace('Legacy platform', '').replace('Programme delivery', '').replace('Ctrl+Z', '')), x
rep('>v700</span>', '>' + V + '</span>'); rep('<!-- build v700 -->', '<!-- build ' + V + ' -->')
open(dst, 'w', encoding='utf8').write(s); print('ok', len(s))
