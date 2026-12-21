"""t_k679.py (v679): on the black background the relationship numbers and type codes are in their USM colour, the words are white; nothing changes on white; Japanese and back keep every text."""
import sys,os,re,json
sys.path.insert(0,'/home/claude/guide/capture'); os.chdir('/home/claude/guide/capture'); sys.argv=sys.argv[:1]+['__none__']
import c_1109 as C
from base import *
OKS=[]
def ok(n,c,i=''): OKS.append(bool(c)); print('PASS' if c else 'FAIL',n,'' if c else '-> '+str(i)[:600]); sys.stdout.flush()
COL={'r':'rgb(192, 0, 0)','b':'rgb(0, 0, 255)','g':'rgb(255, 192, 0)','o':'rgb(255, 153, 0)'}
Q="""()=>[...document.querySelectorAll('.usm-k')].filter(e=>{const r=e.getBoundingClientRect();return r.width>0}).map(e=>{const c=getComputedStyle(e);return [e.textContent.trim(),[...e.classList].find(x=>/^k-/.test(x)).slice(2),(e instanceof SVGElement)?c.fill:c.color,!!e.closest('.bd-e')]})"""
def theme(pg,t): pg.evaluate("(t)=>localStorage.setItem('usm-pae-explorer-theme',t)",t); pg.reload(wait_until='commit'); pg.wait_for_timeout(3500)
def graphV(pg):
    pg.evaluate("document.getElementById('m-graph').click()"); pg.wait_for_timeout(1200)
    pg.evaluate("(()=>{[...document.querySelectorAll('#gstart .layer-h')].forEach(h=>{if(h.getAttribute('aria-expanded')==='false')h.click()}); [...document.querySelectorAll('#gstart button')].find(b=>/Value-side target/.test(b.textContent)).click()})()"); pg.wait_for_timeout(1800)
def build(pg):
    pg.evaluate("location.hash='#build'"); pg.wait_for_timeout(1500); o=pg.evaluate("[...document.querySelectorAll('#bd-ex option')].map(o=>o.value).filter(Boolean)"); pg.select_option('#bd-ex',o[min(6,len(o)-1)]); pg.wait_for_timeout(2000)
with sync_playwright() as p:
    b,pg,errs=C.fresh(p,owner=True); theme(pg,'dark')
    VER=int(re.sub(r'\D','',pg.evaluate("document.getElementById('usm-ver').textContent")) or 0); W706=706<=VER<708; WHITE='rgb(255, 255, 255)'; W710=VER>=710; colk=lambda k: WHITE if (W710 and k[1]=='b' and re.match(r'[1-4]\.\d',k[0])) else COL[k[1]]   # v710 (Jacques, 7 Dec 2026, 13:47: 'blue numbers white', on black): a number of the blue family is white on black; the blue codes stay blue
    #   # v706 (Jacques, 7 Dec 2026, 10:57: 'Arrows are white across the board. Actions are white across the board'): on black the number in the words of an arrow of the canvas is white, like its action; every other number and code keeps its colour. v708 (12:11: 'the acronyms and the numbers should always be USM colors, and any arrow or action term white'): the number of an arrow is in its colour again, its action stays white
    graphV(pg); K=pg.evaluate(Q)
    fam=lambda t: 'grbo'[int(t[0])-1] if re.match(r'[1-4]\.\d',t) else ('r' if re.search(r'TV$',t.split('.')[0]) else 'o' if re.match(r'A[VRP]',t) else 'b' if t[0]=='S' else 'g')
    ok('Graph, V* node on black: the numbers of the description and of the list are tagged (2.1, 3.1, 3.6, 3.8.1, 4.1, 4.2 …)', {'2.1','3.1','3.6','3.8.1','3.9.1','4.1','4.2'}<=set(k[0] for k in K), sorted(set(k[0] for k in K))[:30])
    ok('…each in the colour of its family: 1.x gold, 2.x red, 3.x '+('white (from v710)' if W710 else 'blue')+', 4.x orange; codes by their side', K and all(k[1]==fam(k[0]) and k[2]==colk(k) for k in K) and (not W710 or any(k[2]==WHITE and k[0].startswith('3.') for k in K)), [k for k in K if not(k[1]==fam(k[0]) and k[2]==colk(k))][:6])
    words=pg.evaluate("[...document.querySelectorAll('p.lede .c-blue, p.lede .c-red')].filter(e=>!e.classList.contains('usm-k')).map(e=>[e.textContent,getComputedStyle(e).color,e.classList.contains('c-red')])")
    # v709 (Jacques, 7 Dec 2026, 12:14: 'red everywhere': yes; 12:11: 'any arrow or action term white'): on black a red name is red; the action terms (threatens ...) and the blue words stay white
    ACT709=re.compile(r'^(threatens|threatened|protects|protected|resources|resourced|secures|secured|detects|detected|corrects|corrected|validates|reports|creates value)$',re.I)
    wantw=lambda w: 'rgb(192, 0, 0)' if (VER>=709 and w[2] and not ACT709.match(w[0])) else 'rgb(255, 255, 255)'
    ok('the words beside them: the action terms and the blue words stay white (threatens, protects, secures, detects …)'+('; the red names are red (from v709)' if VER>=709 else '; the red names too'), words and all(w[1]==wantw(w) for w in words) and any(ACT709.match(w[0]) for w in words), [w for w in words if w[1]!=wantw(w)][:6])
    txt_dark=pg.inner_text('main')
    build(pg); K=pg.evaluate(Q); labs=[k for k in K if re.match(r'[1-4]\.\d',k[0])]; codes=[k for k in K if not re.match(r'[1-4]\.\d',k[0])]
    want=lambda k: WHITE if (W706 and k[3]) else colk(k)
    ok('Build on black: the number of every readout line, and the code under each red or blue icon, in its colour; the number of an arrow label '+('white (v706 and v707)' if W706 else 'in its colour too'), len(labs)>=10 and len(codes)>=8 and all(k[2]==want(k) for k in K) and (not W706 or any(k[3] for k in K)), (len(labs),len(codes),[k for k in K if k[2]!=want(k)][:5]))
    lab=pg.evaluate("[...document.querySelectorAll('#bdsvg .bd-lt')].map(t=>[t.textContent, getComputedStyle(t).fill, t.querySelector('.usm-k')?getComputedStyle(t.querySelector('.usm-k')).fill:''])")
    ok('an arrow label reads as before ("3.6 Secure"): its word white, its number '+('white too (v706 and v707)' if W706 else 'white (a blue number, from v710)' if W710 else 'coloured'), any(l[0].startswith('3.6 Secure') and l[1]=='rgb(255, 255, 255)' and l[2]==(WHITE if (W706 or W710) else COL['b']) for l in lab), lab[:5])
    inside=pg.evaluate("[...document.querySelectorAll('#bdsvg .bd-nt.bd-in')].filter(t=>t.classList.contains('usm-k')).length")
    ok('the code written inside a solid icon is left as it is', inside==0, inside)
    # Japanese and back: every phrase is translated, and comes back
    en=pg.evaluate("[...document.querySelectorAll('#bdsvg .bd-lt')].map(t=>t.textContent)")
    pg.evaluate("document.getElementById('langbtn').click()"); pg.wait_for_timeout(2200)
    ja=pg.evaluate("[...document.querySelectorAll('#bdsvg .bd-lt')].map(t=>[t.textContent, !!t.querySelector('.usm-k')])")
    ok('Japanese: the arrow labels are translated whole ("3.6 セキュリティを確保する") and their number is coloured', any('3.6 セキュリティを確保する' in l[0] and l[1] for l in ja) and not any(re.search(r'[A-Za-z]{4,}',l[0]) for l in ja), ja[:6])
    pg.evaluate("document.getElementById('langbtn').click()"); pg.wait_for_timeout(2200)
    en2=pg.evaluate("[...document.querySelectorAll('#bdsvg .bd-lt')].map(t=>t.textContent)")
    ok('back to English: the same labels as before, none left in Japanese', en2==en, (en[:4],en2[:4]))
    pg.evaluate("location.hash='#PAE-IA-0008'"); pg.wait_for_timeout(1500); pae_d=pg.inner_text('main')
    # white background: nothing changes
    theme(pg,'light'); pg.evaluate("location.hash='#PAE-IA-0008'"); pg.wait_for_timeout(1700); pae_l=pg.inner_text('main')
    ok('the PAE page reads the same on both backgrounds (no text lost or doubled)', pae_d==pae_l, (len(pae_d),len(pae_l)))
    rel=pg.evaluate("[...document.querySelectorAll('.el .rel .usm-k')].map(e=>getComputedStyle(e).color)")
    ok('white background: the tagged numbers take no colour of their own (the page looks as before)', rel and all(c==pg.evaluate("getComputedStyle(document.querySelector('.el .rel')).color") for c in rel), rel[:4])
    graphV(pg); txt_light=pg.inner_text('main'); ok('the Graph page reads the same on both backgrounds', txt_dark==txt_light, (len(txt_dark),len(txt_light)))
    # BIA scores are not relationship numbers
    theme(pg,'dark'); pg.evaluate("document.getElementById('m-bia').click()"); pg.wait_for_timeout(900); pg.select_option('[data-wkx=\"pick\"]','bank|3'); pg.wait_for_timeout(1500)
    pg.evaluate("(()=>{const e=[...document.querySelectorAll('[data-bia-step]')].find(x=>x.textContent.trim().startsWith('A2'));e&&e.click()})()"); pg.wait_for_timeout(1200)
    bad=pg.evaluate("[...document.querySelectorAll('table .usm-k, .bia-t .usm-k')].map(e=>e.textContent).slice(0,8)")
    ok('BIA: scores such as 3.4 in the tables are not taken for relationship numbers', not bad, bad)
    ok('no page error', not errs, errs[:3]); b.close()
print(f"\n{sum(OKS)}/{len(OKS)}"); sys.exit(0 if all(OKS) else 1)
