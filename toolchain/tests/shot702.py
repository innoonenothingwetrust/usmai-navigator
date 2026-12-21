"""shot702.py OUTDIR: the pictures of v702 at 1440 x 900, white and black: the list of a search in Expressions with its Post line and the menu;
   the Threat Registry refined by a word: the line 'Refined to N' with 'See the list' and 'Post to Workbench', the list under the map; the notebook after posting.
   usage: [NAV_HTML=/path/page.html] python3 shot702.py OUTDIR [WORD]"""
import sys,json,re,os; sys.path.insert(0,'/home/claude/tests')
OUT=sys.argv[1]; W=sys.argv[2] if len(sys.argv)>2 else 'encryption'; sys.argv=sys.argv[:1]; os.makedirs(OUT,exist_ok=True)
from seats import *
with sync_playwright() as p:
    for theme in ('light','dark'):
        R=Room(p); pg=R.seat('trainer',owner=True,uid='u_owner',w=1440,h=900)
        pg.evaluate("(t)=>{localStorage.setItem('usm-pae-explorer-theme',t)}",theme); R.reload(pg)
        T=lambda n: f'{OUT}/{n}_{"white" if theme=="light" else "black"}.png'
        untoast=lambda: pg.evaluate("document.querySelectorAll('.vp-toast,.wb-toast').forEach(e=>e.remove())")
        pg.evaluate("document.getElementById('m-chains').click()"); pg.wait_for_timeout(700)
        pg.click('#q'); pg.fill('#q',''); pg.keyboard.type(W,delay=15); pg.wait_for_timeout(400); pg.keyboard.press('Enter'); pg.wait_for_timeout(1000)
        pg.mouse.move(700,500); pg.screenshot(path=T('1_expressions_search_list_with_post'))
        pg.click('#plact [data-vpost]'); pg.wait_for_timeout(400); pg.screenshot(path=T('2_expressions_post_menu'))
        pg.click('#vpmenu [data-vp="new"]'); pg.wait_for_timeout(600); pg.screenshot(path=T('3_expressions_posted')); untoast()
        pg.evaluate("document.getElementById('m-threats').click()"); pg.wait_for_timeout(800)
        pg.click('#q'); pg.fill('#q',''); pg.keyboard.type(W,delay=15); pg.wait_for_timeout(400); pg.keyboard.press('Enter'); pg.wait_for_timeout(1100)
        pg.mouse.move(700,300); pg.screenshot(path=T('4_threat_registry_refined'))
        pg.click('#detail [data-tqlist]'); pg.wait_for_timeout(700); pg.mouse.move(900,860); pg.screenshot(path=T('5_threat_registry_list_under_the_map'))
        pg.evaluate("document.getElementById('detail').scrollTop=0"); pg.wait_for_timeout(400)
        pg.click('#detail .tqsel [data-vpost]'); pg.wait_for_timeout(400); pg.screenshot(path=T('6_threat_registry_post_menu'))
        pg.evaluate("(()=>{const b=[...document.querySelectorAll('#vpmenu [data-vp]')].find(x=>x.dataset.vp!=='new'); (b||document.querySelector('#vpmenu [data-vp]')).click()})()"); pg.wait_for_timeout(600); untoast()
        pg.evaluate("document.getElementById('m-work').click()"); pg.wait_for_timeout(1200); pg.mouse.move(700,860)
        pg.screenshot(path=T('7_workbench_notebook_with_the_two_lists'))
        print(theme,'done · page errors',pg.errs[:3]); R.close()
