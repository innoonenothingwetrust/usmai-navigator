"""probe_member_look710.py (7 Dec 2026, 15:38, Jacques: "Does this impact the registration notes for the members which are going on
   as we speak?"): what a NEW member machine SEES while it joins, on one build: every piece of text of the top bar and of the Team window,
   with its colour, on the white background (what a new machine gets, whatever the Mac's own setting) and on the black one (chosen in the page), in English and in Japanese, at three
   moments: before a name, after the name, after the colour. And a picture of the top bar and of the Team window at each moment.
   Run on v704 and on v710, then compare with --compare: v705 to v710 changed colours on black, so the question is whether any piece the
   member sees while joining changed.
   usage: python3 probe_member_look710.py PAGE.html OUTDIR        (one build)
          python3 probe_member_look710.py --compare DIR_A DIR_B   (two builds)"""
import sys, json, re, os; sys.path.insert(0, '/home/claude/tests')
if sys.argv[1] == '--compare':
    from PIL import Image, ImageChops
    A, B = sys.argv[2], sys.argv[3]; ja, jb = json.load(open(A + '/pieces.json')), json.load(open(B + '/pieces.json'))
    bad = 0; tot = 0
    print('builds:', ja['_ver'], 'and', jb['_ver'])
    for k in sorted(k for k in ja if not k.startswith('_')):
        a, b = ja[k], jb.get(k)
        strip = lambda L: [x for x in L if x[0] not in (ja['_ver'], jb['_ver'])]          # the version beside the title is the one piece that must differ
        a2, b2 = strip(a), strip(b or []); tot += len(a2)
        nv = (len(a) - len(a2), len(b or []) - len(b2))
        if a2 == b2: print('SAME  %-34s %3d pieces of text, each with the same colour, size and weight (and the version: %s)' % (k, len(a2), 'one piece' if nv == (1, 1) else str(nv) if 'bar' in k else 'not in this part'))
        else:
            bad += 1; d = [(x, y) for x, y in zip(a2, b2) if x != y][:6]; print('DIFF  %-34s %d / %d pieces; first differences: %s' % (k, len(a2), len(b2), d))
    pd = 0; pn = 0
    for f in sorted(os.listdir(A)):
        if not f.endswith('.png'): continue
        ia, ib = Image.open(A + '/' + f).convert('RGB'), Image.open(B + '/' + f).convert('RGB'); pn += 1
        if ia.size != ib.size: pd += 1; print('PICTURE DIFF  %-40s sizes %s %s' % (f, ia.size, ib.size)); continue
        bb = ImageChops.difference(ia, ib).getbbox()
        if bb is None: print('PICTURE SAME  %-40s %dx%d, every pixel' % (f, ia.size[0], ia.size[1]))
        else:
            vb = ja['_verbox'].get(f[:-4]); inside = bool(vb) and bb[0] >= vb[0] - 2 and bb[1] >= vb[1] - 2 and bb[2] <= vb[2] + 2 and bb[3] <= vb[3] + 2
            if inside: print('PICTURE SAME  %-40s but for the version number (the differing pixels are inside its box %s)' % (f, [round(x) for x in vb]))
            else: pd += 1; print('PICTURE DIFF  %-40s differing area %s; box of the version %s' % (f, bb, vb))
    print('%d parts compared (%d pieces of text), %d differ; %d pictures compared, %d differ' % (len([k for k in ja if not k.startswith("_")]), tot, bad, pn, pd))
    print('exit', 0 if not bad and not pd else 1); sys.exit(0 if not bad and not pd else 1)
import seats
from seats import *
PAGE, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True); seats.NAV = PAGE
PIECES = r"""(sel)=>{const root=document.querySelector(sel); if(!root) return null; const out=[]; const w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT);
  while(w.nextNode()){const n=w.currentNode, t=(n.nodeValue||'').replace(/\s+/g,' ').trim(); if(!t) continue; const e=n.parentElement, cs=getComputedStyle(e), r=e.getBoundingClientRect();
    if(cs.visibility==='hidden'||cs.display==='none'||!r.width||!r.height) continue;
    let b=e, bg='transparent'; while(b){const c=getComputedStyle(b).backgroundColor; if(c&&c!=='rgba(0, 0, 0, 0)'&&c!=='transparent'){bg=c;break} b=b.parentElement}
    out.push([t.replace(/today \d\d:\d\d/g,'today HH:MM'), cs.color, bg, cs.fontSize, cs.fontWeight])}
  [...root.querySelectorAll('input,select')].forEach(i=>{const cs=getComputedStyle(i); out.push(['<'+i.tagName.toLowerCase()+'> '+(i.placeholder||'')+' = '+(i.tagName==='SELECT'?[...i.options].map(o=>o.textContent.trim()).join('/'):''), cs.color, cs.backgroundColor, cs.fontSize, cs.borderTopColor])});
  return out}"""
def pop(pg):
    if not pg.evaluate("!!document.getElementById('tmpop')"): pg.evaluate("document.getElementById('tmhud').click()"); pg.wait_for_timeout(700)
def unpop(pg): pg.evaluate("document.querySelector('[data-tmpop-x]')?.click()"); pg.wait_for_timeout(300)
out = {'_verbox': {}}
def take(pg, key):
    pg.wait_for_timeout(500); pg.mouse.move(5, 880)
    pg.evaluate("document.querySelectorAll('#tmpop input').forEach(i=>i.blur())"); pg.wait_for_timeout(250)
    out[key + ' · top bar'] = pg.evaluate(PIECES, '.top'); out[key + ' · Team window'] = pg.evaluate(PIECES, '#tmpop')
    k2 = re.sub(r'[^a-z0-9]+', '_', key.lower()).strip('_')
    tb = pg.query_selector('.top'); tb.screenshot(path='%s/%s_top_bar.png' % (OUT, k2))
    vb = pg.evaluate("(()=>{const t=document.querySelector('.top').getBoundingClientRect(), v=document.getElementById('usm-ver').getBoundingClientRect(); return [v.left-t.left, v.top-t.top, v.right-t.left, v.bottom-t.top]})()"); out['_verbox'][k2 + '_top_bar'] = vb
    tp = pg.query_selector('#tmpop')
    if tp: tp.screenshot(path='%s/%s_team_window.png' % (OUT, k2))
with sync_playwright() as p:
    for scheme in ('light', 'dark'):
        for lang in ('en', 'ja'):
            R = Room(p)
            tr = R.seat('trainer', owner=True, uid='u_owner')
            a = R.seat('A', uid='u_t1', who='Ben')
            pop(a); a.select_option('#wb-team', 'T1'); a.wait_for_timeout(900); R.sync(); R.sync(); unpop(a)
            pop(tr); tr.evaluate("document.querySelectorAll('#tmpop .tm-roster details.tm-grp').forEach(d=>d.open=true)"); tr.wait_for_timeout(300)
            tr.select_option('[data-tm-acct=\"u_t1\"]', 'T1'); tr.wait_for_timeout(700); R.sync(); R.sync(); unpop(tr)
            cx = R.b.new_context(viewport={'width': 1440, 'height': 900}, color_scheme=scheme)           # the Mac's own setting: light or dark; no theme chosen in the page
            b = R.seat('B', uid='u_t1', who='', cx=cx); R.sync(); R.sync(); b.wait_for_timeout(1000)
            sysdark = b.evaluate("[matchMedia('(prefers-color-scheme: dark)').matches, document.documentElement.getAttribute('data-theme'), getComputedStyle(document.body).backgroundColor]")
            print('   as it opens, before any choice in the page: the machine is set to dark:', sysdark[0], '| the page:', sysdark[1], sysdark[2], flush=True)
            if scheme == 'dark' or lang == 'ja':          # the black background is a choice made IN the page (kept in the browser); so is Japanese
                b.evaluate("([t,l])=>{localStorage.setItem('usm-pae-explorer-theme',t); localStorage.setItem('usm-lang',l)}", [scheme, lang]); R.reload(b); b.wait_for_timeout(1500)
            out['_ver'] = b.evaluate("document.getElementById('usm-ver').textContent")
            bg = b.evaluate("getComputedStyle(document.body).backgroundColor"); th = b.evaluate("document.documentElement.getAttribute('data-theme')")
            key = ('white' if scheme == 'light' else 'black') + ' ' + lang
            print(out['_ver'], key, '| page background', bg, '| data-theme', th, '| Team window open by itself:', b.evaluate("!!document.getElementById('tmpop')"), flush=True)
            pop(b); take(b, key + ' 1 before a name')
            b.evaluate("(()=>{const i=[...document.querySelectorAll('#tmpop input')].find(i=>i.type!=='hidden'&&!i.disabled&&i.id!=='tm-find'); i.focus(); i.value='Mika'; i.dispatchEvent(new Event('input',{bubbles:true})); i.dispatchEvent(new Event('change',{bubbles:true})); i.blur(); return i.placeholder})()"); b.wait_for_timeout(800); R.sync()
            pop(b); take(b, key + ' 2 after the name')
            nb = b.evaluate("(()=>{const q=[...document.querySelectorAll('#tmpop [data-tm-col], #tmpop button')].filter(e=>/^(gold|ゴールド)$/i.test(e.textContent.trim())); if(q[0]){q[0].click(); return q.length} return 0})()"); b.wait_for_timeout(700); R.sync()
            pop(b); take(b, key + ' 3 after the colour'); unpop(b)
            print('   colour button found:', nb, '| Team button:', b.evaluate("document.getElementById('tmhud').innerText.replace(/\\s+/g,' ').trim()"), '| page errors:', [e for s in R.seats for e in s.errs][:2], flush=True)
            R.close()
json.dump(out, open(OUT + '/pieces.json', 'w'), ensure_ascii=False, indent=0)
print('written', OUT, len([k for k in out if not k.startswith('_')]), 'parts')
