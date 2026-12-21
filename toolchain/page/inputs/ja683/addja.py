import json,sys
ch=sys.argv[1]; src=json.load(open(f'src_{ch}.json')); done=json.load(open('ja_pae.json')); REJ=['アシュアランス','正準','可能にする','カバレッジ','分解','最下位','証拠','リスクアペタイト','残存リスク','コントロール','作業期間']
for f in sys.argv[2:]:
    ja=[l.strip() for l in open(f'{ch}_{f}.txt') if l.strip()]; assert len(ja)==len(src[f]),(f,len(ja),len(src[f]))
    for a,b in zip(src[f],ja): done[a]=b
    for i in (0,len(ja)//2,len(ja)-1): print(f,'|',src[f][i],'|',ja[i])
    bad=[x for x in ja if any(w in x for w in REJ)]; print(f,len(ja),'rejected words:',bad)
json.dump(done,open('ja_pae.json','w'),ensure_ascii=False,indent=0); print('total',len(done))
