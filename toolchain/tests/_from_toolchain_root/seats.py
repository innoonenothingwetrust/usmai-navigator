"""seats.py: several seats on one shared store (19 Nov 2026). Each seat is its own browser context (own localStorage = own machine); the artifact database is replaced by a store held here in Python and pushed to every seat, so a write by one seat reaches the others' onSnapshot listeners.
This simulates the sharing logic of the page, not Anthropic's storage or its access rules."""
import json, os
from playwright.sync_api import sync_playwright
NAV=os.environ.get('NAV_HTML','/home/claude/site/index.html')
JS=r'''(()=>{let N0=null;try{if(typeof window.name==='string'&&window.name.startsWith('S0:'))N0=JSON.parse(window.name.slice(3))}catch(e){};const S=window.__S=(N0||window.__S0||__INIT__),L=[],D={};const snap=c=>({docs:Object.entries(S).filter(([k])=>k.startsWith(c+'/')).map(([k,v])=>({id:k.slice(c.length+1),data:()=>v}))});
 const fire=(p)=>{L.forEach(f=>{try{f()}catch(e){}});(D[p]||[]).forEach(f=>{try{f({exists:!!S[p],data:()=>S[p]})}catch(e){}})};
 window.__dbrecv=(p,j)=>{S[p]=JSON.parse(j);fire(p)};
 const db={doc:p=>({set:o=>{if(window.__FAILSET&&window.__FAILSET.test(p))return Promise.reject(new Error('write refused'));S[p]=JSON.parse(JSON.stringify(o));fire(p);try{window.__dbset(p,JSON.stringify(o))}catch(e){};return Promise.resolve()},get:()=>Promise.resolve({exists:!!S[p],data:()=>S[p]}),onSnapshot:f=>{(D[p]=D[p]||[]).push(f);setTimeout(()=>f({exists:!!S[p],data:()=>S[p]}),0);return()=>{D[p]=(D[p]||[]).filter(x=>x!==f)}}}),collection:c=>({get:()=>Promise.resolve(snap(c)),onSnapshot:(f)=>{const g=()=>f(snap(c));L.push(g);setTimeout(g,0);return()=>{}}})};
 window.claude={use:k=>k==='user'?Promise.resolve({isOwner:()=>Promise.resolve(__OWNER__),id:()=>Promise.resolve(__UID__),profiles:(ids)=>Promise.resolve(Object.fromEntries(ids.map(i=>[i,{name:(window.__PN||{})[i]||''}])))}):k==='db'?Promise.resolve(db):k==='downloads'?Promise.resolve({save:(o)=>{window.__DL=o;return Promise.resolve()}}):Promise.resolve({})};})()'''
class Room:
    def __init__(self,p): self.b=p.chromium.launch(); self.store={}; self.seats=[]; self.writes=[]; self.q=[]
    def seat(self,name,owner=False,w=1440,h=900,h0='',uid=None,cx=None,who=None):
        # v678: a team machine with a team and no name is held in its Team window; the harness names every machine unless who='' is asked
        who=('M-'+name if (not owner and os.environ.get('AUTONAME','1')!='0') else '') if who is None else who
        cx=cx or self.b.new_context(viewport={'width':w,'height':h}); pg=cx.new_page(); pg.errs=[]; pg.name=name; pg.cx=cx
        def on_set(source,p,j): self.store[p]=json.loads(j); self.writes.append((getattr(source['page'],'name',name),p)); self.q.append((source['page'],p,j))
        try: cx.expose_binding('__dbset',on_set)
        except Exception: pass
        pg.add_init_script(JS.replace('__INIT__',json.dumps(self.store)).replace('__OWNER__','true' if owner else 'false').replace('__UID__',json.dumps(uid if uid is not None else 'u_'+name)))
        pg.route("**fonts.g**",lambda r:r.abort()); pg.on('pageerror',lambda e:pg.errs.append(str(e)[:160])); pg.on('dialog',lambda d:d.accept())
        pg.goto('file://'+NAV+h0,wait_until='commit',timeout=60000); pg.wait_for_timeout(3500); 
        if who: pg.evaluate("(w)=>{try{ if(!localStorage.getItem('usm-me')) localStorage.setItem('usm-me',w) }catch(e){}}",who)   # set on the live page: touching localStorage in an init script made Chromium hand the page a fresh storage now and then
        self.seats.append(pg); return pg
    def sync(self,ms=500,rounds=6):
        # deliver queued writes to the other seats, then let them react; repeat while reactions write again
        for _ in range(rounds):
            for s in self.seats: s.wait_for_timeout(60)
            q,self.q=self.q,[]
            if not q: break
            for src,p,j in q:
                for s in self.seats:
                    if s is not src: s.evaluate("([p,j])=>window.__dbrecv&&window.__dbrecv(p,j)",[p,j])
        for s in self.seats: s.wait_for_timeout(ms//len(self.seats)+50)
    def reload(self,pg,h=None):
        pg.add_init_script("window.__S0="+json.dumps(self.store)+";")   # the store as it is now, for the page that starts again
        if h is not None: pg.goto('file://'+NAV+h,wait_until='commit')
        try: pg.evaluate("(j)=>{window.name='S0:'+j}",json.dumps(self.store))   # 30 Nov 2026: the page that starts again reads the store as it is NOW from its first instant (window.name survives a reload); before, it saw the store of the day the seat was made for 1.2 s
        except Exception: pass
        pg.reload(wait_until='commit'); pg.wait_for_timeout(1200)
        for k,v in list(self.store.items()): pg.evaluate("([p,j])=>window.__dbrecv&&window.__dbrecv(p,j)",[k,json.dumps(v)])   # the page starts again: give it the store as it is now
        pg.wait_for_timeout(2300); self.sync()
    def close(self): self.b.close()
def status(pg): return pg.evaluate("(document.getElementById('tm-hud')||document.querySelector('.tm-hud,[data-tm-hud]')||{}).innerText||''").replace('\n',' ').strip()
