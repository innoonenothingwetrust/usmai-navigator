#!/usr/bin/env python3
"""v684 (Jacques, 29 Nov 2026 09:53): 'I'd like to be able to see the version of the tool, maybe in the header'.
   The version of the Navigator stands beside the title, small and muted, on every view and in both languages: no box, no button.
   The Manual keeps its own date line. One place holds the number: the span below and the build comment are written by this script.
   usage: p684.py v683.html v684.html [version]"""
import sys
src, dst = sys.argv[1:3]; V = sys.argv[3] if len(sys.argv) > 3 else 'v684'
s = open(src, encoding='utf8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, f'{c} != {n} :: {a[:100]}'; s = s.replace(a, b)
rep('title="Copyright and licence">©</button></sup></h1>',
    'title="Copyright and licence">©</button></sup><span class="usm-ver" id="usm-ver" title="Version of the Navigator">' + V + '</span></h1>')
END = '.gi .gl .gly{width:11px;height:11px;margin-right:6px;vertical-align:-1px}\n'
assert s.count(END) == 1
s = s.replace(END, END + "/* v684: the version of the tool beside the title */\n.brand h1 .usm-ver{font:500 12px var(--f-body);color:var(--muted);margin-left:10px;letter-spacing:0;white-space:nowrap}\n")
rep('<!-- build v683 -->', '<!-- build ' + V + ' -->')
open(dst, 'w', encoding='utf8').write(s); print('ok', len(s))
