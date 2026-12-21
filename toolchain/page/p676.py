#!/usr/bin/env python3
"""v676 (26 Nov 2026): the refresh. The page changes only in what follows the Manual and the modules:
   - Manual date line and outline (English and Japanese) for the Manual of 26 November 2026
   - module index: m01, m02 (71 slides), m13 re-imported from the decks saved on 26 Nov
   - one sentence corrected: a team with no lead takes the lead in the work period, not in the Team window
   usage: p676.py v675.html v676.html MN_OUTLINE.json MN_OUTLINE_JA.json   (MD676 = JSON {id:{n,date}} in the environment)"""
import sys, json, os
src, dst, oe, oj = sys.argv[1:5]
s = open(src, encoding='utf8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, f'{c} != {n} :: {a[:90]}'; s = s.replace(a, b)
# 1. the sentence
OLD = 'Your team has no lead machine yet. One machine takes the lead in the Team window; its canvas is the one that counts.'
NEW = 'Your team has no lead machine yet. One machine takes the lead in the work period (Workbench › the project › Take the lead); its canvas is the one that counts.'
assert s.count(OLD) == 2; s = s.replace(OLD, NEW)
rep('"' + NEW + '": "チームにまだリードマシンがありません。1台がチームウィンドウでリードを取ります。カウントされるのはそのキャンバスです。"',
    '"' + NEW + '": "チームにまだリードマシンがありません。1台が作業期間（ワークベンチ › プロジェクト › リードを引き受ける）でリードを引き受けます。カウントされるのはそのキャンバスです。"')
# 2. the Manual: date lines
rep("22 November 2026 · matches the Navigator as published on this date (v665)'", "26 November 2026 · matches the Navigator as published on this date (v676)'")
rep("2026年11月22日 · この日に公開されたナビゲーター（v665）", "2026年11月26日 · この日に公開されたナビゲーター（v676）")
rep('<span class="ctx">user guide · 22 Nov 2026</span>', '<span class="ctx">user guide · 26 Nov 2026</span>')
rep('"user guide · 22 Nov 2026": "ユーザーガイド · 2026年11月22日"', '"user guide · 26 Nov 2026": "ユーザーガイド · 2026年11月26日"')
# 3. the Manual: outlines
ls = s.split('\n')
for name, f in (('MN_OUTLINE', oe), ('MN_OUTLINE_JA', oj)):
    k = [n for n, l in enumerate(ls) if l.lstrip().startswith('const %s = [[' % name)]; assert len(k) == 1, (name, k)
    l = ls[k[0]]; ind = l[:len(l) - len(l.lstrip())]; old = json.loads(l.strip()[len('const %s = ' % name):-1]); new = json.load(open(f, encoding='utf8'))
    print(name, len(old), '->', len(new)); ls[k[0]] = ind + 'const %s = ' % name + json.dumps(new, ensure_ascii=False) + ';'
s = '\n'.join(ls)
# 4. the modules
MD = json.loads(os.environ['MD676'])
i = s.index('const MD_INDEX = ['); j = s.index('];', i); arr = json.loads(s[i + len('const MD_INDEX = '):j + 1])
for m in arr:
    if m['id'] in MD: print('MD_INDEX', m['id'], m['n'], m['date'], '->', MD[m['id']]); m.update(MD[m['id']])
s = s[:i] + 'const MD_INDEX = ' + json.dumps(arr, ensure_ascii=False) + s[j + 1:]
rep('<!-- build v675 -->', '<!-- build v676 -->')
open(dst, 'w', encoding='utf8').write(s); print('ok', len(s))
