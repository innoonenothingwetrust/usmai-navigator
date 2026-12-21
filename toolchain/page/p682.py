#!/usr/bin/env python3
"""v682 (28 Nov 2026): the Manual refresh for v677-v681. The page changes only in what follows the Manual (and the modules, when MD682 is given):
   Manual date line and outline (English and Japanese) for the Manual of 28 November 2026.
   usage: p682.py v681.html v682.html MN_OUTLINE.json MN_OUTLINE_JA.json   (optional MD682 = JSON {id:{n,date}} in the environment for re-imported modules)"""
import sys, json, os
src, dst, oe, oj = sys.argv[1:5]
s = open(src, encoding='utf8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, f'{c} != {n} :: {a[:90]}'; s = s.replace(a, b)
rep("26 November 2026 · matches the Navigator as published on this date (v676)'", "28 November 2026 · matches the Navigator as published on this date (v682)'")
rep("2026年11月26日 · この日に公開されたナビゲーター（v676）", "2026年11月28日 · この日に公開されたナビゲーター（v682）")
rep('<span class="ctx">user guide · 26 Nov 2026</span>', '<span class="ctx">user guide · 28 Nov 2026</span>')
rep('"user guide · 26 Nov 2026": "ユーザーガイド · 2026年11月26日"', '"user guide · 28 Nov 2026": "ユーザーガイド · 2026年11月28日"')
ls = s.split('\n')
for name, f in (('MN_OUTLINE', oe), ('MN_OUTLINE_JA', oj)):
    k = [n for n, l in enumerate(ls) if l.lstrip().startswith('const %s = [[' % name)]; assert len(k) == 1, (name, k)
    l = ls[k[0]]; ind = l[:len(l) - len(l.lstrip())]; old = json.loads(l.strip()[len('const %s = ' % name):-1]); new = json.load(open(f, encoding='utf8'))
    print(name, len(old), '->', len(new), 'same' if old == new else 'changed'); ls[k[0]] = ind + 'const %s = ' % name + json.dumps(new, ensure_ascii=False) + ';'
s = '\n'.join(ls)
MD = json.loads(os.environ.get('MD682', '{}'))
if MD:
    i = s.index('const MD_INDEX = ['); j = s.index('];', i); arr = json.loads(s[i + len('const MD_INDEX = '):j + 1])
    for m in arr:
        if m['id'] in MD: print('MD_INDEX', m['id'], m['n'], m['date'], '->', MD[m['id']]); m.update(MD[m['id']])
    s = s[:i] + 'const MD_INDEX = ' + json.dumps(arr, ensure_ascii=False) + s[j + 1:]
rep('<!-- build v681 -->', '<!-- build v682 -->')
open(dst, 'w', encoding='utf8').write(s); print('ok', len(s))
