"""toasts_ja701.py PAGE: the short messages (bToast) of the page, as the Japanese screen writes them. No browser.
   Every string or template given to bToast( is taken from the code; ${…} is filled with a number or a name in every combination;
   the page's translator (node) says what the Japanese screen shows. Listed: messages that stay in English, and messages half in English."""
import sys, re, json, subprocess, itertools
PAGE = sys.argv[1]; s = open(PAGE, encoding='utf8').read()
JP = re.compile(r'[぀-ヿ一-鿿]'); W2 = re.compile(r"[A-Za-z][a-z]+(?:[ ,'’-]+[A-Za-z]?[a-z]+){1,}")
def arg(i):            # the text of the argument list that starts at s[i] == '('
    d = 0; j = i; q = None
    while j < len(s):
        c = s[j]
        if q:
            if c == '\\': j += 2; continue
            if c == q: q = None
            elif q == '`' and c == '$' and s[j + 1] == '{':      # skip ${ … } inside a template, with nesting
                k = j + 2; dd = 1
                while dd and k < len(s):
                    if s[k] == '{': dd += 1
                    elif s[k] == '}': dd -= 1
                    k += 1
                j = k; continue
        else:
            if c in '\'"`': q = c
            elif c == '(': d += 1
            elif c == ')':
                d -= 1
                if d == 0: return s[i + 1:j]
        j += 1
    return ''
LIT = re.compile(r"'((?:[^'\\\n]|\\.)*)'|\"((?:[^\"\\\n]|\\.)*)\"|`((?:[^`\\]|\\.)*)`", re.S)
def holes(t):          # split a template into fixed parts and ${…} holes (nesting respected)
    parts = []; cur = ''; j = 0
    while j < len(t):
        if t[j] == '$' and j + 1 < len(t) and t[j + 1] == '{':
            k = j + 2; dd = 1
            while dd and k < len(t):
                if t[k] == '{': dd += 1
                elif t[k] == '}': dd -= 1
                k += 1
            parts.append(cur); parts.append(None); cur = ''; j = k
        else: cur += t[j]; j += 1
    parts.append(cur); return parts
msgs = {}
for m in re.finditer(r'bToast\(', s):
    a = arg(m.end() - 1)
    for l in LIT.finditer(a):
        t = l.group(1) if l.group(1) is not None else l.group(2) if l.group(2) is not None else l.group(3)
        t = t.replace("\\'", "'").replace('\\"', '"').replace('\\n', ' ')
        if len(re.findall(r'[A-Za-z]{3,}', t)) < 2: continue
        msgs.setdefault(t, 0); msgs[t] += 1
FILL = ('3', 'Qname')
ask = []; own = []
for t in msgs:
    p = holes(t); n = sum(1 for x in p if x is None)
    for combo in itertools.product(FILL, repeat=min(n, 4)):
        it = iter(list(combo) + ['3'] * 8); v = ''.join(x if x is not None else next(it) for x in p)
        v = re.sub(r'<[^>]+>', '', v); ask.append(v); own.append(t)
out = json.loads(subprocess.run(['node', '/home/claude/guide/check/tr_node.js', PAGE], input=json.dumps(ask), capture_output=True, text=True, check=True).stdout)
best = {}
for t, a, o in zip(own, ask, out):
    if o is None: best.setdefault(t, (None, a)); continue
    left = W2.findall(re.sub(r'Qname', '', o)); cur = best.get(t)
    if cur is None or cur[0] is None or len(left) < len(cur[2]): best[t] = (o, a, left)
eng = [t for t, b in best.items() if b[0] is None]; half = [(t, b) for t, b in best.items() if b[0] is not None and b[2]]
print('messages in the code:', len(msgs), '· all Japanese:', len(msgs) - len(eng) - len(half), '· half in English:', len(half), '· the translator has nothing (English, or built from parts):', len(eng))
print('\n== half in English')
for t, b in half: print('  EN  %s\n  JA  %s\n' % (b[1][:200], b[0][:200]))
print('== the translator has nothing for these as one piece')
for t in eng: print('  ', best[t][1][:190])
