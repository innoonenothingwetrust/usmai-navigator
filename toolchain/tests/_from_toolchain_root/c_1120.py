"""c_1120.py (20 Nov 2026, v656): 55_tmhud (the Team button, the Team popover of a team machine with "What color are you?" answered Red, the red frame) and 111_members (the trainer's popover: Accounts and Members).
usage: c_1120.py [names]   (NAV_LANG=ja for the Japanese pictures)"""
import sys
ONLY=sys.argv[1:]; sys.argv=sys.argv[:1]+['__none__']
import c_1109 as C
from base import *
def want(n): return not ONLY or n in ONLY
SEED="""(()=>{const S=window.__S; const t='2026-11-20T09:%s:00.000Z';
 S['wb/_names']={T1:'Team One',T2:'Team Two',T3:'Team Three',_acct:{u_t1:'T1',u_t2:'T2'},_col:{k3mm:'ta'},_tat:{k3mm:'T2'}};
 S['lead/T2']={team:'T2',dev:'a7qd',who:'Aiko',since:t.replace('%s','05')};
 [['a7qd','Aiko','gold'],['r2xk','Kenji','red'],['b4tn','Ren','blue'],['o6vz','Yui','orange'],['k3mm','Sato','']].forEach(([d,w,c],i)=>{S['seat/T2__'+d]={team:'T2',dev:d,who:w,uid:'u_t2',col:c,at:t.replace('%s','1'+i)}});
 S['seat/acct__u_t1']={kind:'acct',uid:'u_t1',team:'T1',dev:'h1aa',at:t.replace('%s','02')}; S['seat/acct__u_t2']={kind:'acct',uid:'u_t2',team:'T2',dev:'a7qd',at:t.replace('%s','04')}; S['seat/acct__u_t3']={kind:'acct',uid:'u_t3',team:'',dev:'z0zz',at:t.replace('%s','31')};
})()"""
with sync_playwright() as p:
    if want('55_tmhud'):
        b,pg,errs=C.fresh(p, pre="(()=>{try{localStorage.setItem('usm-build-team','T3');localStorage.setItem('usm-col','red');localStorage.setItem('usm-me','Kenji')}catch(e){}})()")
        pg.evaluate("localStorage.setItem('usm-build-team','T3'); localStorage.setItem('usm-col','red'); localStorage.setItem('usm-me','Kenji')"); C.reload(pg)
        pg.click('#m-work'); pg.wait_for_timeout(1200); pg.click('#tmhud'); pg.wait_for_timeout(700)
        print('hud', pg.text_content('#tmhud'), '| col', pg.evaluate("document.documentElement.getAttribute('data-col')"))
        shot(pg,'v2/55_tmhud.png',[
          dict(loc='#tmhud', n=1, t='The Team button, with the status: Team 3 · lead · shared ✓', pos=[610,150], w=300, wrap=True),
          dict(loc='#tmpop', n=2, t='The Team popover: 1 · Our team · 2 · Team name · 3 · Our industry', pos=[640,560], w=300, wrap=True),
          dict(loc='.tm-colq', n=3, t='What color are you? Gold, Red, Blue or Orange, and your name', pos=[640,300], w=300, wrap=True),
          dict(box=[0,300,8,200], n=4, t='The frame in your colour, all round the page', pos=[40,380], w=260, wrap=True),
        ], clip=[0,0,1440,860])
        b.close(); print('55 errs', errs)
    if want('111_members'):
        b=p.chromium.launch(); pg=b.new_page(viewport={'width':1440,'height':1180}, device_scale_factor=1.5)
        pg.add_init_script(MOCK); pg.add_init_script(SEED); pg.add_init_script(C.OWNER); pg.add_init_script(path=os.path.join(HERE,'ann.js'))
        pg.route("**fonts.g**", lambda r: r.abort()); errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto('file://'+NAV, wait_until='commit', timeout=60000); pg.wait_for_timeout(3500); pg.evaluate("try{localStorage.clear()}catch(e){}"); C.reload(pg)
        pg.click('#m-work'); pg.wait_for_timeout(1200); pg.click('#tmhud'); pg.wait_for_timeout(900)
        pg.evaluate("document.querySelector('#tmpop details.tm-accts').open=true; document.querySelector('#tmpop details.tm-colsd').open=true; document.getElementById('tmpop').style.maxHeight='none'"); pg.wait_for_timeout(400)
        print('hud', pg.text_content('#tmhud'), '| rows', pg.evaluate("[document.querySelectorAll('[data-tm-acct]').length, document.querySelectorAll('[data-tm-mcol]').length]"))
        pb=box(pg,'#tmpop'); px=pb[0]-330
        shot(pg,'v2/111_members.png',[
          dict(loc='#tmhud', n=1, t='The Team button on the trainer’s page', pos=[px,40], w=280, wrap=True),
          dict(loc='#tmpop details.tm-accts', n=2, t='Accounts: each team account, its mark and the time it opened; choose its team', pos=[px,420], w=300, wrap=True),
          dict(loc='#tmpop details.tm-colsd', n=3, t='Members: every machine by team, with colour, name and lead; set a colour or TA', pos=[px,600], w=300, wrap=True),
        ], clip=[0,0,1440,1180])
        b.close(); print('111 errs', errs)
