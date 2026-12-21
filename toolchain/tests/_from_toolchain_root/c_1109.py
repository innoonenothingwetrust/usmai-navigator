"""Captures for the 9 Nov 2026 Manual batch (v346–v447). usage: c_1109.py [figure names]"""
import sys, json, traceback
from base import *
ONLY=sys.argv[1:]
def want(n): return not ONLY or n in ONLY
OWNER="(()=>{const d=window.claude;window.claude={use:k=>k==='user'?Promise.resolve({isOwner:()=>true}):d.use(k)}})()"
MODEL = {"nodes":[{"id":1,"t":"DS","label":"Wallet platform","x":560,"y":90},{"id":2,"t":"VPr","label":"Transactions","x":330,"y":250},{"id":3,"t":"VPr","label":"Onboarding","x":800,"y":250},
  {"id":4,"t":"VPr.1","label":"Move digital asset","x":200,"y":420},{"id":5,"t":"VPr.1","label":"Receive digital asset","x":460,"y":420},{"id":6,"t":"VPr.1","label":"Customer profile","x":800,"y":430},
  {"id":7,"t":"VA","label":"Wallet ledger","x":330,"y":590},{"id":8,"t":"VA","label":"Customer database","x":800,"y":600},{"id":9,"t":"VPe","label":"Operations team","x":1040,"y":250},{"id":10,"t":"VPe","label":"Database administrator","x":1040,"y":600},{"id":11,"t":"TV","label":"Card-fraud ring","x":1040,"y":90}],
 "edges":[{"id":20,"f":1,"t":2,"n":"⊂"},{"id":21,"f":1,"t":3,"n":"⊂"},{"id":22,"f":2,"t":4,"n":"⊃"},{"id":23,"f":2,"t":5,"n":"⊃"},{"id":24,"f":3,"t":6,"n":"⊃"},{"id":25,"f":7,"t":4,"n":"1.1"},{"id":26,"f":7,"t":5,"n":"1.1"},{"id":27,"f":8,"t":6,"n":"1.1"},{"id":28,"f":9,"t":2,"n":"1.2"},{"id":29,"f":9,"t":3,"n":"1.2"},{"id":30,"f":10,"t":8,"n":"1.3"}],"seq":40,"title":"","frozen":False,"vb":None}
def seed_model(pg, key, extra=None):
    m=json.loads(json.dumps(MODEL)); m.update(extra or {})
    pg.evaluate("([k,m])=>{const o=JSON.parse(localStorage.getItem(k)||'{}');localStorage.setItem(k,JSON.stringify(Object.assign(o,m)))}", [key, m])
def fresh(p, owner=False, pre=None, w=1440, h=860):
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':w,'height':h}, device_scale_factor=1.5)
    if pre: pg.add_init_script(pre)
    pg.add_init_script(MOCK)
    if owner: pg.add_init_script(OWNER)
    pg.add_init_script(path=os.path.join(HERE,'ann.js'))
    pg.route("**fonts.g**", lambda r: r.abort()); errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto('file://'+NAV, wait_until='commit', timeout=60000); pg.wait_for_timeout(3500)
    pg.evaluate("try{localStorage.clear()}catch(e){}")
    return b,pg,errs
def reload(pg): pg.reload(wait_until='commit'); pg.wait_for_timeout(3500)
def side_top(pg): pg.evaluate("const s=document.querySelector('#bd-grid .bd-side'); if(s) s.scrollTop=0")
def open_build_model(pg):
    seed_model(pg,'usm-build'); pg.evaluate("localStorage.setItem('usm-chk-open','0'); localStorage.setItem('usm-pae-explorer-bctx','fintech')"); reload(pg); pg.click('#m-build'); pg.wait_for_timeout(900)
def open_project(pg, extra=None):
    pg.click('#m-work'); pg.wait_for_timeout(500); pg.evaluate("document.querySelector('[data-wb-act=\"project\"]').click()"); pg.wait_for_timeout(900)
    seed_model(pg,'usm-work', extra); pg.evaluate("localStorage.setItem('usm-chk-open','0'); localStorage.setItem('usm-pae-explorer-bctx','fintech')"); reload(pg); pg.wait_for_timeout(800)
    if not pg.query_selector('#bdsvg'): pg.click('#m-work'); pg.wait_for_timeout(500); pg.evaluate("document.querySelector('[data-wb-act=\"project\"]').click()"); pg.wait_for_timeout(900)
    try: pg.select_option('#wk-ctx','fintech'); pg.wait_for_timeout(500)
    except Exception: pass
def run(name, fn):
    try: fn(); print('done', name)
    except Exception as e: print('FAIL', name, e); traceback.print_exc()

with sync_playwright() as p:
    # ---------- Build: handle, evidence, room, readout, check, link-all, inspector
    def f_build():
        b,pg,errs=fresh(p, h=1300); open_build_model(pg)
        if want('69_readout'):
            n=nodebox(pg,'VA',0); pg.mouse.click(n[0]+n[2]/2, n[1]+n[3]*0.35); pg.wait_for_timeout(500); pg.evaluate("(()=>{const s=document.querySelector('#bd-grid .bd-side'),e=document.getElementById('bd-elem-sec');if(s&&e)s.scrollTop+=e.getBoundingClientRect().top-s.getBoundingClientRect().top-6;window.scrollTo(0,0)})()"); pg.wait_for_timeout(300)
            shot(pg,'v2/69_readout.png',[
              dict(box=n, n=1, t='The icon selected on the canvas', pos=[560,700]),
              dict(loc='#bd-elem-sec', n=2, t='Elements on the canvas: each line selects all of that type', pos=[700,330], w=300, wrap=True),
              dict(loc='#bd-struct .bd-tr.bd-on > .bd-trl', n=3, t='Its line in the structure, marked', pos=[700,470]),
              dict(loc='#bd-story li >> nth=0', n=4, t='Your PAE, read in order: the lines it takes part in are marked; codes and numbers in colour, names in ink', pos=[700,640], w=320, wrap=True),
            ], clip=[420,150,1020,1150])
            pg.mouse.click(620, 760); pg.wait_for_timeout(300)
        if want('62_handle'):
            n=nodebox(pg,'VA',1); pg.mouse.click(n[0]+n[2]/2, n[1]+n[3]*0.35); pg.wait_for_timeout(500); n=nodebox(pg,'VA',1)
            hb=pg.evaluate("(()=>{const h=document.querySelector('#bdsvg .bd-n.sel [data-bd-lh]');if(!h)return null;const r=h.getBoundingClientRect();return [r.x,r.y,r.width,r.height]})()")
            if not hb: hb=[n[0]-2,n[1]-2,18,18]
            tgt=nodebox(pg,'VPr.1',2)
            pg.mouse.move(hb[0]+hb[2]/2, hb[1]+hb[3]/2); pg.mouse.down(); pg.mouse.move((hb[0]+tgt[0])/2, (hb[1]+tgt[1])/2, steps=6); pg.mouse.move(tgt[0]+tgt[2]/2, tgt[1]+tgt[3]*0.4, steps=6); pg.wait_for_timeout(300)
            shot(pg,'v2/62_handle.png',[
              dict(box=n, n=1, t='The selected icon: arrow handle top left, × top right', pos=[520,720], w=280, wrap=True),
              dict(line=[hb[0]+hb[2]/2, hb[1]+hb[3]/2, tgt[0]+tgt[2]/2-10, tgt[1]+tgt[3]*0.4-10], bend=-20),
              dict(box=[(hb[0]+tgt[0])/2, (hb[1]+tgt[1])/2, 8, 8], n=2, t='The dashed line follows the pointer', pos=[560,300], pad=2),
              dict(box=tgt, n=3, t='The icon under the pointer is ringed; release to link', pos=[1100,560], w=260, wrap=True),
            ], clip=[420,150,1020,800])
            pg.mouse.up(); pg.wait_for_timeout(400); pg.keyboard.press('Control+z'); pg.wait_for_timeout(300)
        if want('65_evidence'):
            n=nodebox(pg,'TV'); vb=nodebox(pg,'VA',1); pg.mouse.click(n[0]+n[2]/2, n[1]+n[3]*0.35); pg.wait_for_timeout(300)
            pg.evaluate("document.querySelector('[data-bd-hl]')?.click()") if False else None
            # make a 2.1 link TV -> VA via the link list, then select the arrow
            pg.select_option('#bd-linkto', str(8)); pg.wait_for_timeout(400)
            ch=pg.query_selector('#bd-linkopts button, #bd-linkopts .chip, #bd-linkopts [data-bd-lk]');
            if ch: ch.click(); pg.wait_for_timeout(500)
            eb=edgebox(pg,'2.1'); pg.mouse.click(eb[0]+eb[2]/2, eb[1]+eb[3]/2); pg.wait_for_timeout(500); side_top(pg)
            shot(pg,'v2/65_evidence.png',[
              dict(box=eb, n=1, t='The arrow selected on the canvas', pos=[600,250], pad=4),
              dict(loc='#bd-insp .bd-insp > .bd-selh', n=2, t='The relationship (and, when several are valid, the list to switch it)', pos=[760,430], w=300, wrap=True),
              dict(loc='.bd-evbox', n=3, t='Evidence: the registry’s reading of this pair, with the PAEs that state it', pos=[760,600], w=320, wrap=True),
              dict(loc='[data-bd-act="del"]', n=4, t='Delete arrow', pos=[760,760]),
            ], clip=[0,0,1440,900])
            pg.mouse.click(620, 760); pg.wait_for_timeout(300)
        if want('61_about'):
            n=nodebox(pg,'VPr',0); pg.mouse.click(n[0]+n[2]/2, n[1]+n[3]*0.35); pg.wait_for_timeout(500); side_top(pg)
            its=[dict(box=n, n=1, t='The icon selected, with its name box and the industry’s alternatives', pos=[560,700], w=300, wrap=True),
              dict(loc='#bd-note', n=2, t='Your description', pos=[760,300]),
              dict(loc='.bd-lvbox', n=3, t='Level', pos=[760,400]),
              dict(loc='#bd-linkto', n=4, t='Link to another icon', pos=[760,500]),
              dict(loc='.bd-about', n=5, t='About, in USM 1’s words; read in USM 1 opens the paper', pos=[760,640], w=320, wrap=True),
              dict(loc='.bd-can', n=6, t='It can link: every relationship this kind of icon can take', pos=[760,760], w=320, wrap=True)]
            shot(pg,'v2/61_about.png',its, clip=[0,0,1440,900])
            pg.mouse.click(620, 760); pg.wait_for_timeout(300)
        if False and want('73_linkall'):
            pg.click('.bd-tally-b:has-text("Value Asset")'); pg.wait_for_timeout(400)
            n=nodebox(pg,'TV'); pg.mouse.click(n[0]+n[2]/2, n[1]+n[3]*0.35); pg.wait_for_timeout(500); side_top(pg)
            va=nodebox(pg,'VA',0)
            shot(pg,'v2/73_linkall.png',[
              dict(loc='.bd-tally-b.on', n=1, t='The count clicked in the tally', pos=[700,330]),
              dict(box=va, n=2, t='The Value Assets ringed, the rest dimmed', pos=[520,760], w=260, wrap=True),
              dict(box=n, n=3, t='The Threat Vector selected', pos=[1000,120]),
              dict(loc='.bd-linkall', n=4, t='Link to all highlighted: 2.1 Threaten → all', pos=[760,520], w=300, wrap=True),
            ], clip=[0,0,1440,900])
            pg.mouse.click(620, 760); pg.wait_for_timeout(300)
        if want('68_check_hl'):
            pg.click('#bd-chkpill'); pg.wait_for_timeout(400); side_top(pg)
            li=pg.query_selector('#bd-check .bd-cl li.no[data-bd-hl]') or pg.query_selector('#bd-check .bd-cl li[data-bd-hl]'); li.click(); pg.wait_for_timeout(600)
            shot(pg,'v2/68_check_hl.png',[
              dict(loc='#bd-check .bd-cl li.bd-cl-on', n=1, t='The line clicked, marked in the panel', pos=[700,560], w=280, wrap=True),
              dict(loc='#bdsvg .bd-n.bd-hl >> nth=0', n=2, t='The icons it concerns, ringed; the rest dimmed', pos=[520,720], w=260, wrap=True),
              dict(loc='#bd-check .bd-cl li.ok >> nth=0', n=3, t='✓ done, in green; ✗ not yet, in red', pos=[700,420], w=260, wrap=True),
            ], clip=[0,0,1440,900])
            pg.evaluate("document.querySelector('.bd-chkx')?.click()"); pg.wait_for_timeout(300)
        if want('66_room'):
            pg.mouse.click(620, 760); pg.wait_for_timeout(300)
            shot(pg,'v2/66_room.png',[
              dict(loc='[data-bd-grow="space"]', n=1, t='Make space: the layout balloons outwards, every icon in its place', pos=[560,300], w=280, wrap=True),
              dict(loc='[data-bd-grow="less"]', n=2, t='Less space', pos=[760,360]),  # v676: (2) is Less space; Trim space shows only when there is room to trim
              dict(loc='[data-bd-grow="all"]', n=3, t='See everything (Actual size when it is on)', pos=[900,300], w=240, wrap=True),
              dict(loc='.bd-zoom', n=4, t='Zoom: −, the percentage (click for 100 %), +', pos=[1100,340], w=240, wrap=True),
              dict(loc='.bd-fits ~ .fsbtn, #bd-wrap .fsbtn', n=5, t='⤢ Expand', pos=[1150,420]),
              dict(loc='[data-bd-grow="r"]', n=6, t='＋ on an edge adds room there', pos=[1180,560], w=200, wrap=True),
            ], clip=[420,0,1020,860])
        b.close(); print('build errs', errs)
    if any(want(x) for x in ['69_readout','62_handle','65_evidence','61_about','73_linkall','68_check_hl','66_room']): run('build', f_build)

    # ---------- Project: 51_work, 74_day1_check, 85_day3_programs, 86_project_program
    def f_project():
        b,pg,errs=fresh(p); open_project(pg)
        pg.fill('textarea[data-wk="value"]','Branded digital wallets for merchants and their customers.'); pg.wait_for_timeout(500)
        if want('51_work'):
            pg.evaluate("document.querySelector('main').scrollTop=0"); pg.wait_for_timeout(200)
            shot(pg,'v2/51_work.png',[
              dict(loc=['[data-bd-act="to-wb"]','[data-bd-view="canvas"]'], n=1, t='Workbench › Our project · All teams’ projects', pos=[440,60], w=300, wrap=True),
              dict(loc='#bd-chkpill', n=2, t='The Check pill: Check · Day 1 · n of 8, in the day’s colour', pos=[1000,60], w=300, wrap=True),
              dict(loc='#wk-ctx', n=3, t='1 · Industry: chosen once; greyed out once the canvas has an icon', pos=[440,250], w=300, wrap=True),
              dict(loc='.wk-days', n=4, t='2 · Today: the four days, with progress', pos=[1000,250], w=280, wrap=True),
              dict(loc='#wk-checks', n=5, t='3 · Today’s task and 4 · Build on the canvas below, with today’s checks', pos=[455,660], w=360, wrap=True),
              dict(loc='.wk-notes', n=6, t='5 · Write today’s notes', pos=[1100,660]),
              dict(loc=['[data-bd-act="wk-pull"]','[data-bd-act="wk-dl"]'], n=7, t='Load our saved project · Download · Load file', pos=[990,205], w=300, wrap=True),
            ])
        if want('74_day1_check'):
            pg.click('#bd-chkpill'); pg.wait_for_timeout(600)
            pg.evaluate("document.getElementById('bd-grid').scrollIntoView({block:'start'})"); pg.wait_for_timeout(400); side_top(pg)
            shot(pg,'v2/74_day1_check.png',[
              dict(loc='.bd-daychip', n=1, t='Day 1 of 4, gold; green once all eight are done', pos=[700,120], w=260, wrap=True),
              dict(loc='#bd-check .bd-day + .gm-note', n=2, t='The goal', pos=[700,260]),
              dict(loc='.bd-dayprog', n=3, t='n of 8 by the end of this work period', pos=[700,360], w=240, wrap=True),
              dict(loc='#bd-check .bd-cl >> nth=0', n=4, t='Today’s checks: ✓ green, ✗ red, each clickable', pos=[700,560], w=260, wrap=True),
              dict(loc='.bd-foldh', n=5, t='The whole PAE · later days, dimmed', pos=[700,720], w=240, wrap=True),
            ])
            pg.evaluate("document.querySelector('.bd-chkx')?.click()"); pg.wait_for_timeout(300)
        if False and want('85_day3_programs'):
            pg.set_viewport_size({'width':1440,'height':1100}); pg.evaluate("document.querySelector('main').scrollTop=0"); pg.click('[data-wk-day="3"]'); pg.wait_for_timeout(800)
            pg.evaluate("(()=>{const e=document.querySelector('.wk-days'); e.scrollIntoView({block:'start'}); let s=e.parentElement; while(s && s.scrollHeight<=s.clientHeight+2) s=s.parentElement; if(s) s.scrollTop-=150; return s&&s.id+'/'+s.className;})()"); pg.wait_for_timeout(400)
            print('pgs y', pg.evaluate("document.querySelector('.wk-pgs').getBoundingClientRect().bottom"))
            shot(pg,'v2/85_day3_programs.png',[
              dict(loc='[data-wk-day="3"]', n=1, t='Day 3 · Protection & assurance', pos=[1000,70]),
              dict(loc='.wk-pgs', n=2, t='6 · Programs for this target: the project’s programs, their counts, their planned acts; ＋ to the canvas on a planned act', pos=[455,1000], w=380, wrap=True),
              dict(loc='[data-wk-act="pg-new"]', n=3, t='New program from my project', pos=[1100,1000]),
            ])
        if False and want('86_project_program'):
            if not want('85_day3_programs'): pg.click('[data-wk-day="3"]'); pg.wait_for_timeout(800)
            pg.click('[data-wk-act="pg-new"]'); pg.wait_for_timeout(1200); pg.set_viewport_size({'width':1440,'height':900}); pg.wait_for_timeout(300)
            pg.evaluate("(()=>{document.querySelectorAll('*').forEach(e=>{if(e.scrollTop>0) e.scrollTop=0;});})()"); pg.wait_for_timeout(300)
            try: pg.click('[data-pg-st$="|p"] >> nth=0'); pg.wait_for_timeout(500)
            except Exception as e: print('plan', e)
            pg.evaluate("(()=>{document.querySelectorAll('*').forEach(e=>{if(e.scrollTop>0) e.scrollTop=0;});})()"); pg.wait_for_timeout(300)
            shot(pg,'v2/86_project_program.png',[
              dict(loc='.pg-projrule', n=1, t='Scope · from the project: the target classes × the threat classes on the canvas; Open the project', pos=[1000,130], w=330, wrap=True),
              dict(loc='.pg-steps', n=2, t='The steps: Name it · Plan · Draw them · Present', pos=[440,60], w=280, wrap=True),
              dict(loc='.pg-row >> nth=0', n=3, t='Each act Planned or Unplanned; Active · on the canvas when drawn', pos=[440,765], w=320, wrap=True),
              dict(loc='.pg-ch >> nth=0', n=4, t='The security domains, each folding to its line', pos=[1000,860], w=280, wrap=True),
            ])
        b.close(); print('project errs', errs)
    if any(want(x) for x in ['51_work','74_day1_check','85_day3_programs','86_project_program']): run('project', f_project)

    # ---------- Workbench: 82_wb_steps, 52_wb_side, 54_wb_ask
    def f_wb():
        b,pg,errs=fresh(p); pg.click('#m-work'); pg.wait_for_timeout(800)
        if want('82_wb_steps'):
            shot(pg,'v2/82_wb_steps.png',[
              dict(loc='#wb-table .wk-ol, #wb-table ol, .wb-empty', n=1, t='The steps: done ones ticked, the next one marked', pos=[1000,200], w=300, wrap=True),
              dict(loc='#wb-side .wb-box >> nth=0', n=2, t='The Lens box', pos=[440,300]),
              dict(loc='.wb-groupc, .wb-group', n=3, t='Your work: Project, Notebooks, Protection plans, with the caption', pos=[440,560], w=300, wrap=True),
            ])
        if not pg.is_visible('#wb-ctx-sel'): pg.click('[data-wb-fold="lens"]'); pg.wait_for_timeout(400)
        pg.select_option('#wb-ctx-sel','bank'); pg.wait_for_timeout(500); pg.click('[data-wb-fold="lens"]'); pg.wait_for_timeout(300)
        pg.click('[data-wb-act="new"]'); pg.wait_for_timeout(300); pg.fill('#wb-title','Payments assessment'); pg.wait_for_timeout(500)
        if want('52_wb_side'):
            shot(pg,'v2/52_wb_side.png',[
              dict(loc='#wb-side .wb-box >> nth=0', n=1, t='Lens, closed: the industry and the frameworks in scope, each row a button; what is the lens? in the heading', pos=[440,250], w=360, wrap=True),
              dict(loc='.wb-groupc, .wb-group, .wb-bh:has-text("Your work")', n=2, t='Your work', pos=[440,370]),
              dict(loc='#wb-side .wb-pjb', n=3, t='Project, with the checks done per day', pos=[440,470], w=300, wrap=True),
              dict(loc='#wb-side .wb-nb:not(.wb-pjb) >> nth=0', n=4, t='Notebooks; + new', pos=[440,580]),
              dict(loc='#wb-side .wb-box >> nth=-1', n=5, t='Protection plans', pos=[440,680]),
            ], clip=[0,150,1440,710])
        if want('54_wb_ask'):
            pg.fill('#wb-ask','which threats for payment data'); pg.press('#wb-ask','Enter'); pg.wait_for_timeout(1500)
            shot(pg,'v2/54_wb_ask.png',[
              dict(loc='#wb-askf', n=1, t='A question in words', pos=[440,60]),
              dict(loc='.askpop', n=2, t='The answer sheet over the table: how the question was read, the count, the groups as bars; click a row to open it', pos=[440,560], w=360, wrap=True),
              dict(loc='.askpop .wb-addn', n=3, t='＋ Add to notes keeps it and closes the sheet; ✕, Esc or a click outside closes it', pos=[1000,560], w=330, wrap=True),
              dict(loc='#wb-read', n=4, t='The same answer stays in the reading panel', pos=[1100,760], w=280, wrap=True),
              dict(loc='#wb-askf .wb-scope', n=5, t='Ask: lens, notebook or plan', pos=[700,60], w=240, wrap=True),
            ])
        b.close(); print('wb errs', errs)
    if any(want(x) for x in ['82_wb_steps','52_wb_side','54_wb_ask']): run('wb', f_wb)

    # ---------- Team popover: 55_tmhud (team side + trainer side)
    def f_tm():
        b,pg,errs=fresh(p, pre="(()=>{try{localStorage.setItem('usm-build-team','T3');localStorage.setItem('usm-team-lock','1')}catch(e){}})()")
        pg.evaluate("localStorage.setItem('usm-build-team','T3'); localStorage.setItem('usm-team-lock','1')"); reload(pg)
        pg.click('#m-work'); pg.wait_for_timeout(1200); pg.click('#tmhud'); pg.wait_for_timeout(600)
        print('hud', pg.text_content('#tmhud'))
        shot(pg,'v2/55_tmhud.png',[
          dict(loc='#tmhud', n=1, t='The status line, a button: Team 3 · lead · shared ✓', pos=[900,30], w=320, wrap=True),
          dict(loc='#tmpop', n=2, t='The Team popover: 1 · Our team · 2 · Team name · 3 · Our industry; TAs and judges: the trainer code with Judge view, or a team and TA view', pos=[760,560], w=380, wrap=True),
          dict(loc='.tm-unlock:has-text("Chosen for this browser")', n=3, t='Chosen for this browser: the trainer’s code and Change team unlock it', pos=[760,760], w=330, wrap=True),
        ], clip=[0,0,1440,860])
        b.close(); print('tm errs', errs)
    if want('55_tmhud'): run('55_tmhud', f_tm)

    # ---------- Roles: 75_member (member sandbox), 76_proposals (lead)
    def f_roles():
        LEAD="(()=>{window.__SEED={'lead/T3':{team:'T3',dev:'leadmach',who:'Kenji',since:'2026-11-09T08:00:00Z'},'wb/_names':{T3:'Falcons',_pin:'2026'},'work/T3':{team:'T3',name:'Falcons',nodes:[{id:1,t:'DS',label:'Wallet platform',x:560,y:120},{id:2,t:'VPr',label:'Transactions',x:400,y:300}],edges:[{id:3,f:1,t:2,n:'⊂'}],seq:5,day:1,notes:{},updated:'2026-11-09T09:00:00Z'}};try{localStorage.setItem('usm-build-team','T3');localStorage.setItem('usm-team-lock','1');localStorage.setItem('usm-me','Taro')}catch(e){}})()"
        MOCK2=MOCK.replace("const S=window.__S={}", "const S=window.__S=Object.assign({},window.__SEED||{})")
        b=p.chromium.launch(); pg=b.new_page(viewport={'width':1440,'height':860}, device_scale_factor=1.5)
        pg.add_init_script(LEAD); pg.add_init_script(MOCK2); pg.add_init_script(path=os.path.join(HERE,'ann.js')); pg.route("**fonts.g**", lambda r: r.abort()); errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto('file://'+NAV, wait_until='commit', timeout=60000); pg.wait_for_timeout(3500)
        pg.evaluate("localStorage.setItem('usm-build-team','T3'); localStorage.setItem('usm-team-lock','1'); localStorage.setItem('usm-me','Taro'); localStorage.setItem('usm-pae-explorer-bctx','fintech')")
        seed_model(pg,'usm-work'); reload(pg)
        pg.click('#m-work'); pg.wait_for_timeout(800); pg.evaluate("document.querySelector('[data-wb-act=\"project\"]').click()"); pg.wait_for_timeout(1500)
        print('member hud', pg.text_content('#tmhud'))
        if want('75_member'):
            pg.evaluate("document.querySelector('main').scrollTop=0")
            shot(pg,'v2/75_member.png',[
              dict(loc='#tmhud', n=1, t='Team 3 · member · sandbox', pos=[900,30]),
              dict(loc='.tm-band.tm-member', n=2, t='Member sandbox: the team project lives on the lead’s machine; your work here is yours and is backed up for the team', pos=[440,200], w=380, wrap=True),
              dict(loc=['#pr-me','#pr-note'], n=3, t='Your name and the one-line note', pos=[900,200], w=260, wrap=True),
              dict(loc='[data-bd-act="propose"]', n=4, t='Propose to team', pos=[1200,200]),
              dict(loc='.bd-views .segw', n=5, t='My sandbox · Our project · read-only', pos=[440,300], w=280, wrap=True),
            ], clip=[0,0,1440,620])
            pg.fill('#pr-note','Transactions decomposed; ledger enables both'); pg.click('[data-bd-act="propose"]'); pg.wait_for_timeout(1500)
        S=pg.evaluate("window.__S"); b.close()
        if want('76_proposals'):
            LEAD2="(()=>{window.__SEED="+json.dumps(S)+";try{localStorage.setItem('usm-build-team','T3');localStorage.setItem('usm-team-lock','1');localStorage.setItem('usm-dev','leadmach');localStorage.setItem('usm-me','Kenji')}catch(e){}})()"
            b=p.chromium.launch(); pg=b.new_page(viewport={'width':1440,'height':860}, device_scale_factor=1.5)
            pg.add_init_script(LEAD2); pg.add_init_script(MOCK2); pg.add_init_script(path=os.path.join(HERE,'ann.js')); pg.route("**fonts.g**", lambda r: r.abort()); errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)))
            pg.goto('file://'+NAV, wait_until='commit', timeout=60000); pg.wait_for_timeout(3500)
            pg.evaluate("localStorage.setItem('usm-build-team','T3'); localStorage.setItem('usm-team-lock','1'); localStorage.setItem('usm-dev','leadmach'); localStorage.setItem('usm-me','Kenji'); localStorage.setItem('usm-pae-explorer-bctx','fintech')"); reload(pg)
            pg.click('#m-work'); pg.wait_for_timeout(800); pg.evaluate("document.querySelector('[data-wb-act=\"project\"]').click()"); pg.wait_for_timeout(1500)
            print('lead hud', pg.text_content('#tmhud'), pg.text_content('.tm-band'))
            pg.click('[data-bd-view="props"]'); pg.wait_for_timeout(800)
            shot(pg,'v2/76_proposals.png',[
              dict(loc='.tm-band.tm-lead', n=1, t='Lead · this machine holds the team project · Proposals (1 new)', pos=[440,160], w=340, wrap=True),
              dict(loc='[data-bd-prop] >> nth=0', n=2, t='A proposal: who, status, day progress, the thumbnail, the note', pos=[900,560], w=320, wrap=True),
            ], clip=[0,0,1440,620])
            pg.click('[data-bd-prop]'); pg.wait_for_timeout(800)
            shot(pg,'v2/76b_proposal_open.png',[
              dict(loc='.bd-tools', n=3, t='Opened: who proposed, when, the note · Adopt as the team project · Mark seen', pos=[440,160], w=360, wrap=True),
              dict(loc='.bd-side', n=4, t='Its Check, its structure, its reading', pos=[900,700], w=280, wrap=True),
            ])
            b.close(); print('lead errs', errs)
    if any(want(x) for x in ['75_member','76_proposals']): run('roles', f_roles)

    # ---------- Training: 79_scoreboard (trainer), 80_review (member), 81_review_dash (trainer)
    def f_train():
        SEED={'builds/T1':{'team':'T1','name':'Eagles','nodes':MODEL['nodes'][:6],'edges':[e for e in MODEL['edges'] if e['f']<=6 and e['t']<=6],'seq':40,'frozen':True,'pae':False,'open':3,'updated':'2026-11-09T09:00:00Z'},
              'wb/_round':{'game':'CHAMP','perf':['T1'],'locked':False},'wb/_names':{'T1':'Eagles','T2':'Falcons','T3':'Herons','_pin':'2026'}}
        for g,sc in [('E1',{'T1':7,'T2':8,'T3':6}),('E2',{'T1':8,'T2':6,'T3':9}),('E4',{'T1':6,'T2':9,'T3':7}),('E8',{'T1':9,'T2':7,'T3':8})]:
            for t,v in sc.items(): SEED['scores/%s__%s'%(g,t)]={'id':'%s__%s'%(g,t),'game':g,'team':t,'score':v,'t':'2026-11-09T10:00:00Z'}
        for i,(t,nm,act,pts) in enumerate([('T2','Aiko','Led the build',3),('T1','Kenji','Found a mistake',3),('T3','Mei','Explained the model',2),('T2','Aiko','Defended under challenge',3)]):
            SEED['mvp/m%d'%i]={'id':'m%d'%i,'team':t,'name':nm,'act':act,'pts':pts,'t':'2026-11-09T1%d:00:00Z'%i,'by':'TA'}
        for frm,mem,scs in [('T2','Aiko',[20,20,22,20]),('T3','Mei',[18,18,20,18]),('T2','Ren',[22,22,22,22])]:
            SEED['reviews/CHAMP__%s__%s__T1'%(frm,mem)]={'id':'CHAMP__%s__%s__T1'%(frm,mem),'game':'CHAMP','from':frm,'by':mem,'to':'T1','scores':scs,'total':sum(scs),'max':100,'finding':'No reporter: 4.2 is missing, so the policy never hears the result.','t':'2026-11-09T14:00:00Z','ok':None}
        PRE="(()=>{window.__SEED="+json.dumps(SEED)+";try{localStorage.setItem('usm-judge','1');localStorage.setItem('usm-build-team','T2');localStorage.setItem('usm-team-lock','1');localStorage.setItem('usm-member','Taro')}catch(e){}})()"
        MOCK2=MOCK.replace("const S=window.__S={}", "const S=window.__S=Object.assign({},window.__SEED||{})")
        def mk(owner):
            b=p.chromium.launch(); pg=b.new_page(viewport={'width':1440,'height':860}, device_scale_factor=1.5)
            pg.add_init_script(PRE); pg.add_init_script(MOCK2)
            if owner: pg.add_init_script(OWNER)
            pg.add_init_script(path=os.path.join(HERE,'ann.js')); pg.route("**fonts.g**", lambda r: r.abort()); errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)))
            pg.goto('file://'+NAV, wait_until='commit', timeout=60000); pg.wait_for_timeout(3500)
            pg.evaluate("localStorage.setItem('usm-judge','1'); localStorage.setItem('usm-build-team','T2'); localStorage.setItem('usm-team-lock','1')"); reload(pg)
            return b,pg,errs
        if want('79_scoreboard'):
            b,pg,errs=mk(True); pg.set_viewport_size({'width':1440,'height':1150}); pg.click('#m-games'); pg.wait_for_timeout(600); pg.click('[data-gm-pick="BOARD"]'); pg.wait_for_timeout(1500)
            shot(pg,'v2/79_scoreboard.png',[
              dict(loc='.sc-awards', n=1, t='The awards strip: Top Protector, Most Valuable Player, Team game score, each with its leader', pos=[440,60], w=380, wrap=True),
              dict(loc='.sc-w', n=2, t='The weights the trainer enters', pos=[1100,60], w=240, wrap=True),
              dict(loc='table.sc-tab >> nth=0', n=3, t='The Teams table', pos=[1180,500]),
              dict(loc='table.sc-tab >> nth=1', n=4, t='Most Valuable Player, with the acts', pos=[1180,818], w=200, wrap=True),
              dict(loc='.mv-form', n=5, t='Award points (TA)', pos=[1180,980]),
            ])
            b.close(); print('board errs', errs)
        if want('80_review'):
            b,pg,errs=mk(False); pg.click('#m-games'); pg.wait_for_timeout(500); pg.click('[data-gm-pick="CHAMP"]'); pg.wait_for_timeout(500); pg.click('[data-gm-act="canvas"]'); pg.wait_for_timeout(800)
            pg.click('[data-bd-view="review"]'); pg.wait_for_timeout(600)
            try: pg.fill('#rv-me','Taro'); pg.wait_for_timeout(200)
            except Exception: pass
            pg.click('[data-bd-team="T1"]'); pg.wait_for_timeout(800)
            pg.evaluate("""()=>{const r=document.querySelectorAll('.rv-row input'); r.forEach((x,i)=>{x.value=[20,18,22,20][i%4]; x.dispatchEvent(new Event('input',{bubbles:true}))}); const f=document.querySelector('[data-rv-finding]'); if(f){f.value='No reporter: 4.2 is missing, so the policy never hears the result.'; f.dispatchEvent(new Event('input',{bubbles:true}))}}"""); pg.wait_for_timeout(300)
            shot(pg,'v2/80_review.png',[
              dict(loc='.bd-tools b', n=1, t='The performing team, named by the trainer for the round', pos=[440,60], w=300, wrap=True),
              dict(loc='.bd-wrap', n=2, t='The frozen model, read-only', pos=[560,700]),
              dict(loc='.rv-row >> nth=0', n=3, t='The rubric lines with their sliders', pos=[1000,300], w=260, wrap=True),
              dict(loc='[data-rv-finding]', n=4, t='One finding', pos=[760,640]),
              dict(loc='[data-bd-rv="send"]', n=5, t='Send; editable until the round is locked', pos=[760,760], w=260, wrap=True),
            ])
            b.close(); print('review errs', errs)
        if want('81_review_dash'):
            b,pg,errs=mk(True); pg.click('#m-games'); pg.wait_for_timeout(500); pg.click('[data-gm-pick="CHAMP"]'); pg.wait_for_timeout(500); pg.click('[data-gm-act="canvas"]'); pg.wait_for_timeout(800)
            pg.click('[data-bd-view="dash"]'); pg.wait_for_timeout(900)
            shot(pg,'v2/81_review_dash.png',[
              dict(loc='.rv-round', n=1, t='The round: game, performing team, Lock', pos=[440,60], w=300, wrap=True),
              dict(loc='table.rv-tab', n=2, t='Teams × criteria: averages and spread', pos=[850,345], w=300, wrap=True),
              dict(loc='p.gm-muted:has-text("Reviews sent")', n=3, t='Reviews sent per team', pos=[1180,600], w=240, wrap=True),
              dict(loc='.rv-finds', n=4, t='The findings, newest first, with Confirm and Reject', pos=[1180,800], w=300, wrap=True),
            ])
            b.close(); print('dash errs', errs)
    if any(want(x) for x in ['79_scoreboard','80_review','81_review_dash']): run('train', f_train)
# Copy made for Navigator_v712_source on 19 Dec 2026, on Jacques's word ("remove"): a first name used for test seats was replaced. The judge seat is now u_ypsilon (label Ypsilon); the test member of Team 8 is now Taro. Nothing else was changed.
