"""probe710b.py VER: on black, every visible piece that is a relationship number (1.x to 4.x): its colour, and whether the page tagged it (usm-k). And the markup of the list "It can link"."""
import sys, json, re, os, collections; sys.path.insert(0, '/home/claude/tests')
VER = sys.argv[1]
import census709 as C
from playwright.sync_api import sync_playwright
C.GRAB = """()=>{const out=[]; const visT=(n)=>{const r=document.createRange(); r.selectNodeContents(n); const b=r.getBoundingClientRect(); return b.width>0&&b.height>0};
  const w=document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); let n;
  while((n=w.nextNode())){ const t=n.nodeValue.replace(/\\s+/g,' ').trim(); if(!/^[1-4]\\.\\d(\\.\\d)?$/.test(t)) continue; const e=n.parentElement; if(!e||e.closest('script,style,template')||!visT(n)) continue;
    const cs=getComputedStyle(e); if(cs.visibility==='hidden') continue; const svg=e instanceof SVGElement;
    const anc=[]; let a=e; for(let i=0;i<4&&a&&a!==document.body;i++,a=a.parentElement) anc.push(a.tagName.toLowerCase()+'.'+((a.getAttribute('class')||'').trim().split(/\\s+/).join('.')));
    out.push([anc.join(' < ').slice(0,150), t, svg?cs.fill:cs.color, e.classList.contains('usm-k'), !!e.closest('h1,h2,h3,h4,h5,h6,.layer-h,.fam-h,.ggh,.rg-h,.wb-gh-r,.wb-gh-b,.bia-t th,.map thead .fam,.map tr.gh'), !!e.closest('[aria-pressed="true"],.sc')]) }
  const can=document.querySelector('.bd-about .bd-can'); if(can) out.push(['@@CAN', can.outerHTML.slice(0,2600), '', false, false, false]);
  return out}"""
with sync_playwright() as p:
    D = C.take(p, '/home/claude/site/index_v%s.html' % VER, 'dark')
agg = collections.Counter(); ex = {}; vs = collections.defaultdict(set); can = None
for v, L in D.items():
    if v.startswith('_'): continue
    for x in L:
        if x[0] == '@@CAN': can = can or x[1]; continue
        fam = x[1][0]; k = (fam, x[2], 'tagged' if x[3] else 'NOT tagged', 'title' if x[4] else '', 'pressed' if x[5] else '', re.sub(r'\.usm-k|\.k-[grbon]\b', '', x[0])[:110])
        agg[k] += 1; vs[k].add(v)
print(D['_ver'], 'errors', D['_errs'])
for k, n in sorted(agg.items(), key=lambda z: (z[0][0], z[0][1], -z[1])): print(n, k[:5], k[5], '|', sorted(vs[k])[:3])
print('TOTAL', sum(agg.values()), 'family 3:', sum(n for k, n in agg.items() if k[0] == '3'), 'family 3 by colour:', collections.Counter({k[1]: 0 for k in agg}) + collections.Counter(dict(collections.Counter([k[1] for k, n in agg.items() if k[0] == '3' for _ in range(n)]))))
print('CAN:', can)
