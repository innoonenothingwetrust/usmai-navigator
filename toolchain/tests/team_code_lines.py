"""team_code_lines.py OLD.html NEW.html (7 Dec 2026): do the lines changed or added between two builds touch the team code
   (Team window, Team button, seats, accounts, lead, name, colour)? And are the lines that hold the team code identical in the two?"""
import sys, difflib, re
a = open(sys.argv[1], encoding='utf8').read().split('\n'); b = open(sys.argv[2], encoding='utf8').read().split('\n')
TEAM = re.compile(r"tmpop|tmhud|tm[A-Z]\w*\(|\bTM\.|seat/|usm-me|usm-dev|usm-col|wb-team|acct__|lead/|tmApply|tmFromTeam|type your name|What color are you|This machine")
n = 0; hits = []
for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
    if tag == 'equal': continue
    old = a[i1:i2]; new = b[j1:j2]
    for k, lb in enumerate(new):
        n += 1; la = old[k] if k < len(old) else ''; p = 0
        while p < min(len(la), len(lb)) and la[p] == lb[p]: p += 1
        q = 0
        while q < min(len(la), len(lb)) - p and la[-1 - q] == lb[-1 - q]: q += 1
        ma, mb = la[p:len(la) - q], lb[p:len(lb) - q]; t = bool(TEAM.search(ma) or TEAM.search(mb))
        if t: hits.append(j1 + k + 1)
        print('line %d of the new build: %s, %d characters differ; names the team code: %s' % (j1 + k + 1, 'changed' if la else 'added', len(mb), t))
ta = [l for l in a if TEAM.search(l)]; tb = [l for l in b if TEAM.search(l)]; sa = set(ta)
print('lines changed or added:', n, '| of them, lines that name the team code:', len(hits), hits)
print('lines of the page that hold the team code: old', len(ta), 'new', len(tb), '| identical in the two builds:', sum(1 for l in tb if l in sa), '| not identical:', [i + 1 for i, l in enumerate(b) if TEAM.search(l) and l not in sa])
ok = not hits and len(ta) == len(tb) and all(l in sa for l in tb); print('exit', 0 if ok else 1); sys.exit(0 if ok else 1)
