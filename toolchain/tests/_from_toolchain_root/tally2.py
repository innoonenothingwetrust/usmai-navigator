"""tally2.py DIR: the result of a full run: test files (the helper files _*.txt set aside), PASS and FAIL lines, exit codes, tracebacks."""
import sys, glob, os, re
R = sys.argv[1]; res = {}
for f in sorted(glob.glob(R + '/*.txt')):
    n = os.path.basename(f)[:-4]
    if n.startswith('_'): continue
    t = open(f, errors='replace').read(); m = re.findall(r'^exit (\d+)', t, re.M)
    res[n] = (len(re.findall(r'^PASS', t, re.M)), len(re.findall(r'^FAIL', t, re.M)), m[-1] if m else '?', 'Traceback' in t)
bad = [(k, v) for k, v in res.items() if v[1] or v[2] != '0' or v[3]]
print('%d files · %d PASS · %d FAIL · not ended with exit 0: %s · tracebacks: %s' % (len(res), sum(v[0] for v in res.values()), sum(v[1] for v in res.values()), [k for k, v in res.items() if v[2] != '0'], [k for k, v in res.items() if v[3]]))
print('streams done:', [i for i in (1, 2, 3) if os.path.exists(R + '/S%d.done' % i)], '· start', open(R + '/_start.txt').read().strip() if os.path.exists(R + '/_start.txt') else '?', '· end', open(R + '/_end.txt').read().strip() if os.path.exists(R + '/_end.txt') else '(running)')
for k, v in bad: print('  !!', k, v)
