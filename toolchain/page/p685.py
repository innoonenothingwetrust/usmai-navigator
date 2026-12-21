#!/usr/bin/env python3
"""v685 (Jacques, 29 Nov 2026): Japanese only.
   (a) the human translator's words (lexicon H series): Work period 作業期間 -> 作業時間 everywhere in the dictionary and its patterns;
       'protection received' 受け取った保護 -> 受け取られた保護.
   (b) Japanese for the descriptions that were still English in Japanese mode: 39 targets and security elements, 25 threat classes,
       22 Security Domains (subject and purpose) and 138 stages: ja_tt.json and ja_cs.json, keyed by the English text in src_tt.json / src_cs.json.
   English is untouched. usage: p685.py v684.html v685.html DIR_WITH_JSON"""
import sys, json
src, dst, D = sys.argv[1:4]
s = open(src, encoding='utf8').read()
ls = s.split('\n'); j = [n for n, l in enumerate(ls) if l.startswith('  const J = {')]; assert len(j) == 1; j = j[0]
PT = '.map(([r, t]) => [new RegExp(r), t]);'; assert ls[j + 1].startswith('  const P = [') and ls[j + 1].endswith(PT)
J = json.loads(ls[j][len('  const J = '):-1]); P = json.loads(ls[j + 1][len('  const P = '):-len(PT)])
n1 = sum(v.count('作業期間') for v in J.values()) + sum(t.count('作業期間') for r, t in P)
J = {k: v.replace('作業期間', '作業時間').replace('受け取った保護', '受け取られた保護') for k, v in J.items()}
P = [[r, t.replace('作業期間', '作業時間')] for r, t in P]
add = 0
for sf, jf in (('src_tt.json', 'ja_tt.json'), ('src_cs.json', 'ja_cs.json')):
    S = json.load(open(D + '/' + sf, encoding='utf8')); T = json.load(open(D + '/' + jf, encoding='utf8'))
    for k, name, en in S:
        assert k in T, k
        if en in J: assert J[en] == T[k], (en, J[en], T[k]); continue
        J[en] = T[k]; add += 1
ls[j] = '  const J = ' + json.dumps(J, ensure_ascii=False) + ';'; ls[j + 1] = '  const P = ' + json.dumps(P, ensure_ascii=False) + PT
s = '\n'.join(ls)
assert s.count('<!-- build v684 -->') == 1 and s.count('>v684</span></h1>') == 1
s = s.replace('<!-- build v684 -->', '<!-- build v685 -->').replace('>v684</span></h1>', '>v685</span></h1>')
open(dst, 'w', encoding='utf8').write(s); print('ok', len(s), 'work period', n1, 'descriptions added', add, 'J', len(J))
