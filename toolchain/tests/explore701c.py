"""explore701c.py: what the browser holds for a Build example and for an example project (to seed the Manual pictures of the Judge board and of Day 4)."""
import sys, os, json; sys.path.insert(0, '/home/claude/tests')
from win_lib import *
with sync_playwright() as p:
    R = Room(p); tr = R.seat('trainer', owner=True, uid='u_owner', w=1440, h=1000)
    tr.evaluate("document.getElementById('m-build').click()"); tr.wait_for_timeout(1200)
    if tr.query_selector('[data-bd-act="ex-pick"]'): tr.evaluate("document.querySelector('[data-bd-act=\"ex-pick\"]').click()"); tr.wait_for_timeout(500)
    ids = tr.evaluate("[...document.querySelectorAll('#bd-ex option')].map(o=>[o.value,o.textContent.trim().slice(0,50)]).filter(x=>x[0])"); print(len(ids), ids[:6])
    tr.select_option('#bd-ex', ids[0][0]); tr.wait_for_timeout(1300)
    m = tr.evaluate("JSON.parse(localStorage.getItem('usm-build')||'null')"); print('usm-build keys', list(m.keys()) if m else None, 'nodes', len(m['nodes']) if m else 0, 'pill', tr.evaluate("(document.querySelector('.bd-chkpill')||{}).textContent"))
    json.dump(m, open('/home/claude/tests/snap_build_example.json', 'w'), ensure_ascii=False)
    tr.evaluate("document.getElementById('m-work').click()"); tr.wait_for_timeout(700); tr.evaluate("document.querySelector('[data-wb-act=\"project\"]')?.click()"); tr.wait_for_timeout(1300)
    tr.select_option('[data-wkx="pick"]', 'bank|3'); tr.wait_for_timeout(2200)
    keys = tr.evaluate("Object.keys(localStorage).filter(k=>/^usm-(work|bia)/.test(k)).map(k=>[k,(localStorage.getItem(k)||'').length])"); print(keys)
    w = tr.evaluate("JSON.parse(localStorage.getItem('usm-work')||'null')"); print('usm-work keys', list(w.keys()) if w else None, 'nodes', len(w['nodes']) if w else 0)
    meta = tr.evaluate("JSON.parse(localStorage.getItem('usm-work-meta')||'null')"); print('meta keys', list(meta.keys()) if meta else None, 'notes keys', list((meta or {}).get('notes', {}).keys())[:12])
    json.dump({'work': w, 'meta': meta}, open('/home/claude/tests/snap_bank3.json', 'w'), ensure_ascii=False)
    print('store keys', sorted(set(k.split('/')[0] for k in R.store))); print([k for k in R.store if k.startswith('work/')][:4])
    R.close()
