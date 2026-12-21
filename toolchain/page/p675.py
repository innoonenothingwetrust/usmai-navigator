#!/usr/bin/env python3
"""v675 (26 Nov 2026; found by the review in the one@ account): COMPLETE belongs to the machine that HOLDS the lead of its team.
   v674 accepted any machine that was not a member, a TA or the trainer; in a team whose lead is still unassigned ("no lead") every machine qualified.
   Now: only the lead machine (tmIsLead). A team with no lead is told to take the lead first. usage: p675.py v674.html v675.html"""
import sys, json
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, f'{c} != {n} :: {a[:90]}'; s = s.replace(a, b)
rep("function raceLead(){ return !!bTeam && !(typeof tmIsMember === 'function' && tmIsMember()) && !(typeof tmTA === 'function' && tmTA()) && !TM.owner; }",
    "function raceLead(){ return !!bTeam && typeof tmIsLead === 'function' && tmIsLead(); }\n  function raceNoLead(){ try { return !!bTeam && !TM.owner && !tmTA() && tmRole() === 'open'; } catch(e) { return false; } }")
rep("function raceStamp(doc){ if (!raceOn() || !bGame || bWork) return;", "function raceStamp(doc){ if (!raceOn() || !bGame || bWork || !raceLead()) return;")
rep(": on && !lead ? '<p class=\"gm-note race-msg\">Only the lead machine of the team calls COMPLETE; its canvas is the one that counts.</p>' : ''}",
    ": on && raceNoLead() ? '<p class=\"gm-note race-msg\"><i class=\"nx\">✗</i> Your team has no lead machine yet. One machine takes the lead in the Team window; its canvas is the one that counts.</p>' : on && !lead ? '<p class=\"gm-note race-msg\">Only the lead machine of the team calls COMPLETE; its canvas is the one that counts.</p>' : ''}")
ls = s.split('\n'); jl = [n for n, l in enumerate(ls) if l.startswith('  const J = {')][0]; J = json.loads(ls[jl][len('  const J = '):-1])
k = 'Your team has no lead machine yet. One machine takes the lead in the Team window; its canvas is the one that counts.'
assert k not in J; J[k] = 'チームにまだリードマシンがありません。1台がチームウィンドウでリードを取ります。カウントされるのはそのキャンバスです。'
ls[jl] = '  const J = ' + json.dumps(J, ensure_ascii=False) + ';'; s = '\n'.join(ls)
rep('<!-- build v674 -->', '<!-- build v675 -->')
open(dst, 'w', encoding='utf8').write(s); print('ok', len(s))
