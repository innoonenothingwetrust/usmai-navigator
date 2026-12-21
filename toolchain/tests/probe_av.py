import sys,os,collections; sys.path.insert(0,'/home/claude/guide/capture'); os.chdir('/home/claude/guide/capture'); sys.argv=sys.argv[:1]+['__none__']
import c_1109 as C
from base import *
JS="""(()=>{const out={};const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode()){const v=n.nodeValue;if(!/\\b(VER|REP)\\b/.test(v))continue;const p=n.parentElement;if(p.closest('script,style,#data'))continue;const exact=/^(VER|REP)$/.test(v.trim());const k=(exact?'EXACT ':'INSIDE ')+p.tagName+'.'+String(p.className.baseVal??p.className).split(' ')[0]+' < '+(p.parentElement?p.parentElement.tagName+'.'+String(p.parentElement.className.baseVal??p.parentElement.className).split(' ')[0]:'');out[k]=out[k]||[0,v.trim().slice(0,70)];out[k][0]++}
const at={};document.querySelectorAll('[title],[aria-label]').forEach(e=>{for(const a of ['title','aria-label']){const v=e.getAttribute(a)||'';if(/\\b(VER|REP)\\b/.test(v))at[a+' '+e.tagName+'.'+String(e.className.baseVal??e.className).split(' ')[0]]=v.slice(0,70)}});return [out,at]})()"""
with sync_playwright() as p:
    b,pg,errs=C.fresh(p,owner=True,w=1600,h=1000)
    def dump(name):
        o,a=pg.evaluate(JS); print('==',name)
        for k,v in o.items(): print('  ',k,v)
        for k,v in a.items(): print('   ATTR',k,'|',v)
    C.open_project(pg); pg.select_option('.bd-exf select','bank|3'); pg.wait_for_timeout(1500); dump('project example')
    n=pg.evaluate("[...document.querySelectorAll('#bdsvg .bd-n')].findIndex(g=>g.querySelector('.bd-nt').textContent.trim()==='VER')")
    pg.evaluate("(i)=>{const g=document.querySelectorAll('#bdsvg .bd-n')[i];g.dispatchEvent(new MouseEvent('mousedown',{bubbles:true}));g.dispatchEvent(new MouseEvent('mouseup',{bubbles:true}));g.dispatchEvent(new MouseEvent('click',{bubbles:true}))}",n); pg.wait_for_timeout(700); dump('VER selected')
    pg.evaluate("document.getElementById('bd-chkpill')?.click()"); pg.wait_for_timeout(600); dump('check view')
    pg.goto('about:blank'); pg.goto('file://'+NAV+'#PAE-IA-0008',wait_until='commit'); pg.wait_for_timeout(3000); dump('PAE page')
    pg.evaluate("document.querySelector('.keybtn, #usmkey, [data-key]')?.click()"); pg.wait_for_timeout(500)
    print(errs[:2]); b.close()
