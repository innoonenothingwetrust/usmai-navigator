"""audit698_triage.py FILE.json [...]: from the scans, the lettering that is a defect candidate, sorted into kinds:
 A  grey, white or black lettering on a grey, white or black ground, contrast under 2.2 (not one of the four colours: nothing excuses it)
 D  coloured lettering on a coloured ground, contrast under 2.2
 P  one of the four colours on white / on black (the ruling): only counted
Faded-on-purpose parts are left out (BIA 'dim', the Top button while hidden, disabled buttons are listed apart)."""
import sys, json, re, collections
def rgb(h): return [int(h[i:i+2], 16) for i in (1, 3, 5)]
def sat(h): c = rgb(h); return max(c) - min(c)
SKIP = re.compile(r'bia-dim|totop|i\.chev')
A = collections.defaultdict(lambda: {'r': 9, 'views': set(), 'themes': set(), 'n': 0, 't': [], 'fs': 0})
D = collections.defaultdict(lambda: {'r': 9, 'views': set(), 'themes': set(), 'n': 0, 't': [], 'fs': 0})
DIS = collections.defaultdict(lambda: {'r': 9, 'views': set(), 'themes': set(), 'n': 0, 't': [], 'fs': 0})
P = collections.Counter()
for f in sys.argv[1:]:
    d = json.load(open(f))
    for v, per in d['res'].items():
        for key, r in per.items():
            th = key.split('/')[0]
            for k, o in r['low'].items():
                if SKIP.search(k): continue
                m = re.search(r'\| (#[0-9A-F]{6}) on (#[0-9A-F]{6})', k); tc, bg = m.group(1), m.group(2); dis = k.endswith('| disabled')
                st, sb = sat(tc), sat(bg)
                if o['r'] >= 2.2:
                    if st < 40 and sb < 40: P['grey lettering, contrast 2.2 to 3'] += o['n']
                    continue
                tgt = DIS if dis else A if (st < 40 and sb < 40) else D if (st >= 40 and sb >= 40) else None
                if tgt is None: P[('coloured lettering on grey/white/black' if st >= 40 else 'grey lettering on a coloured ground') + ', under 2.2'] += o['n']
                if tgt is None and not (st < 40 and sb >= 40): continue
                if tgt is None: tgt = D
                kk = re.sub(r' \| disabled$', '', k); x = tgt[kk]; x['r'] = min(x['r'], o['r']); x['views'].add(v); x['themes'].add(th); x['n'] += o['n']; x['fs'] = o['fs']
                for t in o['t']:
                    if t not in x['t'] and len(x['t']) < 4: x['t'].append(t)
def show(title, T):
    print('\n=====', title, '=====')
    for k, x in sorted(T.items(), key=lambda kv: kv[1]['r']):
        print(f"{x['r']:.2f} [{'+'.join(sorted(x['themes']))}] {k} | {x['fs']}px | n={x['n']} | {x['t'][:4]} | {len(x['views'])} views: {sorted(x['views'])[:3]}")
show('A  grey/white/black lettering on a grey/white/black ground, contrast under 2.2', A)
show('D  lettering on a coloured ground, contrast under 2.2', D)
show('disabled buttons, contrast under 2.2 (usual for a button that cannot be pressed)', DIS)
print('\ncounted only:', dict(P))
