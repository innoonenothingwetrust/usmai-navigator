"""tally.py DIR [PREV_DIR]: the full run in DIR: per file the checks passed and failed and the exit code; totals; differences from PREV_DIR."""
import sys, os, re, glob
def read(d):
    out = {}
    for f in sorted(glob.glob(os.path.join(d, '*.txt'))):
        t = open(f, errors='replace').read(); n = os.path.basename(f)[:-4]
        p = len(re.findall(r'^PASS', t, re.M)); x = len(re.findall(r'^FAIL', t, re.M)); m = re.findall(r'^exit (\d+)', t, re.M)
        out[n] = (p, x, m[-1] if m else '?', 'Traceback' in t)
    return out
A = read(sys.argv[1]); B = read(sys.argv[2]) if len(sys.argv) > 2 else {}
tp = sum(v[0] for v in A.values()); tf = sum(v[1] for v in A.values())
print(len(A), 'files ·', tp, 'PASS ·', tf, 'FAIL · exit codes not 0:', [k for k, v in A.items() if v[2] != '0'], '· tracebacks:', [k for k, v in A.items() if v[3]])
for k, v in A.items():
    if v[1] or v[2] != '0' or v[3]: print('  !!', k, v)
if B:
    print('compared with', sys.argv[2], ':', len(B), 'files ·', sum(v[0] for v in B.values()), 'PASS')
    for k in sorted(set(A) | set(B)):
        a = A.get(k); b = B.get(k)
        if not a or not b or a[0] != b[0] or a[1] != b[1]: print('  differs:', k, 'now', a, 'before', b)
