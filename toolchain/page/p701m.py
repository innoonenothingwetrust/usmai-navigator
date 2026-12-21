#!/usr/bin/env python3
"""p701m.py (v701, second step, 4 Dec 2026): the page follows the Manual of December 2026 and the modules imported again.
   Jacques, 4 Dec 15:23: "We certainly need a manual refresh." 15:27: "I would really like this to be the final publication before the launch."
   The page changes ONLY in what follows the Manual and the modules:
   1. the Manual's date line, English and Japanese ("<date> · matches the Navigator as published on this date (v701)");
   2. the line "user guide · <date>" of the search results and its Japanese entry in the dictionary;
   3. the Manual's outline, English and Japanese (MN_OUTLINE, MN_OUTLINE_JA), as mkhtml.py writes them;
   4. the module index (MD_INDEX): number of slides and date of the modules imported again (MD701 in the environment).
   No code changes: no button, no listener, no database call, no stored value.
   The published page is  p701.py (v700 -> v701, the code)  then  p701m.py (this step).
   usage: p701m.py IN.html OUT.html MN_OUTLINE.json MN_OUTLINE_JA.json "5 December 2026" "2026年12月5日" "5 Dec 2026"
          (optional MD701 = JSON {id:{n,date}} in the environment for the modules imported again)"""
import sys, json, os
src, dst, oe, oj, D, DJ, DS = sys.argv[1:8]
s = open(src, encoding='utf8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, f'{c} != {n} :: {a[:90]}'; s = s.replace(a, b)
assert '<!-- build v701 -->' in s, 'run p701.py first'
rep("28 November 2026 · matches the Navigator as published on this date (v682)'", D + " · matches the Navigator as published on this date (v701)'")
rep("2026年11月28日 · この日に公開されたナビゲーター（v682）", DJ + " · この日に公開されたナビゲーター（v701）")
rep('<span class="ctx">user guide · 28 Nov 2026</span>', '<span class="ctx">user guide · ' + DS + '</span>')
rep('"user guide · 28 Nov 2026": "ユーザーガイド · 2026年11月28日"', '"user guide · ' + DS + '": "ユーザーガイド · ' + DJ + '"')
ls = s.split('\n')
for name, f in (('MN_OUTLINE', oe), ('MN_OUTLINE_JA', oj)):
    k = [n for n, l in enumerate(ls) if l.lstrip().startswith('const %s = [[' % name)]; assert len(k) == 1, (name, k)
    l = ls[k[0]]; ind = l[:len(l) - len(l.lstrip())]; old = json.loads(l.strip()[len('const %s = ' % name):-1]); new = json.load(open(f, encoding='utf8'))
    print(name, len(old), '->', len(new), 'same' if old == new else 'changed'); ls[k[0]] = ind + 'const %s = ' % name + json.dumps(new, ensure_ascii=False) + ';'
s = '\n'.join(ls)
MD = json.loads(os.environ.get('MD701', '{}'))
if MD:
    i = s.index('const MD_INDEX = ['); j = s.index('];', i); arr = json.loads(s[i + len('const MD_INDEX = '):j + 1]); seen = set()
    for m in arr:
        if m['id'] in MD: print('MD_INDEX', m['id'], m['n'], m['date'], '->', MD[m['id']]); m.update(MD[m['id']]); seen.add(m['id'])
    assert seen == set(MD), (seen, set(MD))
    s = s[:i] + 'const MD_INDEX = ' + json.dumps(arr, ensure_ascii=False) + s[j + 1:]
open(dst, 'w', encoding='utf8').write(s); print('ok', len(s))
