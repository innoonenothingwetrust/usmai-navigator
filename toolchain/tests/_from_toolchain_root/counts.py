"""counts.py A.html B.html: the counts quoted in the course-copy update prompts, for two versions of the page."""
import sys, re
TOK = ['<button','<select','<input','<textarea','addEventListener','onSnapshot','.collection(','.get()','.doc(','.set(','.delete(','localStorage.setItem','setItem(','localStorage.getItem','removeItem','FileReader','fetch(','eval(','innerHTML','claude.use(','navigator.clipboard','setTimeout(','clearTimeout(','setInterval(','async function','await ','new Date(','JSON.stringify(','Object.assign(','renderBuild()','data-bd-rv=','data-fs=','data-rs=','GLYN(','GLYK(','GLYI(']
def counts(f):
    s = open(f, encoding='utf8').read(); return {t: s.count(t) for t in TOK}, s.count('\n') + 1
if __name__ == '__main__':
    a, la = counts(sys.argv[1]); b, lb = counts(sys.argv[2])
    print('lines', la, '->', lb)
    print('changed:', {t: (a[t], b[t]) for t in TOK if a[t] != b[t]} or 'none')
    print('unchanged:', ', '.join(f'{t} {b[t]}' for t in TOK if a[t] == b[t]))
