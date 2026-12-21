"""win_lib.py: helpers for the winner audit (30 Nov 2026). Read-only: scores are put into the simulated store, the scoreboard is read back."""
import sys, json; sys.path.insert(0,'/home/claude/tests')
from seats import *
TEAMS=['T%d'%i for i in range(1,9)]
def put(R, pg, docs):
    for k in [k for k in R.store if k.split('/')[0] in ('scores','reviews','mvp') or k=='wb/_round']: del R.store[k]
    R.store.update(docs)
    for s in R.seats:
        s.evaluate("(d)=>{for(const k of Object.keys(window.__S)) if(/^(scores|reviews|mvp)\\//.test(k)||k==='wb/_round') delete window.__S[k]; for(const [p,v] of Object.entries(d)) window.__S[p]=v; if(d['wb/_round']) window.__dbrecv('wb/_round',JSON.stringify(d['wb/_round'])); else window.__dbrecv('wb/_round','null'); }", docs)
    pg.wait_for_timeout(250)
def board(pg):
    pg.evaluate("(()=>{ if(!document.querySelector('.sc-awards')){ document.getElementById('m-games').click(); } })()"); pg.wait_for_timeout(300)
    pg.evaluate("(()=>{ const b=document.querySelector('[data-gm-pick=BOARD]'); if(b && !document.querySelector('.sc-awards')) b.click(); })()"); pg.wait_for_timeout(300)
    return pg.evaluate("""(()=>{const T=[...document.querySelectorAll('table.sc-tab')];const tab=(t)=>t?{h:[...t.querySelectorAll('thead th')].map(x=>x.textContent.trim()),r:[...t.querySelectorAll('tbody tr')].map(r=>[...r.children].map(c=>c.textContent.trim()))}:null;
      const aw={};document.querySelectorAll('.sc-aw').forEach(a=>{aw[a.querySelector('.sc-awk').textContent.trim()]={b:a.querySelector('b').textContent.trim(),note:(a.querySelector('.gm-muted')||{}).textContent||''}});
      return {team:tab(T[0]),mvp:tab(T[1]),aw}})()""")
def sc(g,t,s): return ('scores/%s__%s'%(g,t), {'id':'%s__%s'%(g,t),'game':g,'team':t,'score':s,'t':'2026-12-01T09:00:00Z'})
def rv(fr,to,total,game='D4-P',ok=None,by='lead',t='2026-12-04T09:00:00Z'):
    i='%s__%s__%s'%(game,fr,to); return ('reviews/'+i, {'id':i,'game':game,'from':fr,'to':to,'by':by,'scores':[total],'total':total,'max':75,'finding':'','why':[],'t':t,'ok':ok})
def mv(n,team,name,pts,act='Led the defence',void=False): return ('mvp/m%d'%n, {'id':'m%d'%n,'team':team,'name':name,'act':act,'pts':pts,'t':'2026-12-02T10:%02d:00Z'%(n%60),'void':void})
