"""mixed_ja701b.py PAGE SCAN.json [...]: which patterns of the translator leave English words in a Japanese line, and why.
   For every English piece of the scans that a pattern translates: each captured group written back as it is ($1, not $T1) that holds English words.
   'known' = the dictionary already has the Japanese of that group (the pattern only has to use it); 'new' = it has not."""
import sys, json, re, subprocess, collections
PAGE = sys.argv[1]; FILES = sys.argv[2:]
JP = re.compile(r'[぀-ヿ一-鿿]'); W2 = re.compile(r"[A-Za-z][a-z]+(?:[ ,'’-]+[A-Za-z]?[a-z]+){1,}"); W1 = re.compile(r'\b[a-z]{4,}\b')
EN = set()
for f in FILES:
    for v, per in json.load(open(f))['res'].items():
        for key, r in per.items():
            if key.endswith('/en'): EN.update(r.get('txt', [])); EN.update(r.get('tt', [])); EN.update(r.get('ph', []))
ens = sorted(EN); res = json.loads(subprocess.run(['node', '/home/claude/guide/check/tr_trace.js', PAGE], input=json.dumps(ens), capture_output=True, text=True, check=True).stdout)
by = collections.defaultdict(list)
for a, r in zip(ens, res):
    if r['p'] < 0 or not r['o']: continue
    t = r['t']
    for i, g in enumerate(r['g'], 1):
        if g is None: continue
        if ('$%d' % i) in t and ('$T%d' % i) not in t and (W2.search(g) or (W1.search(g) and not re.search(r'[A-Z]', g))):
            by[(r['p'], r['r'], t, i)].append((g, r['gt'][i - 1], a))
print('English pieces (text, hover text, hints):', len(ens), '· patterns that write an English group back as it is:', len(by))
for (pi, rx, t, i), L in sorted(by.items(), key=lambda kv: -len(kv[1])):
    known = [x for x in L if x[1] and x[1] != x[0]]; gs = sorted(set(x[0] for x in L))
    print('\n#%d  %s  ->  %s   [group %d · %d pieces · %d different · dictionary knows %d]' % (pi, rx[:90], t[:70], i, len(L), len(gs), len(set(x[0] for x in known))))
    for g in gs[:6]:
        k = next((x[1] for x in L if x[0] == g and x[1] and x[1] != g), None)
        print('      %s%s' % (g[:110], ('   = ' + k[:60]) if k else ''))
