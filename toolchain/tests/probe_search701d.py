"""probe_search701d.py OUTDIR: an existing threat-class page of the Threat Registry (its list is grouped by target): what colour are the group headings."""
import sys,json,re,os; sys.path.insert(0,'/home/claude/tests')
OUT=sys.argv[1]; sys.argv=sys.argv[:1]; os.makedirs(OUT,exist_ok=True)
from seats import *
with sync_playwright() as p:
    R=Room(p); pg=R.seat('trainer',owner=True,uid='u_owner',w=1440,h=900)
    pg.evaluate("document.getElementById('m-threats').click()"); pg.wait_for_timeout(900)
    b=pg.evaluate("(()=>{const b=document.querySelector('#classes [data-thr]:not([data-thr=\"\"])'); if(b){b.click(); return b.textContent.replace(/\\s+/g,' ').trim()} return null})()"); pg.wait_for_timeout(1200)
    print('threat class picked:',b)
    info=pg.evaluate("[...document.querySelectorAll('#detail .rg-h h5')].slice(0,4).map(h=>[h.textContent.trim(),getComputedStyle(h).color,h.className])")
    print('group headings and their colour:',info)
    print('heading of the list:',pg.evaluate("(document.getElementById('rg-h')||{}).textContent"))
    pg.evaluate("(document.getElementById('rg-h')||document.body).scrollIntoView({block:'start'})"); pg.wait_for_timeout(500)
    pg.screenshot(path=OUT+'/tr_threat_class_page_list.png')
    R.close()
