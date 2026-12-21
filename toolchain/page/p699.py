#!/usr/bin/env python3
"""v699 (Jacques, 3 Dec 2026 15:09 to 15:10, his answers to the questions of the full review):
   'black' (the word Optimize in the BIA map) and 'translate' (the Graph in Japanese); and the English that the second pass of the
   review found in the team views in Japanese mode (page 6 of the pictures of v698: 'the tool finds' on the Day 4 sheet).
   1. BIA map: the lettering of the orange quadrant ('Optimize', 'release over-protection') is black. Rule of 2 Nov (v327): the
      lettering on a filled ground is white on blue or red, black on gold or orange. The three other quadrants are unchanged.
   2. Japanese only (dictionary entries and patterns; my translation, with the words of the lexicon):
      a. the team views: the line under the tabs ('Saved and shared as Team 1 · lead', 'Your sandbox · backed up for Team 1'),
         the lines 'Lead' and 'Member sandbox', the member's proposal line, the cards of the Judge board, the trainer's Scores, the
         list of awards, the Day 4 sheet ('the tool finds', the two hints inside the boxes, 'One finding'), 'Sent 14:11 · 63 / 75',
         and the short messages a machine shows after an action of the team (saved, not saved, sent, proposed, adopted, lead taken);
      b. the Graph: the names of the kinds of connection, the Network picture (card, hints, buttons), routes, the ATT&CK coverage
         view (not the names of the ATT&CK tactics and techniques: they are MITRE's names);
      c. the PAE page: 'Enabled by', 'Confirmed by …', 'Confirms this PAE …', 'MITRE ATT&CK techniques this PAE counters', the
         three notes on how many frameworks state a PAE, 'Preventive / Detective / Corrective act'.
      Three entries corrected: 'ここリードマシンで入力します' -> 'このリードマシンで入力します' (the Day 4 sheet); 'サブテクニック' ->
      'サブ手法' in 'Expand all sub-techniques' and 'Collapse all sub-techniques' (one word for "technique" on the ATT&CK view:
      手法, as in the 17 other entries).
   3. (Jacques, 15:29: 'When you view a PAE in dark black, we've lost the shaded boxes around value threat security assurance. Consider
      no shading in box, transparent, and USM color boarder. The text could certainly be the USM color ... The word threat could
      certainly be red, security could be blue ... you can heighten USM colors for fairly big fonts.' 15:39, after the implications and
      the mock-up: 'do it'. 16:26: 'make sure the text in the boxes are not oversized fonts like in picture'.) On the BLACK
      background only: the four cards of a PAE have no ground, a 2 px border in their USM colour, their name and their statement in
      that colour, AT THE SIZE THEY HAVE ON WHITE (16 px; 13.5 px in the Details panel): no size is changed. The five places that
      show these cards: the PAE page, the reading panel beside it, the Graph's page of a PAE, the Step card of a route, the Details
      panel of the Network picture. 'Threat' is red and 'Security' blue in the table under the cards and above the diagram. The
      shades had gone on black on 21 Nov 18:45 at his word (v662: 'We go back to grayscale ... no outlines, and we use the color of
      the text'); red and blue lettering had been white on black since 22 Nov (v663), titles excepted since 1 Dec (v694). The white
      background keeps its light shades (ruling of 20 Nov 21:13). Not changed: the chains in the games.
      (Builds of v699 that were replaced before any full run was completed: the first left the Step card of a route grey; the first
      and the second had the statement at 20 px, my addition, which ran out of the cards in a 1440 px window.)
   4. Found on 3 Dec while checking the cards, in the published versions too, WHITE and BLACK: lettering ran out of the four cards.
      a. In a 1440 px window the four cards beside the reading panel are 131 px wide: on 59 of 150 PAE pages a word ran out of
         its card and over the next one (tests/probe_overflow.py on v698). Now two columns whenever the page column is between 781
         and 1160 px wide (a window of about 1300 to 1675 px); four in a row above, as before. The page already had this rule for
         narrow windows (two columns up to 1100 px); it dates from before the reading panel.
      b. A word longer than its card breaks instead of running over the next card; the kind word of the Threat label ('threat',
         'exploit') goes to a second line when the card is narrow.
      c. A PAE read in the reading panel (click a PAE in 'Everything this PAE connects to') had its four cards in four columns of
         69 px, unreadable. Now one column, and the table under the cards in one column, as in the Step card of a route.
   NOT changed (rulings on record, see claude/Rulings_shades_and_pills_as_adopted_2026-12-03.md): the four light shades used as
   grounds on the white background (20 Nov 21:13 'you have to maintain the USM light shading colors'), the two heat scales, the
   pills that remain.
   No new button, no database operation, no stored value, no change of behaviour.
   usage: p699.py v698.html v699.html [version]"""
import sys, json, re
src, dst = sys.argv[1:3]; V = sys.argv[3] if len(sys.argv) > 3 else 'v699'
s = open(src, encoding='utf8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, f'{c} != {n} :: {a[:100]}'; s = s.replace(a, b)

# ---- 1. the orange quadrant of the BIA map: black lettering
CSS = '''/* v699 (3 Dec 2026): black lettering on the orange quadrant of the BIA map (rule of 2 Nov: black on gold and orange) */
svg.bia-map .bia-ql.bia-qk,svg.bia-map .bia-qs.bia-qk{fill:#000}
'''
# ---- 3. the four cards of a PAE on the black background (no change of size: Jacques, 16:26 "make sure the text in the boxes are not oversized fonts like in picture")
X1 = '.flow:not(.rtcard .flow)>.el'           # the PAE page, the Graph's page of a PAE, the Details panel, the reading panel
X2 = '.rtcard .flow:not(.peek-b .flow)>.el'   # the Step card of a route (its row of cards has its own rule in the page, hence a selector of its own)
CARD = []
for X in (X1, X2):
    CARD += [X + '{background:transparent;border:2px solid var(--elc);padding:12px 14px 14px}',
             X + '.g{--elc:var(--gold)}', X + '.r{--elc:var(--red)}', X + '.b{--elc:var(--blue)}', X + '.o{--elc:var(--orange)}',
             X + ' .lab,' + X + ' .val{color:var(--elc)}']
CARD += ['.peek-b ' + X1 + '{padding:6px 8px}',   # the Details panel: its cards have 8px 10px, less the border
         '.mr-row.r .mr-el{color:var(--red)}', '.mr-row.b .mr-el{color:var(--blue)}',
         'svg.pv text.pv-h{--red-t:var(--red);--blue-t:var(--blue)}']
# ---- 4. lettering that ran out of the cards (found on 3 Dec while checking the cards; in the published versions, white and black)
CSS += '''/* v699 (3 Dec 2026): the lettering of the four cards of a PAE stays inside its card.
   a. Beside the reading panel the row of four cards is 560 px wide in a 1440 px window (cards of 131 px): on 59 of 150 PAE pages a word ran out of its card and over the next one. Two columns whenever the page column is between 781 and 1160 px (from 1161 px the cards are 190 px or more; up to 780 px the panel is under the page). The rule for narrow windows (two columns up to 1100 px) dates from before the reading panel.
   b. A word longer than its card breaks; the kind word of the Threat label goes to a second line.
   c. A PAE read in the reading panel had four columns of 69 px: one column, and the table under the cards in one column, as in the Step card of a route. */
@container (min-width:781px) and (max-width:1160px){.xwrap .xmain .flow{grid-template-columns:repeat(2,minmax(0,1fr))}}
.el .val{overflow-wrap:anywhere}
.el .lab{flex-wrap:wrap}
.xcard .flow{grid-template-columns:1fr!important;gap:8px}
.xcard .mr{font-size:12px}
.xcard .mr-row{grid-template-columns:1fr!important}
'''
def dark(rule):
    sel, body = rule.split('{', 1); return ','.join(D + ' ' + x for x in sel.split(',')) + '{' + body
CSS += '/* v699 (3 Dec 2026, 15:39 "do it"; 16:26 no larger lettering): on the black background the four cards of a PAE: no ground, a border and the lettering in the USM colour, at the size they have on white; Threat red and Security blue in the table and above the diagram */\n'
D = ':root:not([data-theme="light"])'; CSS += '@media (prefers-color-scheme: dark){' + ''.join(dark(r) for r in CARD) + '}\n'
D = ':root[data-theme="dark"]'; CSS += ''.join(dark(r) for r in CARD) + '\n'
i = s.index('</style>'); s = s[:i] + CSS + s[i:]
rep('const ql = (q, x, y, a) => `<text class="bia-ql" x="${x}" y="${y}" text-anchor="${a}">${BIA_Q[q][0]}</text><text class="bia-qs" x="${x}" y="${y + (big ? 17 : 19)}" text-anchor="${a}">${BIA_Q[q][2]}</text>`;',
    'const ql = (q, x, y, a) => `<text class="bia-ql${q === \'O\' ? \' bia-qk\' : \'\'}" x="${x}" y="${y}" text-anchor="${a}">${BIA_Q[q][0]}</text><text class="bia-qs${q === \'O\' ? \' bia-qk\' : \'\'}" x="${x}" y="${y + (big ? 17 : 19)}" text-anchor="${a}">${BIA_Q[q][2]}</text>`;')

# ---- 2. Japanese
ls = s.split('\n'); j = [k for k, l in enumerate(ls) if l.startswith('  const J = {')]; assert len(j) == 1; j = j[0]
PT = '.map(([r, t]) => [new RegExp(r), t]);'; assert ls[j + 1].startswith('  const P = [') and ls[j + 1].endswith(PT)
J = json.loads(ls[j][len('  const J = '):-1]); P = json.loads(ls[j + 1][len('  const P = '):-len(PT)])

FIX = {'One sheet per team, entered here on the lead machine. 0 to 5 for each line; the sheet is sent on the Close pass.':
       ('チームごとに 1 枚、ここリードマシンで入力します。各行 0〜5。シートは「まとめ」のパスで送信します。', 'チームごとに 1 枚、このリードマシンで入力します。各行 0〜5。シートは「まとめ」のパスで送信します。'),
       # one word for "technique" on the ATT&CK view: 手法 (17 entries) and no longer テクニック (these 2)
       'Expand all sub-techniques': ('すべてのサブテクニックを展開', 'すべてのサブ手法を展開'),
       'Collapse all sub-techniques': ('すべてのサブテクニックを折りたたむ', 'すべてのサブ手法を折りたたむ')}
for k, (old, new) in FIX.items(): assert J[k] == old, k; J[k] = new

NEW = {
 # ---- a. the team views
 '· the tool finds': '· ツールの検出では',
 'What was right, what was missing, what was not explained': '正しかった点、欠けていた点、説明されなかった点',
 'Name it precisely: which icon or arrow, and what is wrong or missing': '正確に示してください：どのアイコンまたは矢印か、何が誤りか、何が欠けているか',
 'One finding: a node, relationship, assumption, evidence gap or coverage issue': '指摘を 1 つ：ノード、関係性、前提、証跡の不足、または網羅性の問題',
 'One finding — a node, relationship, assumption, evidence gap or coverage issue': '指摘を 1 つ — ノード、関係性、前提、証跡の不足、または網羅性の問題',
 'This team has not projected its project into a regulation.': 'このチームは、プロジェクトを規制に射影していません。',
 '— this machine holds the team project.': '— このマシンがチームのプロジェクトを保持しています。',
 '— the team project lives on the lead’s machine; your work here is yours and is backed up for the team.': '— チームのプロジェクトはリードのマシンにあります。ここでの作業はあなた自身のもので、チームのためにバックアップされます。',
 'adopted by the lead': 'リードが採用',
 'read-only · updates live': '閲覧のみ · 自動で更新',
 'nothing saved yet for this team': 'このチームにはまだ保存がありません',
 '(click to unfreeze)': '（クリックで凍結を解除）',
 'Esc or ⤢ to leave full screen': 'Esc または ⤢ で全画面を終了',
 'Saved for the judges': '審査員向けに保存しました',
 'No model yet': 'モデルはまだありません',
 'Choose your team to save it for the course': 'コースのために保存するには、チームを選んでください',
 'Choose your team to share with the judges': '審査員と共有するには、チームを選んでください',
 'Checking who leads the team…': 'チームのリードを確認しています…',
 'undo': '取り消す',
 'member': 'メンバー',
 'proposed': '提案済み', 'seen': '確認済み', 'adopted': '採用済み',
 'Backed up as your sandbox': 'あなたのサンドボックスとしてバックアップしました',
 'Sandbox not backed up yet; will retry': 'サンドボックスはまだバックアップされていません。再試行します',
 'Not saved yet; will retry on the next change': 'まだ保存されていません。次の変更時に再試行します',
 'Read-only: ask the TA for Contributor access to save': '閲覧のみ：保存するには、TAにContributor権限を依頼してください',
 'Storage is full; tell the TA': 'ストレージがいっぱいです。TAに知らせてください',
 'Not sent; try again': '送信されませんでした。もう一度お試しください',
 'Choose your team first.': '先にチームを選んでください。',
 'Write your name first — peers never see it, the trainer does.': '先に名前を入力してください — ほかのチームには表示されず、トレーナーだけが見ます。',
 'Your model is frozen. Unfreeze it to adopt a proposal.': 'モデルは凍結されています。提案を採用するには凍結を解除してください。',
 'Your model is frozen. Unfreeze it to load an example.': 'モデルは凍結されています。例を読み込むには凍結を解除してください。',
 'Could not save the round; tell the TA': 'ラウンドを保存できませんでした。TAに知らせてください',
 'The presentations have started: the order stays as drawn.': '発表が始まっています：順番は抽選のままです。',
 'No team has a lead now: each team chooses, with “Take the lead”': '現在どのチームにもリードがいません：各チームが「リードを引き受ける」で選びます',
 'Nothing saved yet for this team.': 'このチームにはまだ保存がありません。',
 # ---- b. the Graph: kinds of connection
 'ATT&CK techniques countered': '対抗するATT&CK手法', 'Also required by': 'ほかにこれを求めるもの', 'Control link': '管理のつながり',
 'Controller of': '管理する対象', 'Countered by': '対抗するもの', 'Countered by PAEs': '対抗するPAE', 'Counters': '対抗する手法',
 'Counters ATT&CK techniques': '対抗するATT&CK手法', 'Enabled by': '支えるもの', 'Frameworks contributing': '寄与するフレームワーク',
 'Frameworks requiring those PAEs': 'それらのPAEを求めるフレームワーク', 'Hands off to': '引き継ぎ先', 'Receives hand-offs from': '引き継ぎ元',
 'Mitigated by': '緩和するもの', 'Mitigates': '緩和する対象', 'Techniques it mitigates': '緩和する手法',
 'PAEs derived from ATT&CK': 'ATT&CK由来のPAE', 'PAEs derived from it': 'それに由来するPAE', 'PAEs it requires': 'それが求めるPAE',
 'Parent technique': '親手法', 'Sub-techniques': 'サブ手法', 'Tactic': '戦術', 'Tactics': '戦術', 'Techniques': '手法', 'Technique': '手法',
 'Pattern step': 'パターンのステップ', 'Protected by': '保護するもの', 'Protected by PAEs': '保護するPAE',
 'Reached through a controller': '管理者を経由して到達', 'Relationship': '関係性',
 'Security Domains it populates': 'それが寄与するセキュリティドメイン', 'Security element group': 'セキュリティ要素のグループ',
 'Security elements': 'セキュリティ要素', 'Shares PAEs with': 'PAEを共有する相手', 'Targets protected': '保護される対象',
 'Traces to': 'たどれる出典', 'USM class': 'USMクラス', 'USM level': 'USMレベル',
 # ---- the Graph: a node, routes
 'See which frameworks feed it': 'どのフレームワークが寄与しているかを見る',
 'See its flow into the security domains': 'セキュリティドメインへの流れを見る',
 'Nothing else in the model links to this node.': 'モデル内で、このノードにつながるものはほかにありません。',
 'Nodes you visit appear here.': '訪れたノードがここに表示されます。',
 'No route links these two nodes without passing through a facet.': 'ファセットを通らずにこの 2 つのノードを結ぶルートはありません。',
 # ---- the Graph: the Network picture
 '↶ Remove last added': '↶ 最後に追加したものを取り除く',
 'Drag to pin · double-click to expand · Ctrl + scroll to zoom': 'ドラッグで固定 · ダブルクリックで展開 · Ctrl + スクロールで拡大縮小',
 'and its direct links': 'とその直接リンク',
 'Click a node to see how it connects; double-click it, or press E, to expand it.': 'ノードをクリックするとつながりが見えます。ダブルクリックするか E を押すと展開します。',
 'Drag a node to pin it and the background to pan; Ctrl + scroll zooms.': 'ノードをドラッグすると固定、背景をドラッグすると移動します。Ctrl + スクロールで拡大縮小します。',
 'Tap a node to see how it connects; double-tap it to expand it.': 'ノードをタップするとつながりが見えます。ダブルタップすると展開します。',
 'Drag a node to pin it, drag the background to pan, pinch to zoom.': 'ノードをドラッグすると固定、背景をドラッグすると移動、ピンチで拡大縮小します。',
 'More links': 'そのほかのリンク', 'Collapse': '折りたたむ', 'Details': '詳細', 'Hide': '隠す', 'Unpin': '固定を解除',
 '“+ more” nodes': '「+ more」のノード',
 'The network view could not start because its layout library did not load.': 'レイアウト用のライブラリを読み込めなかったため、ネットワーク表示を開始できませんでした。',
 # ---- the Graph: the ATT&CK coverage view
 'ATT&CK coverage': 'ATT&CKの網羅性',
 'Overview · MITRE ATT&CK Enterprise v15.1': '概要 · MITRE ATT&CK Enterprise v15.1',
 'backed by at least one framework': '少なくとも 1 つのフレームワークが裏付け',
 'countered only by ATT&CK-derived PAEs': 'ATT&CK由来のPAEだけが対抗',
 'Colour by': '色分け', 'Countering PAEs': '対抗するPAE', 'Framework backing': 'フレームワークの裏付け',
 'Canonical PAEs countering it': 'それに対抗する原則的なPAE', 'Frameworks requiring one of those PAEs': 'それらのPAEのいずれかを求めるフレームワーク',
 'none': 'なし', 'none, ATT&CK only': 'なし（ATT&CKのみ）',
 'Each cell is an ATT&CK technique, listed under every tactic it serves. The colour shows how many canonical PAEs counter it. Parent techniques include their sub-techniques. Click a technique to open it.':
   '各セルは ATT&CK の手法 1 つで、それが使われるすべての戦術の下に並びます。色は、それに対抗する原則的なPAEの数を示します。親手法にはサブ手法が含まれます。手法をクリックすると開きます。',
 # ---- c. the PAE page
 'Confirms this PAE (matched through the NIST 800-53 crosswalk; not a decomposition).': 'このPAEを裏付けます（NIST 800-53 の対応表で照合。分離ではありません）。',
 'Preventive act': '予防的行為', 'Detective act': '発見的行為', 'Corrective act': '是正的行為',
 'same technique': '同じ手法', 'same technique · same Value': '同じ手法 · 同じ価値',
}
had = [k for k in NEW if k in J]
for k in had: print('   already in the dictionary, kept as it is:', k, '=>', J[k]); del NEW[k]
for k, v in NEW.items(): J[k] = v

PN = [
 # ---- a. the team views
 ['^Your sandbox · backed up for (.+)$', 'あなたのサンドボックス · $T1 のためにバックアップ済み'],
 ['^Saved and shared as (.+) · work period · lead$', '$T1 として保存・共有済み · 作業時間 · リード'],
 ['^Saved and shared as (.+) · work period$', '$T1 として保存・共有済み · 作業時間'],
 ['^Saved and shared as (.+) · lead$', '$T1 として保存・共有済み · リード'],
 ['^Saved and shared as (.+)$', '$T1 として保存・共有済み'],
 ['^Checking who leads (.+)…$', '$T1 のリードを確認しています…'],
 ['^— the team project lives on the lead’s machine \\((.+)\\); your work here is yours and is backed up for the team\\.$', '— チームのプロジェクトはリードのマシン（$1）にあります。ここでの作業はあなた自身のもので、チームのためにバックアップされます。'],
 ["^Reviews sent, per team: (.+) · scores go straight to the teams' points\\.$", 'チーム別の送った評価：$1 · 点数はそのままチームの得点になります。'],
 ['^(\\d+) open checks?$', '未完了のチェック $1 件'],
 ['^(\\d+) icons · (\\d+) links · updated (.+)$', 'アイコン $1 · リンク $2 · 更新 $3'],
 ['^(\\d+) icons · (\\d+) links · (.+)$', 'アイコン $1 · リンク $2 · $3'],
 ['^Proposed (.+) · waiting for the lead$', '$1 に提案 · リードの確認待ち'],
 ['^Proposed (.+) · seen by the lead$', '$1 に提案 · リードが確認済み'],
 ['^Proposed (\\d.*)$', '$1 に提案'],
 ['^(proposed|seen|adopted) · (.+)$', '$T1 · $2'],
 ['^Sent (.+) · (\\d+) / (\\d+)$', '$1 に送信 · $2 / $3'],
 ['^Sent (.+) · the round is locked$', '$1 に送信 · ラウンドは締め切り済み'],
 ['^Sent (\\d.*)$', '$1 に送信'],
 ['^\\((.+)\\) \\+(\\d+) (.+)$', '（$T1）+$2 $T3'],
 ['^(.+) · (lead|member) → (.+) · (\\d+)/(\\d+)$', '$T1 · $T2 → $T3 · $4/$5'],
 ['^(Team \\d+) · ([\\d.]+)$', '$T1 · $2'],
 ['^Sent: (.+) (\\d+) / (\\d+)\\. You can change it until the trainer locks the round\\.$', '送信しました：$T1 $2 / $3。トレーナーがラウンドを締め切るまで変更できます。'],
 ['^Proposed to (.+): the lead sees it under Proposals\\.$', '$T1 に提案しました：リードの「提案」に表示されます。'],
 ['^(.+): this machine is now the lead$', '$T1：このマシンがリードになりました'],
 ['^Adopted the proposal as the team project · Ctrl\\+Z undoes\\.$', '提案をチームのプロジェクトとして採用しました · Ctrl+Z で元に戻せます。'],
 ['^Adopted (.+)’s proposal as the team project · Ctrl\\+Z undoes\\.$', '$1 の提案をチームのプロジェクトとして採用しました · Ctrl+Z で元に戻せます。'],
 ['^Your vote: (.+)\\.$', 'あなたの投票：$T1。'],
 ["^Loaded (.+)'s project, saved (.+)\\.$", '$T1 のプロジェクトを読み込みました（保存：$2）。'],
 ['^(.+): lead released — the next machine to press “Take the lead” holds it$', '$T1：リードを解除しました — 次に「リードを引き受ける」を押したマシンが保持します'],
 ['^(.+): the lead is now (.+)$', '$T1：リードは $2 になりました'],
 ["^(.+)'s saved project is now empty\\.$", '$T1 の保存済みプロジェクトを空にしました。'],
 ['^This account is on (.+): set by the trainer$', 'このアカウントは $T1 に所属：トレーナーが設定'],
 ['^(\\d+) machines? forgotten$', '$1 台のマシンを一覧から削除しました'],
 # ---- b. the Graph
 ['^(\\d+) nodes · (\\d+) links on the canvas$', 'キャンバス上にノード $1 · リンク $2'],
 ['^Big groups show the first (\\d+); a dashed “\\+ more” node adds the rest\\.$', '大きなグループは最初の $1 件を表示します。破線の「+ more」ノードで残りを追加します。'],
 ['^(\\d+) more · (.+)$', 'ほか $1 件 · $T2'],
 ['^Add (\\d+)$', '$1 件を追加'],
 ['^Add all (\\d+)$', '$1 件すべてを追加'],
 ['^and (\\d+) more on the canvas$', 'ほかにキャンバス上に $1 件'],
 ['^(\\d+) links$', '$1 リンク'],
 ['^Route (\\d+)$', 'ルート $1'],
 ['^(\\d+) steps? · chosen$', '$1 ステップ · 選択中'],
 ['^(\\d+) steps?$', '$1 ステップ'],
 ['^No node matches all of: (.+)\\.$', '次のすべてに一致するノードはありません：$1。'],
 ['^(\\d+) techniques$', '$1 手法'],
 ['^of (\\d+) techniques countered by a PAE$', '/ $1 手法にPAEが対抗'],
 ['^Each cell is an ATT&CK technique, listed under every tactic it serves\\. The colour shows how many of the (\\d+) frameworks require at least one of the PAEs that counter it; “none” marks techniques countered only by PAEs derived from ATT&CK itself\\. Parent techniques include their sub-techniques\\. Click a technique to open it\\.$',
  '各セルは ATT&CK の手法 1 つで、それが使われるすべての戦術の下に並びます。色は、$1 のフレームワークのうち、それに対抗するPAEを少なくとも 1 つ求めるものの数を示します。「なし」は、ATT&CK 自体に由来するPAEだけが対抗する手法です。親手法にはサブ手法が含まれます。手法をクリックすると開きます。'],
 # ---- c. the PAE page
 ['^Confirmed by (.+)$', '$1 が裏付け'],
 ['^MITRE ATT&CK techniques this PAE counters · (\\d+)$', 'このPAEが対抗する MITRE ATT&CK 手法 · $1'],
 ['^Matched requirements? \\(not a decomposition; not counted above\\): (.+)$', '照合した要求事項（分離ではありません。上の数には含みません）：$1'],
 ['^Universal core: six or more frameworks require it\\. (\\d+) source statements? merged into this PAE\\.$', 'ユニバーサルコア：6 つ以上のフレームワークが要求。$1 件の出典ステートメントをこのPAEに統合。'],
 ['^Stated by one framework only\\. (\\d+) source statements? merged into this PAE\\.$', '1 つのフレームワークだけが明示。$1 件の出典ステートメントをこのPAEに統合。'],
 # ---- last: two general forms, tried after everything else
 ['^Open (.+) in the graph$', '$T1 をグラフで開く'],
 ['^From ([A-Z0-9].*)$', '$T1 から'],
 ['^Open ([A-Z0-9].*)$', '$T1 を開く'],
]
# a new pattern that must be read BEFORE an older, wider one
PRE = [(['^Expand · (\\d+)$', '展開 · $1'], '^Expand (.+)$')]
hadp = [r for r, t in PN if any(x[0] == r for x in P)]
for r in hadp: print('   pattern already there, kept as it is:', r)
PN = [x for x in PN if x[0] not in hadp]
for r, t in PN: re.compile(r); P.append([r, t])
for new, before in PRE:
    k = [i for i, x in enumerate(P) if x[0] == before]; assert len(k) == 1, before; re.compile(new[0]); P.insert(k[0], new)

# the four notions a PAE's sources state, in every combination: 'Stated by sources: Value, Threat; the rest inferred'
W = [('Value', '価値'), ('Threat', '脅威'), ('Security', 'セキュリティ'), ('Assurance', '保証')]
nst = 0
for m in range(1, 16):
    pick = [W[k] for k in range(4) if m >> k & 1]
    k = 'Stated by sources: ' + ', '.join(a for a, _ in pick) + '; the rest inferred'
    if k not in J: J[k] = '出典が明示：' + '、'.join(b for _, b in pick) + '。残りは推定'; nst += 1
ls[j] = '  const J = ' + json.dumps(J, ensure_ascii=False) + ';'; ls[j + 1] = '  const P = ' + json.dumps(P, ensure_ascii=False) + PT
s = '\n'.join(ls); print('J added', len(NEW) + nst, '(of which', nst, 'lists of notions) · J corrected', len(FIX), '· P added', len(PN) + len(PRE))

# ---- the same reading as the page's translator, to try the new entries here (tests/t_k699.py tries them in the page)
RX = [(re.compile(r), t) for r, t in P]
def tr(x):
    k = re.sub(r'\s+', ' ', x).strip()
    if k.endswith(' ·') and len(k) > 2:
        t = tr(k[:-2]); return None if t is None else t + ' ·'
    if not k: return None
    if k in J: return J[k]
    for r, t in RX:
        m = r.search(k)
        if m:
            def sub(mm):
                out = re.sub(r'\$T(\d)', lambda q: (lambda v: '' if v is None else (tr(v) or v))(mm.group(int(q.group(1)))), t)
                return re.sub(r'\$(\d)', lambda q: mm.group(int(q.group(1))) or '', out)
            return r.sub(sub, k, count=1)
    if ' · ' in k:
        parts = k.split(' · '); out = [J[p] if p in J else p if re.fullmatch(r'[\d,.%]+', p) else None for p in parts]
        if all(o is not None for o in out) and any(o != p for o, p in zip(out, parts)): return ' · '.join(out)
    return None
TRY = ['Saved and shared as Team 1 · work period · lead', 'Saved and shared as Team 2 · lead', 'Saved and shared as Team 3', 'Your sandbox · backed up for Team 1',
       '— the team project lives on the lead’s machine (Ben); your work here is yours and is backed up for the team.', "Reviews sent, per team: Team 2 1 · scores go straight to the teams' points.",
       '3 open checks', '1 open check', '12 icons · 11 links · updated 02:05 PM', '22 icons · 29 links · 02:06 PM · Security System added', 'Proposed 02:06 PM · waiting for the lead',
       'Proposed 02:06 PM · seen by the lead', 'Proposed 02:06 PM ·', 'proposed · 12/3/2026, 2:06:38 PM · Security System added', 'Sent 02:11 PM · 63 / 75', 'Sent 02:11 PM', '(Team 1) +3 Led the build',
       'Team 2 · lead → Team 1 · 63/75', 'Team 2 · 13', 'Team 1 · 63', 'Sent: Team 1 63 / 75. You can change it until the trainer locks the round.', 'Proposed to Team 1: the lead sees it under Proposals.',
       'Team 3: this machine is now the lead', 'Adopted Aiko’s proposal as the team project · Ctrl+Z undoes.', 'Team 3: lead released — the next machine to press “Take the lead” holds it', 'Open CRI Profile in the graph',
       '16 nodes · 15 links on the canvas', 'Big groups show the first 12; a dashed “+ more” node adds the rest.', '9 more · PAEs', 'Add 12', 'Add all 31', 'Expand · 7', 'From 02 Compliance & Assurance', 'Open CRI Profile',
       '14 techniques', 'of 637 techniques countered by a PAE', 'Confirmed by NIST SP 800-171 r3', 'MITRE ATT&CK techniques this PAE counters · 13', 'Matched requirement (not a decomposition; not counted above): 03.12.03',
       'Universal core: six or more frameworks require it. 9 source statements merged into this PAE.', 'Stated by one framework only. 1 source statement merged into this PAE.',
       'Stated by sources: Value, Threat, Security, Assurance; the rest inferred', 'Preventive act · 3.6', 'Corrective act · 3.9', '3 steps · chosen', 'Route 2', 'Checking who leads Team 4…', '4 machines forgotten']
bad = []
for x in TRY:
    t = tr(x); print('   ', x[:74], '=>', t)
    if t is None or t == x or re.search(r'[A-Za-z]{4,}', re.sub(r'ATT&CK|MITRE|PAEs?|NIST SP|CRI Profile|Compliance & Assurance|Security System added|Aiko|Ben|Ctrl|Team|more', '', t)): bad.append(x)
assert not bad, bad
rep('>v698</span>', '>' + V + '</span>'); rep('<!-- build v698 -->', '<!-- build ' + V + ' -->')
open(dst, 'w', encoding='utf8').write(s); print('ok', len(s))
