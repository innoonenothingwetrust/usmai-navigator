"""audit698_ja.py FILE.json [...]: English left in Japanese mode, text node by text node (second pass of the review, 3 Dec 2026).
A piece of lettering counts when it reads exactly the same in the English and in the Japanese scan of the same view and holds an English word.
Printed by how many views show it. kinds: txt (on the screen), ph (the hint inside a field), tt (hover text)."""
import sys, json, re, collections
WORD = re.compile(r'[A-Za-z][a-z]{2,}')
SKIP = re.compile(r'^(PAE-|[A-Z]{2,4}[-‐]\d|https?:|#[0-9A-Fa-f]{3,6}$|v\d{3}$)')
agg = {k: collections.defaultdict(set) for k in ('txt', 'ph', 'tt')}
for f in sys.argv[1:]:
    d = json.load(open(f))['res']
    for v, per in d.items():
        for kind in agg:
            en = set(); ja = set()
            for key, r in per.items(): (en if key.endswith('/en') else ja).update(r.get(kind, []))
            for t in en & ja:
                if WORD.search(t) and not SKIP.search(t): agg[kind][t].add(v)
for kind in ('txt', 'ph', 'tt'):
    print('\n=====', kind, len(agg[kind]), 'different pieces =====')
    for t, vs in sorted(agg[kind].items(), key=lambda kv: (-len(kv[1]), kv[0])): print(f'{len(vs):3d} | {t[:170]} | {sorted(vs)[:2]}')
