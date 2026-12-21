"""linediff.py A.html B.html: the changed lines (a line of A that reads differently in B) and the added lines, in the numbering of B;
the same pairing as the update scripts. Prints each with its first 150 characters."""
import sys, difflib
def linediff(A, B):
    la, lb = A.split('\n'), B.split('\n'); CH, AD = [], []
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, la, lb, autojunk=False).get_opcodes():
        if tag == 'equal': continue
        assert tag in ('replace', 'insert'), tag
        old = la[i1:i2]; new = list(range(j1, j2))
        for o in old:
            k = next((j for j in new if lb[j].strip() == o.strip()), None)
            if k is None: k = next((j for j in new if lb[j].lstrip()[:40] == o.lstrip()[:40]), new[0])
            CH.append(k + 1); new.remove(k)
        AD += [j + 1 for j in new]
    WS = [k for k in CH if any(lb[k - 1].strip() == o.strip() and lb[k - 1] != o for o in la)]
    return la, lb, CH, AD, WS
if __name__ == '__main__':
    A = open(sys.argv[1], encoding='utf8').read(); B = open(sys.argv[2], encoding='utf8').read()
    la, lb, CH, AD, WS = linediff(A, B)
    print(len(la), '->', len(lb), '· changed', len(CH), CH, '· added', len(AD), AD, '· indentation only', WS)
    for k in sorted(CH + AD): print(('C' if k in CH else 'A'), k, '|', lb[k - 1].strip()[:150])
