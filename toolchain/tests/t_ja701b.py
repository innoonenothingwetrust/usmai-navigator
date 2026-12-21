"""t_ja701b.py [PAGE]: the Japanese of the second part of v701 (nav/p701b.py), text by text, from the page's own translator run in node (no browser).
   Each line: the English as the page writes it, the Japanese expected. Also: nothing that was Japanese before has changed except the texts meant to change
   (every English piece of the 3 Dec scans is translated by the page before and by the page after, and the two are compared)."""
import sys, json, subprocess, re, os
PAGE = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/proj/v701b_code.html'; BEFORE = '/home/claude/proj/v701_code.html'
def tr(page, L): return json.loads(subprocess.run(['node', '/home/claude/guide/check/tr_node.js', page], input=json.dumps(L), capture_output=True, text=True, check=True).stdout)
EXP = [
 ('Nothing to check yet: place your Digital System and your Value Processes.', 'まだ確認するものがありません：デジタルシステムと価値プロセスを配置してください。'),
 ('Issues · 0', '課題 · 0'),
 ('Sent: Team 3 62 / 75. You can change it until the trainer locks the round.', '送信しました：チーム 3 62 / 75。トレーナーがラウンドを締め切るまで変更できます。'),   # unchanged (point 3 needed no change)
 # A. the tie-break vote
 ('Tie for first place', '1位が同点'), ('Start the showdown', '決定戦を開始'), ('5 minutes each, then the other teams choose the best.', '各チーム5分。その後、他のチームが最も良かったチームを選びます。'),
 ('Showdown', '決定戦'), ('Votes', '投票'), ('Close the vote', '投票を締め切る'), ('Cancel the showdown', '決定戦を取り消す'), ('Reopen the vote', '投票を再開'), ('Won by', '勝者'),
 ('Still equal after the vote: the trainer decides.', '投票後も同点：トレーナーが決定します。'), ('The vote is equal: the trainer decides.', '投票は同数：トレーナーが決定します。'),
 ('Your team is in the showdown: 5 minutes to convince the other teams.', 'あなたのチームは決定戦に出ています：5分で他のチームを納得させてください。'),
 ('Which team was the best?', 'どのチームが最も良かったですか？'),
 ('Your team has voted; you can change it until the trainer closes the vote.', 'あなたのチームは投票済みです。トレーナーが投票を締め切るまで変更できます。'),
 ('One vote per team, from the lead machine.', '1チーム1票。リードマシンから投票します。'),
 ('One vote per team: it is given on the lead machine of your team.', '1チーム1票：あなたのチームのリードマシンで投票します。'),
 ('showdown', '決定戦'), ('paused', '一時停止中'), ('won in a showdown with', '決定戦で次のチームに勝利：'),
 ('showdown in progress', '決定戦の進行中'), ('a tie: start the showdown', '同点：決定戦を開始してください'),
 # B. half lines
 ('Day 2 · Threat to value', '2日目 · 価値への脅威'), ('Day 3 · Protection of value', '3日目 · 価値の保護'), ('Day 1 · Value', '1日目 · 価値'),
 ('Linked: TV 2.1 threaten VA. The icons stay where they are.', 'リンクしました：TV 2.1 脅かす VA。アイコンの位置はそのままです。'),
 ('Linked: VPe 1.2 operate VPr.1', 'リンクしました：VPe 1.2 運用する VPr.1'),
 ('Linked: VPe 1.2 operate VPr.1.', 'リンクしました：VPe 1.2 運用する VPr.1'),
 ('Linked: VPr composed of DS', 'リンクしました：VPr 構成要素 DS'),
 ('Linked: SPe 3.5 control SA', 'リンクしました：SPe 3.5 管理する SA'), ('Linked: VPe 1.3 control VC', 'リンクしました：VPe 1.3 コントロールする VC'),
 ('Linked: VA 1.1 enable VPr.1 · still 1.1 enable VPr', 'リンクしました：VA 1.1 支える VPr.1 · 引き続き 1.1 支える VPr'),
 ('Linked: SPr 3.6 secure VA · 2 other valid relationships: select the arrow to switch', 'リンクしました：SPr 3.6 セキュリティを確保する VA · ほかに有効な関係が2件あります：矢印を選択して切り替え'),
 ('Linked: SPr 3.6 secure VA · 1 other valid relationship: switch in the panel.', 'リンクしました：SPr 3.6 セキュリティを確保する VA · ほかに有効な関係が1件あります：パネルで切り替え'),
 ('Linked: VA 1.1 enable VPr.1 · still 1.1 enable VPr · 1 other valid relationship: select the arrow to switch', 'リンクしました：VA 1.1 支える VPr.1 · 引き続き 1.1 支える VPr · ほかに有効な関係が1件あります：矢印を選択して切り替え'),
 ('Evidence · 6 statements: 4 stated in the registry · 1 USM-valid only · 1 not checkable', '根拠 · 6 件のステートメント：レジストリに明示 4 · USM上は有効のみ 1 · 確認不可 1'),
 ('Evidence · 14 statements: 7 stated by class · 7 not checkable', '根拠 · 14 件のステートメント：クラス単位で明示 7 · 確認不可 7'),
 ('Evidence · 1 statement: 1 stated in the registry', '根拠 · 1 件のステートメント：レジストリに明示 1'),
 ('Work period · example project · Retail bank', '作業時間 · 例のプロジェクト · リテール銀行'), ('Work period · our project', '作業時間 · 私たちのプロジェクト'), ('Work period · my project', '作業時間 · 自分のプロジェクト'),
 ('Example project opened: Retail bank. Your own project is set aside.', 'プロジェクトの例を開きました：リテール銀行。自分のプロジェクトは退避されました。'),
 ('Subject: A recovery capability for a service or data set', '主題：サービスまたはデータセットの復旧能力'), ('Subject: An identity and its access rights', '主題：アイデンティティとそのアクセス権'),
 ('2 assessment items · examine, interview, test', '評価項目 2件 · 調査、取材、テスト'), ('1 assessment item · examine, test', '評価項目 1件 · 調査、テスト'), ('3 assessment items · test', '評価項目 3件 · テスト'),
 ('← Back to the answer', '← 回答に戻る'), ('Back to the answer', '回答に戻る'), ('clear', 'クリア'),
 ('external value', '外部の価値'), ('external security', '外部のセキュリティ'), ('external value · Web hosting provider', '外部の価値 · ウェブホスティングの提供者'), ('external security · Acme SOC', '外部のセキュリティ · Acme SOC'),
 ('after D3PM1a or later', 'D3PM1a 以降'), ('after D2AM1b Risk Management', 'D2AM1b リスクマネジメント の後'),
 # L. relationship 1.3
 ('1.3 controls VA', '1.3 VAをコントロールする'), ('3.5 controls SA', '3.5 SAを管理する'), ('Controlled by (1.3)', 'コントロールする人（1.3）'),
 ('VPe (Dan) now controls VC (Ledger code) (1.3). 2 to fix · Ctrl+Z undoes.', 'VPe (Dan) が VC (Ledger code) をコントロールします（1.3）。Ctrl+Z で元に戻せます。'),
]
out = tr(PAGE, [a for a, b in EXP]); bad = [(a, b, o) for (a, b), o in zip(EXP, out) if o != b]
for a, b, o in bad: print('FAIL', a[:70], '\n     want', b, '\n     got ', o)
print('PASS' if not bad else 'FAIL', 'the texts of the second part read as expected: %d of %d' % (len(EXP) - len(bad), len(EXP)))
# nothing else moved: every English piece of the scans, before and after
S = '/tmp/claude-0/-home-claude/e17813b9-0777-5729-9923-c388e58cb9da/scratchpad/rev699f/'; EN = set()
for f in ('owner.json', 'roles.json', 'extra.json'):
    for v, per in json.load(open(S + f))['res'].items():
        for key, r in per.items():
            if key.endswith('/en'):
                for kind in ('txt', 'tt', 'ph'): EN.update(r.get(kind, []))
ens = sorted(EN); a = tr(BEFORE, ens); b = tr(PAGE, ens); diff = [(e, x, y) for e, x, y in zip(ens, a, b) if x != y]
print('English pieces of the scans: %d · translated differently by the new page: %d' % (len(ens), len(diff)))
JP = re.compile(r'[぀-ヿ一-鿿]'); W2 = re.compile(r"[a-z]{3,}(?:[ ,'’-]+[a-z]{2,}){1,}")
ED = json.load(open('/home/claude/tests/manual_edition.json', encoding='utf8'))   # nav/p701m.py replaces the caption of the Manual ("user guide · <date>") and its entry: the caption of the scans' day is no longer a text of the page
cap = tr(PAGE, ['user guide · ' + ED['short']])[0]; print('PASS' if cap == 'ユーザーガイド · ' + ED['ja'] else 'FAIL', 'the caption of the Manual, "user guide · %s", reads ユーザーガイド · %s' % (ED['short'], ED['ja']), '' if cap == 'ユーザーガイド · ' + ED['ja'] else cap)
diff = [d for d in diff if not d[0].startswith('user guide · ')]
worse = [(e, x, y) for e, x, y in diff if y is None or (x and len(W2.findall(y)) > len(W2.findall(x)))]
for e, x, y in diff[:60]: print('   %s\n      was %s\n      now %s' % (e[:110], (x or 'None')[:110], (y or 'None')[:110]))
print('PASS' if not worse else 'FAIL', 'none of them lost Japanese (%d)' % len(worse))
if bad or worse or cap != 'ユーザーガイド · ' + ED['ja']: sys.exit(1)
