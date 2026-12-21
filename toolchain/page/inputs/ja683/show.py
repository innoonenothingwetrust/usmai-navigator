import json,sys,subprocess
ch=sys.argv[1]; subprocess.run(['python3','nextdom.py',ch,'gold'],capture_output=True)
d=json.load(open(f'src_{ch}.json'))
for f in ['gold','red','blue','orange']:
    print('=====',f,len(d[f]))
    for x in d[f]: print(x)
