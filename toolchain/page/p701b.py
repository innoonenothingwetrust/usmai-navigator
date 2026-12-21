#!/usr/bin/env python3
"""v701, second part (Jacques, 4 Dec 2026 20:14: "do it", to "go with your recommendations?", after the cost was given: points 1, 3
   and 4 of "the points to discuss before the final publication"; point 5 is in the Japanese Manual; point 3 needed no change, see below). The number stays v701: the
   first build of v701 (nav/p701.py, the same day) was never published.
   usage: p701b.py IN OUT      IN = the page after nav/p701.py (proj/v701_code.html), OUT = the page before nav/p701m.py

   1. NOTHING DRAWN YET (the project only). With no Value Process on the canvas (an empty canvas, only a Digital System, only assets
      and people) the Day 1 check reads 0 to 3 of 8 while the Issues list said, with a green tick, "No issue in the value model: every
      parent has two or more children ...". Now, in the project, when the list is empty and no Value Process is drawn, it says
      "Nothing to check yet: place your Digital System and your Value Processes." and the tab and the pill read "Issues · 0" with no
      tick. As soon as a Value Process is there, or an issue is listed, everything is as before. Free Build: unchanged.
   3. NOT CHANGED. Point 3 said that the message after a Day 4 sheet is sent reads "You can change it until the trainer locks the
      round" while the sheet closes when that team's presentation ends. The test showed that this message is never on the screen
      there: bToast writes into #bd-toast, which exists only in the canvas view; the sheet is sent from the BIA view, a review from
      the Review view, and neither has that element. After sending, the screen shows "Update our sheet" and "Sent 07:28 PM · 63 / 75".
      Where the sentence would be read (reviews of the other rounds) "locks the round" is the right rule. Nothing to put right.
   4. JAPANESE, words only (the dictionary J and the patterns P; no code):
      A. the tie-break vote of Day 4, which the screen wrote in English: 19 texts, with 決定戦 (lexicon T064).
      B. lines that were half in English because a pattern wrote a captured part back as it was: the two headings of the Training
         list (価値への脅威, 価値の保護: ruled 17 Nov, J033), the message after a link in Build (the verb, and "The icons stay where they
         are"), the Evidence line of the Check view, the path and the message of an example project, "Subject:" and the assessment
         methods on a PAE page, "← Back to the answer", "clear", an External Digital System with no provider (a dot with nothing after
         it), "after D3PM1a or later".
      L. the lexicon (ruling 8 Nov): relationship 1.3 is コントロールする; 管理する is kept for 3.5. Four texts of 1.3 wrote 管理."""
import sys, json, re
IN, OUT = sys.argv[1], sys.argv[2]
s = open(IN, encoding='utf8').read(); assert '<!-- build v701 -->' in s and 'function bIssNone' not in s
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, f'{c} != {n} :: {a[:100]}'; s = s.replace(a, b)

# ---- 1. nothing drawn yet -------------------------------------------------------------------------------------------------------
NONE = 'Nothing to check yet: place your Digital System and your Value Processes.'
rep("  function bIssHtml(){ const all = bIssues(),",
    "  /* v701 (Jacques, 4 Dec 2026: \"do it\"): in the project, with no Value Process on the canvas, an empty Issues list is not a green tick: there is nothing to check yet */\n"
    "  function bIssNone(){ try { return !!bWork && !bNormM(BD).nodes.some(n => /^VPr/.test(n.t)); } catch(e) { return false; } }\n"
    "  function bIssHtml(){ const all = bIssues(),")
rep("if (!all.length) return '<p class=\"gm-note\"><i class=\"ck\">✓</i> ' + (bWork ? 'No issue in the value model:",
    "if (!all.length) return bIssNone() ? '<p class=\"gm-note\">" + NONE + "</p>' : '<p class=\"gm-note\"><i class=\"ck\">✓</i> ' + (bWork ? 'No issue in the value model:")
TICK = "${n ? '<i class=\"nx\">✗</i>' : '<i class=\"ck\">✓</i>'} Issues · ${n}</button>"
rep(TICK, "${n ? '<i class=\"nx\">✗</i> ' : bIssNone() ? '' : '<i class=\"ck\">✓</i> '}Issues · ${n}</button>", 2)     # the tab of the left panel, and the pill
rep("class=\"fbtn bd-isspill${n ? '' : ' done'}\"", "class=\"fbtn bd-isspill${n || bIssNone() ? '' : ' done'}\"")

# ---- 4. Japanese ----------------------------------------------------------------------------------------------------------------
ls = s.split('\n'); j = [k for k, l in enumerate(ls) if l.startswith('  const J = {')]; assert len(j) == 1; j = j[0]
PT = '.map(([r, t]) => [new RegExp(r), t]);'; assert ls[j + 1].startswith('  const P = [') and ls[j + 1].endswith(PT)
J = json.loads(ls[j][len('  const J = '):-1]); P = json.loads(ls[j + 1][len('  const P = '):-len(PT)]); nJ, nP = len(J), len(P)
NEW = {
 NONE: 'まだ確認するものがありません：デジタルシステムと価値プロセスを配置してください。',
 # A. the tie-break vote
 'Tie for first place': '1位が同点', 'Start the showdown': '決定戦を開始',
 '5 minutes each, then the other teams choose the best.': '各チーム5分。その後、他のチームが最も良かったチームを選びます。',
 'Showdown': '決定戦', 'Votes': '投票', 'Close the vote': '投票を締め切る', 'Cancel the showdown': '決定戦を取り消す', 'Reopen the vote': '投票を再開', 'Won by': '勝者',
 'Still equal after the vote: the trainer decides.': '投票後も同点：トレーナーが決定します。', 'The vote is equal: the trainer decides.': '投票は同数：トレーナーが決定します。',
 'Your team is in the showdown: 5 minutes to convince the other teams.': 'あなたのチームは決定戦に出ています：5分で他のチームを納得させてください。',
 'Which team was the best?': 'どのチームが最も良かったですか？',
 'Your team has voted; you can change it until the trainer closes the vote.': 'あなたのチームは投票済みです。トレーナーが投票を締め切るまで変更できます。',
 'One vote per team, from the lead machine.': '1チーム1票。リードマシンから投票します。',
 'One vote per team: it is given on the lead machine of your team.': '1チーム1票：あなたのチームのリードマシンで投票します。',
 'showdown': '決定戦', 'paused': '一時停止中', 'won in a showdown with': '決定戦で次のチームに勝利：',
 # B. half lines
 'Threat to value': '価値への脅威', 'Protection of value': '価値の保護', 'clear': 'クリア',
 'external value': '外部の価値', 'external security': '外部のセキュリティ',
 '← Back to the answer': '← 回答に戻る', 'Back to the answer': '回答に戻る',
 'examine': '調査', 'interview': '取材', 'test': 'テスト',
}
for k, v in NEW.items(): assert k not in J, k; J[k] = v
# L. relationship 1.3 is コントロールする (lexicon, ruling 8 Nov)
LEX = {
 '1.3 controls VA': ('1.3 VAを管理する', '1.3 VAをコントロールする'),
 'Controlled by (1.3)': ('管理する人（1.3）', 'コントロールする人（1.3）'),
 'Each Value Asset is controlled by a person (1.3): who configures and changes it. The same person may also operate a process.': ('各価値資産は人が管理します（1.3）：設定し変更する人です。同じ人がプロセスを運用することもできます。', '各価値資産は人がコントロールします（1.3）：設定し変更する人です。同じ人がプロセスを運用することもできます。'),
}
for k, (old, new) in LEX.items(): assert J.get(k) == old, (k, J.get(k)); J[k] = new
def pidx(r): ix = [k for k, x in enumerate(P) if x[0] == r]; assert len(ix) == 1, (len(ix), r); return ix[0]
def pset(r, old, new, r2=None): i = pidx(r); assert P[i][1] == old, (r, P[i][1]); P[i][1] = new; P[i][0] = r2 or r; re.compile(P[i][0])
# patterns that wrote a captured part back as it was: the part is now given to the dictionary ($T)
pset('^Work period · (.+)$', '作業時間 · $1', '作業時間 · $T1')
pset('^Example project opened: (.+)\\. Your own project is set aside\\.$', 'プロジェクトの例を開きました：$1。自分のプロジェクトは退避されました。', 'プロジェクトの例を開きました：$T1。自分のプロジェクトは退避されました。')
pset('^Subject: (.+)$', '主題：$1', '主題：$T1')
pset('^([0-9]+) assessment items? · (.+)$', '評価項目 $1件 · $2', '評価項目 $1件 · $T2')
pset('^Evidence · (\\d+) statements?: (.+)$', '根拠 · $1 件のステートメント：$2', '根拠 · $1 件のステートメント：$T2')
pset('^after (D\\d[AP]M\\S*) (.+)$', '$1 $2 の後', '$1 $T2 の後')
pset('^← Back to (.+)$', '← $1 に戻る', '← $T1 に戻る')
pset('^external value(?: · (.+))?$', '外部の価値 · $1', '外部の価値 · $T1'); pset('^external security(?: · (.+))?$', '外部のセキュリティ · $1', '外部のセキュリティ · $T1')
pset('^Linked: (.+) · ([0-9]+) other valid relationships?: select the arrow to switch$', 'リンクしました：$1 · ほかに有効な関係が$2件あります：矢印を選択して切り替え', 'リンクしました：$T1 · ほかに有効な関係が$2件あります：矢印を選択して切り替え')
pset('^Linked: (.+) · ([0-9]+) other valid relationships?: switch in the panel[.]$', 'リンクしました：$1 · ほかに有効な関係が$2件あります：パネルで切り替え', 'リンクしました：$T1 · ほかに有効な関係が$2件あります：パネルで切り替え')
pset('^Linked: (.+?)[.]?$', 'リンクしました：$1', 'リンクしました：$T1')
# L. the message of the fix "… now controls … (1.3)"
i13 = [k for k, x in enumerate(P) if x[0].startswith('^(.+) now controls (.+) \\(1\\.3\\)')]; assert len(i13) == 1 and P[i13[0]][1] == '$1 が $2 を管理します（1.3）。Ctrl+Z で元に戻せます。', [P[k] for k in i13]
P[i13[0]][1] = '$1 が $2 をコントロールします（1.3）。Ctrl+Z で元に戻せます。'
# new patterns. An icon is written by its type (VA, VPr.1, TV.1.1 …); the verbs are those of REL_VERB in small letters, all in the dictionary
T = '[A-Z][A-Za-z]{0,3}(?:\\.\\d+)*'; NUM = '(?:\\d+(?:\\.\\d+){0,2} )?'; VERB = '(creates value|enable|operate|control|threaten|protect|resource|secure|detect|correct|validate|report|composed of|decomposes into)'
for v in VERB[1:-1].split('|'): assert v in J, v
FIRST = [   # before the general "Linked: …" patterns
 ['^Linked: (.+)\\. The icons stay where they are\\.$', 'リンクしました：$T1。アイコンの位置はそのままです。'],
]
k0 = pidx('^Linked: (.+) · ([0-9]+) other valid relationships?: select the arrow to switch$')
for n_, x in enumerate(FIRST): assert not any(y[0] == x[0] for y in P); re.compile(x[0]); P.insert(k0 + n_, x)
k1 = pidx('^after (D\\d[AP]M\\S*) (.+)$'); P.insert(k1, ['^after (D\\d[AP]M\\S*) or later$', '$1 以降'])
PN = [
 # what was linked: "TV 2.1 threaten VA", "VA 1.1 enable VPr.1 · still 1.1 enable VPr" (3.5 keeps 管理する)
 ['^(' + T + ') 3\\.5 control (' + T + ')$', '$1 3.5 管理する $2'],
 ['^(' + T + ') (' + NUM + ')' + VERB + ' (' + T + ')$', '$1 $2$T3 $4'],
 ['^(' + T + ' ' + NUM + '[a-z ]+ ' + T + ') · still (' + NUM + '[a-z ]+ ' + T + ')$', '$T1 · 引き続き $T2'],
 ['^3\\.5 control (' + T + ')$', '3.5 管理する $1'],
 ['^(' + NUM + ')' + VERB + ' (' + T + ')$', '$1$T2 $3'],
 # the Evidence line of the Check view: its parts
 ['^(\\d+) stated in the registry$', 'レジストリに明示 $1'], ['^(\\d+) stated by class$', 'クラス単位で明示 $1'], ['^(\\d+) USM-valid only$', 'USM上は有効のみ $1'], ['^(\\d+) not checkable$', '確認不可 $1'],
 ['^(\\d+ (?:stated in the registry|stated by class|USM-valid only|not checkable)) · (.+)$', '$T1 · $T2'],
 # the assessment methods of a PAE page: "examine, interview, test"
 ['^(examine|interview|test), (.+)$', '$T1、$T2'],
]
for r, t in PN: assert not any(x[0] == r for x in P), r; re.compile(r); P.append([r, t])
ls[j] = '  const J = ' + json.dumps(J, ensure_ascii=False) + ';'; ls[j + 1] = '  const P = ' + json.dumps(P, ensure_ascii=False) + PT
s = '\n'.join(ls); print('J', nJ, '->', len(J), '(new', len(NEW), '· corrected', len(LEX), ') · P', nP, '->', len(P))
assert s.count('<!-- build v701 -->') == 1
open(OUT, 'w', encoding='utf8').write(s); print('written', OUT, len(s.encode('utf8')), 'bytes')
