"""mixed_ja701.py PAGE SCAN.json [...]: lettering that the Japanese screen writes half in Japanese and half in English.
   The scans of the full review (tests/audit698.py: every view, text node by text node, English and Japanese) are read again:
   a piece counts when the Japanese scan shows it with Japanese letters AND a run of English words, and it is not the same as in the English scan.
   Each is then given to the translator of PAGE (run in node, no browser) from its English form when that can be found, to say whether PAGE still writes it so."""
import sys, json, re, subprocess, collections, os
PAGE = sys.argv[1]; FILES = sys.argv[2:]
JP = re.compile(r'[぀-ヿ一-鿿]'); RUN = re.compile(r"[A-Za-z][a-z]+(?:[ ,'’-]+[A-Za-z]?[a-z]+){1,}")   # two or more English words in a row
en = collections.defaultdict(set); ja = collections.defaultdict(set)
for f in FILES:
    d = json.load(open(f))['res']
    for v, per in d.items():
        for key, r in per.items():
            (en if key.endswith('/en') else ja)[v].update(r.get('txt', []))
EN = set().union(*en.values()); JA = set().union(*ja.values())
mixed = collections.defaultdict(set)
for v, s in ja.items():
    for t in s:
        if t in EN: continue
        if JP.search(t) and RUN.search(t): mixed[t].add(v)
print('views', len(ja), '· Japanese pieces', len(JA), '· English pieces', len(EN), '· half and half in the scan:', len(mixed))
# what PAGE's translator makes of every English piece
ens = sorted(EN); out = json.loads(subprocess.run(['node', '/home/claude/guide/check/tr_node.js', PAGE], input=json.dumps(ens), capture_output=True, text=True, check=True).stdout)
now = {}
for a, o in zip(ens, out):
    if o and JP.search(o) and RUN.search(o): now[o] = a
print('half and half from the translator of', os.path.basename(PAGE), 'on the English pieces of the scan:', len(now))
both = sorted(set(now) & set(mixed)); only_now = sorted(set(now) - set(mixed)); only_scan = sorted(set(mixed) - set(now))
print('\n== seen in the scan AND still written so by this page:', len(both))
for t in both: print('  %-3d| %s   <=  %s' % (len(mixed[t]), t[:150], now[t][:110]))
print('\n== from the translator only (the scan did not show them in this form):', len(only_now))
for t in only_now[:80]: print('     | %s   <=  %s' % (t[:150], now[t][:110]))
print('\n== in the scan only (not reproduced from an English piece):', len(only_scan))
for t in only_scan[:120]: print('  %-3d| %s' % (len(mixed[t]), t[:170]))
