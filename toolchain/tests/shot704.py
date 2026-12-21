"""shot704.py OUTDIR: the pictures of v704 (the results page of the Graph) at 1440 x 900, white and black, and one in Japanese.
   usage: [NAV_HTML=/path/page.html] python3 shot704.py OUTDIR [WORD]"""
import sys, json, re, os; sys.path.insert(0, '/home/claude/tests')
OUT = sys.argv[1]; W = sys.argv[2] if len(sys.argv) > 2 else 'encryption'; sys.argv = sys.argv[:1]; os.makedirs(OUT, exist_ok=True)
from seats import *
with sync_playwright() as p:
    for theme in ('light', 'dark'):
        R = Room(p); pg = R.seat('trainer', owner=True, uid='u_owner', w=1440, h=900)
        pg.evaluate("(t)=>{localStorage.setItem('usm-pae-explorer-theme',t)}", theme); R.reload(pg)
        T = lambda n: f'{OUT}/{n}_{"white" if theme == "light" else "black"}.png'
        pg.evaluate("document.getElementById('m-graph').click()"); pg.wait_for_timeout(1500)
        pg.click('#q'); pg.fill('#q', ''); pg.keyboard.type(W, delay=15); pg.wait_for_timeout(700); pg.mouse.move(900, 600)
        pg.screenshot(path=T('g1_graph_search_box_first_line_everything_that_contains'))
        pg.keyboard.press('Enter'); pg.wait_for_timeout(1400); pg.mouse.move(1380, 500); pg.screenshot(path=T('g2_graph_results_page_top'))
        y = pg.evaluate("(()=>{const d=document.getElementById('detail'), v=d.querySelector('.gfr .gf-via'); if(!v){ const m=d.querySelector('#gfp [data-gfmore]'); if(m) m.click(); } return 0})()"); pg.wait_for_timeout(600)
        pg.evaluate("(()=>{const d=document.getElementById('detail'), v=d.querySelector('.gfr .gf-via'); if(v){ const r=v.closest('.gfr'); d.scrollTop += r.getBoundingClientRect().top - 330 } })()"); pg.wait_for_timeout(500); pg.screenshot(path=T('g3_graph_results_rows_with_the_line_that_says_where_the_word_is'))
        pg.evaluate("(()=>{const d=document.getElementById('detail'), g=d.querySelector('.ggs'); d.scrollTop += g.getBoundingClientRect().top - 150 })()"); pg.wait_for_timeout(500); pg.screenshot(path=T('g4_graph_results_what_the_PAEs_touch'))
        pg.evaluate("document.getElementById('detail').scrollTop = 0"); pg.wait_for_timeout(300)
        pg.evaluate("document.querySelector('#detail [data-vpost=\"gfind\"]').click()"); pg.wait_for_timeout(450); pg.screenshot(path=T('g5_graph_results_post_menu'))
        pg.keyboard.press('Escape'); pg.evaluate("(()=>{const m=document.getElementById('vpmenu'); if(m&&!m.hidden) document.body.click()})()"); pg.wait_for_timeout(300)
        pg.evaluate("document.querySelector('#detail .gfr').click()"); pg.wait_for_timeout(1300); pg.mouse.move(1380, 500); pg.screenshot(path=T('g6_a_row_opens_its_node_the_trail_holds_the_page'))
        if theme == 'dark':
            pg.evaluate("document.getElementById('gback').click()"); pg.wait_for_timeout(900)
            pg.evaluate("document.getElementById('langbtn').click()"); pg.wait_for_timeout(2400); pg.evaluate("document.getElementById('m-graph').click()"); pg.wait_for_timeout(1200)
            pg.click('#q'); pg.fill('#q', ''); pg.keyboard.type(W, delay=15); pg.wait_for_timeout(600); pg.keyboard.press('Enter'); pg.wait_for_timeout(1500); pg.mouse.move(1380, 500)
            pg.screenshot(path=f'{OUT}/g7_graph_results_page_japanese_black.png')
        print(theme, 'done · page errors', pg.errs[:3]); R.close()
