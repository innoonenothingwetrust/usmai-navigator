import sys
new=open(sys.argv[1]).read(); old=open(sys.argv[2]).read(); M=sys.argv[3]; g='!window.__keep && '
anchor="if (state.mode !== 'theory' && state.mode !== 'manual') setMode(state.mode);"
for f in ['index.html','index_cap.html','index_live.html']+sys.argv[4:]:
    p='/home/claude/site/'+f; s=open(p).read(); i=s.find(old[:300]); j=s.find(M); assert i>=0 and j>i, f
    body=new
    if f=='index_cap.html': assert new.count(anchor)==1; body=new.replace(anchor, "if ("+g+anchor[4:])
    open(p,'w').write(s[:i]+body+s[j+len(M):])
print('swapped')
