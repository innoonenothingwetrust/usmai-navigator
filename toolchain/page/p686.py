#!/usr/bin/env python3
"""v686 (Jacques, 29 Nov 2026: 'I'd like to proceed with the translation of that text'): Japanese only.
   SAMPLE: the four lines (target, threat, security act, assurance) of the 253 PAEs of Security Domain 01, 834 texts (ja_pae.json),
   added to the dictionary; the PAE cards and the four-line table are no longer skipped by the translator. English untouched. usage: p686.py v685.html v686.html DIR_WITH_JSON"""
import sys, json
src, dst, D = sys.argv[1:4]
s = open(src, encoding='utf8').read()
ls = s.split('\n'); j = [n for n, l in enumerate(ls) if l.startswith('  const J = {')]; assert len(j) == 1; j = j[0]
J = json.loads(ls[j][len('  const J = '):-1]); T = json.load(open(D + '/ja_pae.json', encoding='utf8')); add = clash = 0
for en, ja in T.items():
    if en in J:
        if J[en] != ja: clash += 1; print('kept existing:', en, '|', J[en], '| not', ja)
        continue
    J[en] = ja; add += 1
sw = 0  # ruling 29 Nov 16:22 'she rules': adversary = 敵対者 (translator H031); attacker stays 攻撃者
for en in list(J):
    if 'dversar' in en and '攻撃者' in J[en]: J[en] = J[en].replace('攻撃者', '敵対者'); sw += 1
print('adversary switched', sw)
ls[j] = '  const J = ' + json.dumps(J, ensure_ascii=False) + ';'; s = '\n'.join(ls)
# the four lines of a PAE were kept out of the translator (21 Nov: registry content in English). They now pass through it: a text with Japanese shows it, a text without stays English.
A = "textarea,input,.mr-v,.el .val,.full,.src,.alt,.wb-quote"; assert s.count(A) == 1; s = s.replace(A, "textarea,input,.full,.src,.alt,.wb-quote")
assert s.count('<!-- build v685 -->') == 1 and s.count('>v685</span></h1>') == 1
s = s.replace('<!-- build v685 -->', '<!-- build v686 -->').replace('>v685</span></h1>', '>v686</span></h1>')
open(dst, 'w', encoding='utf8').write(s); print('ok', len(s), 'added', add, 'kept', clash, 'J', len(J))
