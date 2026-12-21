"""audit698_report.py FILE.json [FILE2.json ...]: reads the scans of audit698.py / audit698_roles.py and prints the findings grouped.
 - lettering that cannot be read (contrast under 1.6) and that is hard to read (1.6 to 3), by element kind, with the views
 - lettering cut by its box
 - saturated colours that are not one of the four official colours (or the green of the tick)
 - controls and headings that read the same in Japanese mode as in English (English left in the Japanese)"""
import sys, json, re, collections
PAL = {'#FFC000':'gold', '#C00000':'red', '#0000FF':'blue', '#FF9900':'orange', '#1E9E4A':'tick green (white)', '#4CC26B':'tick green (black)'}
low = collections.defaultdict(lambda: {'r':9,'views':set(),'n':0,'t':[],'fs':0})
clip = collections.defaultdict(lambda: {'views':set(),'n':0,'t':[],'w':0,'full':0,'ell':False})
col = collections.defaultdict(lambda: {'n':0,'views':set(),'ex':''})
en_ctl = collections.defaultdict(set); ja_ctl = collections.defaultdict(set)
hs = {}; imgs = set(); views = set(); skipped = 0
for f in sys.argv[1:]:
    d = json.load(open(f)); res = d['res']
    for v, per in res.items():
        views.add(v)
        for key, r in per.items():
            th, lang = key.split('/')
            for k, o in r['low'].items():
                kk = (th, k); x = low[kk]; x['r'] = min(x['r'], o['r']); x['views'].add(v); x['n'] += o['n']; x['fs'] = o['fs']
                for t in o['t']:
                    if t not in x['t'] and len(x['t']) < 4: x['t'].append(t)
            for k, o in r['clip'].items():
                x = clip[k]; x['views'].add(v); x['n'] += o['n']; x['ell'] = o['ell']
                if not x['full'] or o['w'] / max(1, o['full']) < x['w'] / max(1, x['full']): x['w'], x['full'] = o['w'], o['full']
                for t in o['t']:
                    if t not in x['t'] and len(x['t']) < 5: x['t'].append(t)
            for k, o in r['col'].items():
                x = col[(th, k)]; x['n'] += o['n']; x['views'].add(v); x['ex'] = x['ex'] or o['ex']
            (en_ctl if lang == 'en' else ja_ctl)[v] |= set(r['ctl'])
            if r['hscroll'] > 2: hs[(v, key)] = r['hscroll']
            for i in r['img']: imgs.add(i)
            skipped += r.get('svgSkipped', 0)
print('views scanned:', len(views))
print('\n===== CANNOT BE READ (contrast under 1.6) =====')
for (th, k), x in sorted(low.items(), key=lambda kv: kv[1]['r']):
    if x['r'] < 1.6: print(f"[{th}] {x['r']:.2f}  {k}  | {x['fs']}px | n={x['n']} | {x['t'][:3]} | views: {sorted(x['views'])[:4]}{' …' if len(x['views'])>4 else ''}")
print('\n===== HARD TO READ (1.6 to 3) =====')
for (th, k), x in sorted(low.items(), key=lambda kv: kv[1]['r']):
    if 1.6 <= x['r'] < 3: print(f"[{th}] {x['r']:.2f}  {k}  | {x['fs']}px | n={x['n']} | {x['t'][:3]} | views: {len(x['views'])} e.g. {sorted(x['views'])[:2]}")
print('\n===== LETTERING CUT BY ITS BOX =====')
for k, x in sorted(clip.items(), key=lambda kv: kv[1]['w'] / max(1, kv[1]['full'])):
    print(f"{x['w']}/{x['full']}px {'…' if x['ell'] else 'cut'}  {k} | n={x['n']} | {x['t'][:4]} | views: {len(x['views'])} e.g. {sorted(x['views'])[:2]}")
print('\n===== COLOURS OUTSIDE THE FOUR (saturated; greys left out) =====')
agg = collections.defaultdict(lambda: {'n':0,'kinds':set(),'themes':set(),'views':set(),'ex':''})
for (th, k), x in col.items():
    kind, hx = k.split(' ')[0], k.split(' ')[1]; alpha = k.split(' ')[2] if len(k.split(' ')) > 2 else ''
    if hx in PAL and not alpha: continue
    a = agg[hx + (' ' + alpha if alpha else '')]; a['n'] += x['n']; a['kinds'].add(kind); a['themes'].add(th); a['views'] |= x['views']; a['ex'] = a['ex'] or x['ex']
for k, a in sorted(agg.items(), key=lambda kv: -kv[1]['n']):
    base = k.split(' ')[0]; note = (' = ' + PAL[base] + ' made lighter (see-through)') if base in PAL else ''
    print(f"{k}{note} | n={a['n']} | {sorted(a['kinds'])} | {sorted(a['themes'])} | views {len(a['views'])} e.g. {sorted(a['views'])[:2]} | {a['ex'][:110]}")
print('\n===== CONTROLS AND HEADINGS THAT STAY IN ENGLISH IN JAPANESE MODE =====')
same = collections.defaultdict(set)
for v in views:
    for s in ja_ctl[v] & en_ctl[v]:
        if re.search(r'[A-Za-z]{3,}', s) and re.search(r'[a-z]{3,}', s) and not re.fullmatch(r'[A-Z0-9 .·:&()/\-–—#*+%,]+', s): same[s].add(v)
for s, vs in sorted(same.items(), key=lambda kv: (-len(kv[1]), kv[0])): print(f"{len(vs):3d} views | {s[:110]} | e.g. {sorted(vs)[:2]}")
print('\n===== OTHER =====')
print('page wider than the window:', {k: v for k, v in list(hs.items())[:12]}, '| count', len(hs))
print('pictures that did not load:', sorted(imgs)[:10])
print('SVG texts not judged (outside the window):', skipped)
