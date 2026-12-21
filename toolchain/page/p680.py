"""v680 (28 Nov 2026): one fix to v679, found by the review in the one@ chat.
Two rules for the lettering of the Connections map centre card were limited to the black background in their first selector only
(':root[data-theme="dark"] .gmt0.f-gold,.gmt0.f-orange{...}'), so on WHITE a red or blue centre card got white lettering and an orange one black.
Each selector now carries the theme part. Nothing else changes.   usage: p680.py v679.html v680.html"""
import sys
src, dst = sys.argv[1:3]
s = open(src, encoding='utf8').read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:70], s.count(a)); s = s.replace(a, b)
for pre in (':root[data-theme="dark"] ', ':root:not([data-theme="light"]) '):
    rep(pre + '.gmt0.f-gold,.gmt0.f-orange{fill:#000000!important}', pre + '.gmt0.f-gold,' + pre + '.gmt0.f-orange{fill:#000000!important}')
    rep(pre + '.gmt0.f-red,.gmt0.f-blue{fill:#FFFFFF!important}', pre + '.gmt0.f-red,' + pre + '.gmt0.f-blue{fill:#FFFFFF!important}')
rep('<!-- build v679 -->', '<!-- build v680 -->')
open(dst, 'w', encoding='utf8').write(s); print('ok', len(s))
