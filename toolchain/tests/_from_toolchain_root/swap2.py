"""swap2.py NNN: puts the build proj/vNNN.html into the two other test pages, site/index_live.html (the page with the service's own wrapper,
read by tests/t_wide.py) and site/index_cap.html (read by tests/t_g683.py), from their v701 originals kept as site/index_live_v701.html
and site/index_cap_v701.html. (7 Dec 2026: in the full runs of v702, v703 and v704 these two pages were still the v701 build.)"""
import sys, os, shutil
H = '/home/claude/'; N = sys.argv[1]
new = open(H + 'proj/v%s.html' % N, encoding='utf8').read(); old = open(H + 'proj/v701.html', encoding='utf8').read(); M = '<!-- build v701 -->'
anchor = "if (state.mode !== 'theory' && state.mode !== 'manual') setMode(state.mode);"
for f in ('index_cap', 'index_live'):
    keep = H + 'site/%s_v701.html' % f
    if not os.path.exists(keep): shutil.copyfile(H + 'site/%s.html' % f, keep)
    s = open(keep, encoding='utf8').read(); i = s.find(old[:300]); j = s.find(M); assert i >= 0 and j > i and s.count(M) == 1, f
    g = old if f == 'index_live' else old.replace(anchor, "if (!window.__keep && " + anchor[4:]); assert s[i:j + len(M)] == g.rstrip('\n'), f + ': the kept page does not hold the v701 build unchanged'
    body = new
    if f == 'index_cap': assert new.count(anchor) == 1; body = new.replace(anchor, "if (!window.__keep && " + anchor[4:])
    out = s[:i] + body.rstrip('\n') + s[j + len(M):]; assert out.count('<!-- build v%s -->' % N) == 1 and (N == '701' or M not in out)
    open(H + 'site/%s.html' % f, 'w', encoding='utf8').write(out); print('site/%s.html = v%s' % (f, N), len(out.encode('utf8')), 'bytes')
