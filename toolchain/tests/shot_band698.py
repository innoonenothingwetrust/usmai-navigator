"""shot_band698.py: the line 'No lead … Take the lead' on the white and on the black background, English and Japanese; computed colours of the button."""
import sys,json; sys.path.insert(0,'/home/claude/tests')
src=open('/home/claude/tests/t_lead690.py').read(); sys.argv=sys.argv[:1]; exec(src[:src.index("CASES=[")])
OUT='/mnt/user-data/outputs/v697/review/'
Q="""(()=>{const b=document.querySelector('[data-bd-act="takelead"]'); if(!b) return null; const cs=getComputedStyle(b), bd=getComputedStyle(b.closest('.tm-band')); const r=b.getBoundingClientRect(); return {text:b.textContent, color:cs.color, background:cs.backgroundColor, border:cs.borderTopColor+' '+cs.borderTopWidth, band_bg:bd.backgroundColor, band_color:bd.color, w:Math.round(r.width), h:Math.round(r.height), theme:document.documentElement.getAttribute('data-theme')}})()"""
with sync_playwright() as p:
    R=Room(p); tr=R.seat('trainer',owner=True,uid='u_owner')
    def pick(pg,t): pop(pg); pg.select_option('#wb-team',t); pg.wait_for_timeout(900); R.sync(); R.sync(); unpop(pg)
    cx=R.b.new_context(viewport={'width':1440,'height':900},device_scale_factor=2)
    a=R.seat('A',uid='u_t1',cx=cx,who='Ben'); pick(a,'T1'); a.evaluate("(w)=>{localStorage.setItem('usm-work',JSON.stringify(w))}",M1); R.reload(a); work(a); a.wait_for_timeout(1500); R.sync(1200)
    tpop(tr)
    for _ in range(2): tr.evaluate("document.querySelector('#tmpop [data-tm-release=\"T1\"]').click()"); tr.wait_for_timeout(500); R.sync()
    unpop(tr); R.sync(1500)
    print('role:',hud(a)); print('theme key:',a.evaluate("localStorage.getItem('usm-pae-explorer-theme')"))
    print('WHITE',json.dumps(a.evaluate(Q)))
    a.locator('#detail .tm-band').screenshot(path=OUT+'band_no_lead_white.png')
    a.screenshot(path=OUT+'page_no_lead_white.png',clip={'x':0,'y':0,'width':1440,'height':330})
    # hover state
    a.hover('[data-bd-act="takelead"]'); a.wait_for_timeout(200); print('WHITE hover',json.dumps(a.evaluate(Q))); a.locator('#detail .tm-band').screenshot(path=OUT+'band_no_lead_white_hover.png'); a.mouse.move(5,5)
    # black
    a.evaluate("(()=>{const b=[...document.querySelectorAll('button')].find(x=>/theme|◐/.test((x.getAttribute('aria-label')||'')+(x.title||'')+x.textContent)); if(b) b.click(); return !!b})()"); a.wait_for_timeout(600)
    print('BLACK',json.dumps(a.evaluate(Q))); a.locator('#detail .tm-band').screenshot(path=OUT+'band_no_lead_black.png')
    print('errors:',[(s.name,s.errs) for s in R.seats if s.errs]); R.close()
