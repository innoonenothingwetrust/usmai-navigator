"""dict_tool.py: the Navigator's Japanese dictionary lives inside the page (const J = {...}; const P = [...];).
usage: dict_tool.py extract PAGE          -> J.json, P.json beside this script
       dict_tool.py embed PAGE OUT        -> PAGE with J.json / P.json re-embedded, written to OUT
       dict_tool.py check [PAGE]          -> rejected Japanese forms in J (and P) values; exit 1 if any
Rebuilt 17 Nov 2026 after the workspace loss; the page is the master copy of the dictionary."""
import sys, json, os, re
HERE=os.path.dirname(os.path.abspath(__file__))
def lines(s):
    PT='.map(([r, t]) => [new RegExp(r), t]);'
    ls=s.split('\n'); j=[n for n,l in enumerate(ls) if l.startswith('  const J = {')]; p=[n for n,l in enumerate(ls) if l.startswith('  const P = [')]
    assert len(j)==1 and len(p)==1 and p[0]==j[0]+1 and ls[p[0]].endswith(PT),(j,p); return ls,j[0],p[0]
def load(page):
    ls,j,p=lines(open(page,encoding='utf8').read())
    return json.loads(ls[j][len('  const J = '):-1]), json.loads(ls[p][len('  const P = '):-len(PTAIL)])
PTAIL='.map(([r, t]) => [new RegExp(r), t]);'
def dump(o): return json.dumps(o,ensure_ascii=False)
REJECT=['アシュアランス','正準','可能にする','型PAE','カバレッジ','分解','最下位','証拠','リスクアペタイト','残存リスク']
ALLOW={'フォレンジックと法的証拠開示':'legal discovery: the legal term'}
# 29 Nov 2026: in domain 17 (Forensics & Legal Discovery) and for digital evidence, 証拠 is the term (lexicon B030, ruling 8 Nov: 証拠の識別); 証跡 stays the evidence of a PAE.
FORENSIC=('デジタル証拠','証拠を適法に','どの証拠が存在','証拠保全の連続性','証拠の取り扱い')
import os as _os, json as _json
_fa=_os.path.join(_os.path.dirname(_os.path.abspath(__file__)),'forensic_allow.json')
FORENSIC_FULL=set(_json.load(open(_fa,encoding='utf8'))) if _os.path.exists(_fa) else set()  # the four lines of the PAEs of domain 17

def check(J,P):
    bad=[]
    for k,v in list(J.items())+[(a,b) for a,b in P]:
        for r in REJECT:
            if r in v and v not in ALLOW and not (r=='証拠' and (any(f in v for f in FORENSIC) or v in FORENSIC_FULL)): bad.append((r,k[:70],v[:90]))
    return bad
if __name__=='__main__':
    cmd=sys.argv[1]
    if cmd=='extract':
        J,P=load(sys.argv[2]); open(HERE+'/J.json','w',encoding='utf8').write(json.dumps(J,ensure_ascii=False,indent=0)); open(HERE+'/P.json','w',encoding='utf8').write(json.dumps(P,ensure_ascii=False,indent=0)); print(len(J),'entries',len(P),'patterns')
    elif cmd=='embed':
        s=open(sys.argv[2],encoding='utf8').read(); ls,j,p=lines(s)
        J=json.load(open(HERE+'/J.json',encoding='utf8')); P=json.load(open(HERE+'/P.json',encoding='utf8'))
        ls[j]='  const J = '+dump(J)+';'; ls[p]='  const P = '+dump(P)+PTAIL
        open(sys.argv[3],'w',encoding='utf8').write('\n'.join(ls)); print('embedded',len(J),len(P))
    elif cmd=='check':
        J,P=load(sys.argv[2]) if len(sys.argv)>2 else (json.load(open(HERE+'/J.json',encoding='utf8')),json.load(open(HERE+'/P.json',encoding='utf8')))
        bad=check(J,P); [print(b) for b in bad[:40]]; print(len(bad),'problems'); sys.exit(1 if bad else 0)
