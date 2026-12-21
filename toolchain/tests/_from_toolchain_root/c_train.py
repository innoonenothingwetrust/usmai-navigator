from playwright.sync_api import sync_playwright
from base import *
def ms(pg,y): pg.evaluate(f"document.querySelector('main').scrollTop={y}"); pg.wait_for_timeout(300)
with sync_playwright() as p:
    b,pg,errs=page(p)
    pg.click('#m-games'); pg.wait_for_timeout(400); pg.click('[data-gm-pick="E8"]'); pg.wait_for_timeout(500)
    shot(pg,'v2/24_game.png',[
      dict(loc='.gm-item[aria-pressed="true"]', n=1, t='Pick a game. The tag says whether the tool is open during play or only after the freeze', pos=[880,700], w=400, wrap=True),
      dict(loc='.gm-goal', n=2, t='What the team must do', pos=[1170,170]),
      dict(loc='.gm-access', n=3, t='Tool rule for this game', pos=[1150,232]),
      dict(loc='.gm-scn', n=4, t='Scenario (TA): choose it, or Random scenario', pos=[1050,545]),
      dict(loc='.gm-opt', n=5, t='The game’s material (here, the options to choose from)', pos=[1000,640], w=360, wrap=True),
    ])
    shot(pg,'v2/25_clock.png',[
      dict(loc='.gm-ph', n=1, t='The phases of the 15 minutes', pos=[1110,250]),
      dict(loc=['[data-gm-act="tstart"]','[data-gm-act="treset"]'], n=2, t='Start · Reset', pos=[560,420]),
      dict(loc='[data-gm-act="freeze"]', n=3, t='Freeze when time is up', pos=[680,470]),
      dict(loc='[data-gm-act="defend"]', n=4, t='Defence screen', pos=[860,420]),
      dict(loc='[data-gm-act="canvas"]', n=5, t='Team canvas', pos=[960,470]),
      dict(loc='[data-gm-act="reveal"]', n=6, t='Reveal: TA, after the freeze', pos=[1120,420]),
    ], clip=[420,170,1010,350])
    pg.click('[data-gm-act="defend"]'); pg.wait_for_timeout(500)
    shot(pg,'v2/26_defence.png',[
      dict(loc='.gm-dk', n=1, t='Game and rule', pos=[1130,250]),
      dict(loc='.gm-dq', n=2, t='The defence question, large enough for the room', pos=[1130,380], w=280, wrap=True),
      dict(loc='.gm-dt', n=3, t='The clock', pos=[1130,520]),
    ], veil=False)
    pg.keyboard.press('Escape'); pg.wait_for_timeout(300)
    pg.click('[data-gm-act="freeze"]'); pg.wait_for_timeout(300); pg.click('[data-gm-act="reveal"]'); pg.wait_for_timeout(600)
    ok=box(pg,'.gm-opt.ok'); ms(pg, ok[1]-430)
    okb=box(pg,'.gm-opt.ok'); nob=box(pg,'.gm-opt.no')
    if nob[1] < okb[1]: p2=[1000, nob[1]-40]; p1=[1000, okb[1]+okb[3]+8]
    else: p1=[1000, okb[1]-40]; p2=[1000, nob[1]+nob[3]+8]
    shot(pg,'v2/27_reveal.png',[
      dict(box=okb, n=1, t='Right answers light up, with the relationship and the PAE id', pos=p1, w=360, wrap=True),
      dict(box=nob, n=2, t='Wrong ones say which threat they counter instead', pos=p2, w=360, wrap=True),
    ])
    # 26 Nov 2026 (v676): E1 is a Build race and has no Reveal: the picture 28_e1reveal is gone
    pg.click('[data-gm-pick="E8"]'); pg.wait_for_timeout(400)
    pg.click('[data-gm-act="canvas"]'); pg.wait_for_timeout(800)
    for s in ['.bd-views','#bd-team','[data-bd-act="freeze"]','[data-bd-view="board"]','main .crumbs']:
        print(s, box(pg,s))
    shot(pg,'v2/29_teamcanvas.png',[
      dict(loc='main .crumbs', n=1, t='Training › Team canvas', pos=[700,40]),
      dict(loc='[data-bd-view="board"]', n=2, t='Our canvas · Judge board', pos=[440,640]),
      dict(loc='#bd-team', n=3, t='Choose your team: the model then saves for the judges', pos=[860,640], w=300, wrap=True),
      dict(loc='[data-bd-act="freeze"]', n=4, t='Freeze our model', pos=[1100,700]),
    ])
    pg.select_option('#bd-team','T1'); pg.wait_for_timeout(300)
    pg.select_option('#bd-ex','l2-ransomware'); pg.wait_for_timeout(1800)
    pg.evaluate("""()=>{const S=window.__S,a=S['builds/T1'];if(!a)return;const now=Date.now();
      const mk=(t,keepE,keepN,pae,open,fz,min)=>{const n=a.nodes.slice(0,keepN),ids=new Set(n.map(x=>x.id));S['builds/'+t]=Object.assign({},a,{team:t,nodes:n,edges:a.edges.slice(0,keepE).filter(e=>ids.has(e.f)&&ids.has(e.t)),pae,open,frozen:fz,updated:new Date(now-min*60000).toISOString()})};
      S['builds/T1'].frozen=true; mk('T2',8,9,false,2,false,1); mk('T3',14,12,true,0,false,3); mk('T4',3,4,false,4,false,2); mk('T5',11,11,false,1,false,1); window.__fire();}""")
    pg.wait_for_timeout(300); pg.click('[data-bd-view="board"]'); pg.wait_for_timeout(800)
    print('S', pg.evaluate("Object.keys(window.__S)"))
    shot(pg,'v2/30_board.png',[
      dict(loc='[data-bd-view="board"]', n=1, t='Judge board: every team, live', pos=[440,40]),
      dict(loc='[data-bd-team="T2"] .bd-pill', n=2, t='Complete PAE, or how many checks are open', pos=[760,330]),
      dict(loc='[data-bd-team="T1"] .bd-pill.fz', n=3, t='Frozen by the team', pos=[460,330]),
      dict(loc='[data-bd-team="T3"]', n=4, t='Click a team for the full read-only view', pos=[1000,600]),
    ])
    pg.click('[data-bd-team="T3"]'); pg.wait_for_timeout(700)
    shot(pg,'v2/31_teamview.png',[
      dict(loc='[data-bd-view="board"] >> nth=-1', n=1, t='Back to all teams', pos=[440,60]),
      dict(loc='.bd-wrap', n=2, t='Their model, updating live', pos=[560,660]),
      dict(loc='.bd-side', n=3, t='Their checks and reading, to question them on', pos=[820,740]),
    ])
    b.close(); print(errs)
