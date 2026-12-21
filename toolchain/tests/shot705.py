"""shot705.py OUTDIR: the pictures for v705 (the Issues list: the line you act on stays open), on v704 (as published) and on v705, 1440 x 900.
   The same steps on both builds: a project with twelve Value Assets that have no component; the line of Asset 05, in mid-panel; its buttons.
   Black theme (his) and white; one picture in Japanese."""
import sys, json, re, os; sys.path.insert(0, '/home/claude/tests')
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
import seats
src = open('/home/claude/tests/t_k705.py').read(); sys.argv = sys.argv[:1]
exec(src[:src.index("STATE = ")])            # the head of the test: the harness, mk, long_model
A5 = r'Asset 05\) (has no components|is decomposed but)'
def run(p, ver, themes):
    seats.NAV = '/home/claude/site/index_v%s.html' % ver; R = Room(p); pg = R.seat('trainer', owner=True, uid='u_owner', w=1440, h=900)
    def load(m, theme, lang='en'):
        pg.evaluate("([m,t,l])=>{const o=JSON.parse(localStorage.getItem('usm-work')||'{}'); localStorage.setItem('usm-work',JSON.stringify(Object.assign(o,m))); localStorage.removeItem('usm-work-ex'); localStorage.setItem('usm-chk-open','0'); localStorage.setItem('usm-iss','1'); localStorage.setItem('usm-bd-ltab','issues'); localStorage.setItem('usm-bd-left','open'); localStorage.setItem('usm-pae-explorer-theme',t); localStorage.setItem('usm-lang',l)}", [m, theme, lang])
        R.reload(pg); work(pg); pg.wait_for_timeout(500)
        if not pg.query_selector('#bdsvg'): work(pg)
    put = lambda rx, y: (pg.evaluate("([rx,y])=>{const il=document.getElementById('bdissl'), sc=il.closest('aside, .bd-fspal')||il, b=[...il.querySelectorAll('.bd-issl')].find(e=>new RegExp(rx).test(e.textContent)); if(b) sc.scrollTop+=b.getBoundingClientRect().top-sc.getBoundingClientRect().top-y}", [rx, y]), pg.wait_for_timeout(250))
    line = lambda rx: (pg.evaluate("(rx)=>{const e=[...document.querySelectorAll('.bd-issl')].find(e=>new RegExp(rx).test(e.textContent)); if(e) e.click()}", rx), pg.wait_for_timeout(700))
    def press(sel):
        if not pg.query_selector(sel): return False
        pg.evaluate("(s)=>document.querySelector(s).click()", sel); pg.wait_for_timeout(900); return True
    for theme in themes:
        T = lambda n: f'{OUT}/{n}_v{ver}_{"white" if theme == "light" else "black"}.png'
        load(long_model(), theme); put(A5, 330); line(A5); pg.mouse.move(700, 880); pg.wait_for_timeout(300); pg.screenshot(path=T('1_the_line_of_the_asset_is_open_three_buttons'))
        press('[data-bd-issdo="cmp|34|VC"]'); pg.mouse.move(700, 880); pg.wait_for_timeout(1700); pg.screenshot(path=T('2_after_add_value_code'))
        if ver == '705':
            a = press('[data-bd-issdo="cmp|34|VD"]'); b = press('[data-bd-issdo="cmp|34|VH"]'); pg.mouse.move(700, 880); pg.wait_for_timeout(1700); pg.screenshot(path=T('3_after_the_three_components_the_other_line_of_the_asset_is_open'))
            c = press('[data-bd-issdo^="ctldown|34|"]'); pg.mouse.move(700, 880); pg.wait_for_timeout(1700); pg.screenshot(path=T('4_after_move_the_control_to_the_components_the_asset_is_done')); print(ver, theme, 'buttons pressed with no click on a line:', a, b, c)
            if theme == 'dark':
                load(long_model(), theme, 'ja'); put('Asset 05', 330); line('Asset 05'); press('[data-bd-issdo="cmp|34|VC"]'); pg.mouse.move(700, 880); pg.wait_for_timeout(1700); pg.screenshot(path=T('5_japanese_after_the_first_button')); pg.evaluate("localStorage.setItem('usm-lang','en')")
    print(ver, 'done · page errors', pg.errs[:3]); R.close()
with sync_playwright() as p:
    run(p, '704', ('dark', 'light')); run(p, '705', ('dark', 'light'))
