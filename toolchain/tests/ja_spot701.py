"""ja_spot701.py LIST.txt: evidence for the list of fixed labels that have no Japanese (tests/untranslated_ui701.py).
   The page is opened in Japanese; every mode is visited, plus a few states (a game page, the Matrix with its plan chooser, the Workbench's plans,
   Build with an example and its Check view); for each, which labels of LIST.txt stand on the screen in English (visible text and the options of choosers).
   Run alone (a browser script). Reads NAV_HTML or the test site."""
import sys, re, os, json
sys.path.insert(0, '/home/claude/guide/capture'); LIST = sys.argv[1]; sys.argv = sys.argv[:1] + ['__none__']
os.chdir('/home/claude/guide/capture')
import c_1109 as C
from base import *
cand = []
for l in open(LIST, encoding='utf8'):
    if l.startswith('== hover'): break
    if l.startswith('   '): t = l.strip(); cand.append(t) if len(t) > 4 and not re.search(r"^['`,:]|\?\s*'|^\W+$", t) else None
def mode(pg, m, w=1100): pg.evaluate("(m)=>document.getElementById('m-'+m).click()", m); pg.wait_for_timeout(w)
def texts(pg): return pg.evaluate("(()=>{const out=new Set(); const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT); let n; while((n=w.nextNode())){ const e=n.parentElement; if(!e||e.closest('script,style,#data')) continue; const t=n.nodeValue.replace(/\\s+/g,' ').trim(); if(t) out.add(t);} document.querySelectorAll('option').forEach(o=>out.add(o.textContent.replace(/\\s+/g,' ').trim())); return [...out]})()")
seen = {}
def look(pg, where):
    T = set(texts(pg)); hit = [c for c in cand if c in T]
    for h in hit: seen.setdefault(h, []).append(where)
    print('%-34s pieces %5d · labels of the list on screen in English: %d' % (where, len(T), len(hit)), flush=True)
with sync_playwright() as p:
    b, pg, errs = C.fresh(p); pg.evaluate("document.getElementById('langbtn').click()"); pg.wait_for_timeout(2000)
    print('language button now reads:', pg.inner_text('#langbtn')[:20])
    for m in ['work', 'chains', 'threats', 'graph', 'build', 'theory', 'cases', 'games']:
        try: mode(pg, m); look(pg, 'mode ' + m)
        except Exception as e: print('mode', m, 'failed', str(e)[:100])
    for h, name in (('#game-E1', 'game E1'), ('#game-D4-P', 'game D4-P'), ('#game-BOARD', 'Scoreboard'), ('#g-V.attack', 'Graph ATT&CK'), ('#PAE-IA-0008', 'a PAE page'), ('#case-uc3', 'use case 3')):
        try: pg.evaluate("(h)=>{location.hash=h}", h); pg.wait_for_timeout(1500); look(pg, name)
        except Exception as e: print(name, 'failed', str(e)[:100])
    # Build: an example, then the Check view
    try:
        mode(pg, 'build', 1200); pg.evaluate("document.querySelector('[data-bd-act=\"example\"], [data-bd-ex]')?.click()"); pg.wait_for_timeout(900); look(pg, 'Build, after the example button')
        pg.evaluate("document.querySelector('[data-bd-view=\"check\"], .bd-chkpill')?.click()"); pg.wait_for_timeout(900); look(pg, 'Build, Check view')
    except Exception as e: print('build states failed', str(e)[:100])
    print('\nlabels of the list seen on the Japanese screen in English:', len(seen), 'of', len(cand))
    for k, v in sorted(seen.items()): print('   %-70s %s' % (k[:70], ', '.join(v[:3])))
    print('page errors', errs[:3]); b.close()
