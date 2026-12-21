"""probe_ja_list.py PAGE OUT.png: the list of Expressions in Japanese after a search of an English word: are the titles whole in Japanese?"""
import sys, json; sys.path.insert(0, '/home/claude/tests')
import seats
from seats import *
seats.NAV = sys.argv[1]
with sync_playwright() as p:
    R = Room(p); pg = R.seat('trainer', owner=True, uid='u_owner', w=1440, h=900)
    build = pg.evaluate("(document.documentElement.innerHTML.match(/build (v\\d+)/)||[])[1]")
    pg.evaluate("document.getElementById('langbtn').click()"); pg.wait_for_timeout(2400)
    pg.evaluate("document.getElementById('m-chains').click()"); pg.wait_for_timeout(900)
    pg.click('#q'); pg.fill('#q', ''); pg.keyboard.type('encryption', delay=10); pg.keyboard.press('Enter'); pg.wait_for_timeout(1500)
    rows = pg.evaluate("[...document.querySelectorAll('#list .row[data-p] .tx')].slice(0,12).map(e=>({t:e.innerText.replace(/\\s+/g,' ').trim(), mark:!!e.querySelector('mark')}))")
    J = __import__('re').compile(r'[぀-ヿ㐀-鿿]'); E = __import__('re').compile(r'[A-Za-z]{4,}')
    mixed = [r for r in rows if r['mark'] and J.search(r['t']) and E.search(r['t'])]; eng = [r for r in rows if r['mark'] and not J.search(r['t'])]
    print(build, '· first 12 rows of the list:', len(rows), '· with a marked word:', sum(r['mark'] for r in rows), '· of them partly Japanese partly English:', len(mixed), '· wholly English:', len(eng))
    for r in rows[:6]: print('   ', ('[mark] ' if r['mark'] else '       ') + r['t'][:110])
    pg.screenshot(path=sys.argv[2]); R.close()
