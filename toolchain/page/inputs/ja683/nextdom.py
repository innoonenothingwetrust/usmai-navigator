import json,re,sys
s=open('/home/claude/proj/v686.html',encoding='utf8').read()
D=json.loads(re.search(r'<script id="data" type="application/json">(.*?)</script>',s,re.S).group(1)); P=D['paes']
i=s.find('  const J = {'); j=s.find('\n',i); J=json.loads(s[i+len('  const J = '):j].rstrip(';'))
import os
done=json.load(open('ja_pae.json')) if os.path.exists('ja_pae.json') else {}
order=[c['code'] if 'code' in c else c['id'] for c in D['chains']]
def todo(ch):
    out={}
    for f in ['gold','red','blue','orange']:
        out[f]=sorted(set(p[f] for p in P if p['chain']==ch and p[f] and p[f] not in J and p[f] not in done))
    return out
if len(sys.argv)==1:
    tot=0
    for ch in order:
        t=todo(ch); n=sum(len(v) for v in t.values()); w=sum(len(x.split()) for v in t.values() for x in v); tot+=n; print(ch,{k:len(v) for k,v in t.items()},n,w)
    print('total',tot)
else:
    ch,f=sys.argv[1:3]; t=todo(ch); json.dump(t,open(f'src_{ch}.json','w'),ensure_ascii=False,indent=0)
    for n,x in enumerate(t[f]): print(f'{n}|{x}')
