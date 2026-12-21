"""untranslated_ui701.py PAGE: lettering written in the page's code between tags (buttons, labels, headings) for which the Japanese screen has no Japanese.
   Taken from the code (not from the data): every fixed text between '>' and '<' in the scripts, and every title="…" / placeholder="…" / aria-label="…";
   each is given to the page's translator (node, no browser). Listed: those it leaves in English."""
import sys, re, json, subprocess, collections
PAGE = sys.argv[1]; s = open(PAGE, encoding='utf8').read()
# the scripts only, without the dictionary lines and the big data blocks
code = '\n'.join(l for l in s.split('\n') if not l.startswith('  const J = {') and not l.startswith('  const P = [') and len(l) < 60000)
W = re.compile(r'[A-Za-z]{3,}')
cand = collections.Counter()
for m in re.finditer(r'>([^<>{}`$\\\n]{2,90})<', code):
    t = m.group(1).strip()
    if W.search(t) and not re.search(r'[=;()\[\]]|=>|\bconst\b|\breturn\b|&&|\|\|', t): cand[t] += 1
attrs = collections.Counter()
for m in re.finditer(r'(?:title|placeholder|aria-label)="([^"${}\\\n]{3,160})"', code):
    t = m.group(1).strip()
    if W.search(t): attrs[t] += 1
def run(L): return json.loads(subprocess.run(['node', '/home/claude/guide/check/tr_node.js', PAGE], input=json.dumps(L), capture_output=True, text=True, check=True).stdout)
for name, C in (('between tags', cand), ('hover texts and hints', attrs)):
    L = sorted(C); out = run([x.replace('&amp;', '&').replace('&nbsp;', ' ') for x in L]); miss = [a for a, o in zip(L, out) if o is None]
    print('\n== %s: %d different, the translator has Japanese for %d, none for %d' % (name, len(L), len(L) - len(miss), len(miss)))
    for a in miss: print('   %s' % a[:150])
