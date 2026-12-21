"""t_v684.py (v684): the version of the tool beside the title, on every view, both languages, both backgrounds.   Run: python3 t_v684.py"""
import sys, os, re
sys.path.insert(0, '/home/claude/guide/capture'); os.chdir('/home/claude/guide/capture'); sys.argv = sys.argv[:1] + ['__none__']
import c_1109 as C
from base import *
OUT = '/tmp/claude-0/-home-claude/e17813b9-0777-5729-9923-c388e58cb9da/scratchpad/'
OKS = []
def ok(n, c, i=''): OKS.append(bool(c)); print('PASS' if c else 'FAIL', n, '' if c else '-> ' + str(i)[:300]); sys.stdout.flush()
Q = "(()=>{const e=document.getElementById('usm-ver'),r=e.getBoundingClientRect(),h=e.closest('h1').getBoundingClientRect(),c=getComputedStyle(e);return {t:e.textContent,vis:r.width>0&&r.height>0,sameLine:r.top>=h.top-2&&r.bottom<=h.bottom+2,bg:c.backgroundColor,bd:c.borderTopWidth,col:c.color,cmt:(document.documentElement.outerHTML.match(/<!-- build (v\\d+) -->/)||[])[1],h1:e.closest('h1').textContent}})()"
with sync_playwright() as p:
    for th in ('light', 'dark'):
        for lang in ('en', 'ja'):
            b, pg, errs = C.fresh(p, owner=True)
            pg.evaluate("([t,l])=>{localStorage.setItem('usm-pae-explorer-theme',t);localStorage.setItem('usm-lang',l)}", [th, lang]); pg.reload(wait_until='commit'); pg.wait_for_timeout(4000)
            r = pg.evaluate(Q); tag = f'{th}/{lang}'
            ok(f'{tag}: the version is shown beside the title and equals the build comment', r['vis'] and re.fullmatch(r'v\d{3}', r['t']) and r['t'] == r['cmt'] and r['sameLine'], r)
            ok(f'{tag}: plain muted text, no box', r['bg'] == 'rgba(0, 0, 0, 0)' and r['bd'] == '0px', r)
            seen = []
            for m in ('m-graph', 'm-build', 'm-manual', 'm-theory'):
                pg.evaluate("(m)=>document.getElementById(m)&&document.getElementById(m).click()", m); pg.wait_for_timeout(900); seen.append(pg.evaluate(Q)['vis'])
            ok(f'{tag}: still there on Graph, Build, Manual, Theory', all(seen), seen)
            ok(f'{tag}: no page error', not errs, errs[:2])
            pg.evaluate("document.getElementById('m-graph').click()"); pg.wait_for_timeout(800)
            pg.screenshot(path=OUT + f'v684_header_{th}_{lang}.png', clip=dict(x=0, y=0, width=1440, height=150)); b.close()
    b, pg, errs = C.fresh(p, owner=True, w=900, h=800); pg.wait_for_timeout(500); r = pg.evaluate(Q)
    ok('narrow window (900 px): the version is still visible', r['vis'], r); pg.screenshot(path=OUT + 'v684_header_narrow.png', clip=dict(x=0, y=0, width=900, height=170)); b.close()
print(f'{sum(OKS)}/{len(OKS)}'); sys.exit(0 if all(OKS) else 1)
