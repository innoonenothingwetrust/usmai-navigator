"""t_acct.py (v641): the team by account. The trainer assigns an account to a team; the account is on that team in every browser, with no code."""
import sys,re; sys.path.insert(0,'/home/claude/tests')
from seats import *
OKS=[]
def ok(n,c,i=''): OKS.append(bool(c)); print('PASS' if c else 'FAIL',n,'' if c else '-> '+str(i)[:600]); sys.stdout.flush()
st=lambda pg: pg.evaluate("document.getElementById('tmhud').innerText").replace('\n',' ').replace(' ⌄','')
def pop(pg):
    if not pg.evaluate("!!document.getElementById('tmpop')"): pg.evaluate("document.getElementById('tmhud').click()"); pg.wait_for_timeout(600)
    return pg.evaluate("document.getElementById('tmpop').innerText")
def unpop(pg): pg.evaluate("document.querySelector('[data-tmpop-x]')?.click()"); pg.wait_for_timeout(200)
with sync_playwright() as p:
    R=Room(p); tr=R.seat('trainer',owner=True,uid='u_owner'); a=R.seat('A',uid='u_acct_one')
    def pick(pg,t): pop(pg); pg.select_option('#wb-team',t); pg.wait_for_timeout(900); R.sync(); R.sync(); unpop(pg)
    def accts(): pop(tr); tr.evaluate("document.querySelectorAll('#tmpop .tm-roster details.tm-grp').forEach(d=>d.open=true)"); tr.wait_for_timeout(300); return tr.evaluate("[...document.querySelectorAll('[data-tm-acct]')].map(s=>[s.getAttribute('data-tm-acct'), s.closest('label').querySelector('span').textContent, s.options[0].textContent, s.value])")
    def assign(uid,t): accts(); tr.select_option('[data-tm-acct="%s"]'%uid,t); tr.wait_for_timeout(700); R.sync(); R.sync()
    pick(a,'T2'); ok('the account chooses the wrong team in its browser: Team 2', st(a).startswith('Team 2'), st(a))
    ac=accts(); print('   Accounts on the trainer panel:',ac)
    ok('the trainer sees the account, with what it chose', len(ac)==1 and ac[0][0]=='u_acct_one' and 'chose Team 2' in ac[0][2] and ac[0][3]=='', ac)
    code=(re.search(r'#[A-Z0-9]{4}',ac[0][1]) or re.search('x','x')).group(0); ok('the account is shown by a four-letter mark, the same on its own Team box', re.match(r'^#[A-Z0-9]{4}$',code) and code in pop(a), (code,pop(a)[:300])); unpop(a)
    ok('no name and no e-mail is stored: only the opaque id', 'u_acct_one' in json.dumps(R.store) and '@' not in json.dumps(R.store), '')
    assign('u_acct_one','T1'); print('   A after the trainer assigns Team 1:',st(a))
    ok('the trainer assigns the account to Team 1: its seat changes at once, with no code', st(a).startswith('Team 1'), st(a))
    t=pop(a); ok('the seat says the team is set by the trainer and offers no "Change team"', 'Set by the trainer for this account' in t and 'Change team' not in t and a.evaluate("document.getElementById('wb-team').disabled"), t[:300]); unpop(a)
    R.reload(a); ok('after a reload: still Team 1', st(a).startswith('Team 1'), st(a))
    # the same account in another browser: on its team without choosing
    a2=R.seat('A-other-browser',uid='u_acct_one'); R.sync(); R.sync(); print('   same account, new browser:',st(a2))
    ok('the same account in another browser is on Team 1 without choosing', st(a2).startswith('Team 1'), st(a2))
    # another account in the FIRST browser (the mistake of yesterday): it inherits the browser's team, then the trainer moves it
    b=R.seat('B-same-browser',uid='u_acct_two',cx=a.cx); R.sync(); R.sync(); sb0=st(b); print('   second account in the first browser, before:',sb0)
    ac=accts(); ok('a second account opened in the same browser appears on the trainer panel', any(x[0]=='u_acct_two' for x in ac), ac)
    assign('u_acct_two','T3'); print('   after the trainer assigns Team 3:',st(b)); ok('the trainer moves it to Team 3: done at once', st(b).startswith('Team 3'), st(b))
    R.reload(a); R.sync(); ok('the first account, back in that same browser, is still Team 1 (the account decides, not the browser)', st(a).startswith('Team 1'), st(a))
    R.reload(b); R.sync(); ok('and the second account is still Team 3', st(b).startswith('Team 3'), st(b))
    # roles and saving after an assignment
    roles=sorted([st(x).split(' · ')[1] for x in (a,a2)]); ok('two machines of one account on Team 1: one lead, one member', roles==['lead','member'], [st(a),st(a2)])
    ok('the trainer is not touched by the map', st(tr)=='Trainer · shared ✓', st(tr))
    # un-assign: back to the browser rule, with the code
    assign('u_acct_one',''); t=pop(a2); ok('v651 un-assigned: the seat keeps its team and is free to change it, with no code', st(a2).startswith('Team 1') and 'Change team' not in t and not a2.evaluate("document.getElementById('wb-team').disabled"), (st(a2),t[:200])); unpop(a2)
    ok('the map in the shared store holds only the second account', (R.store['wb/_names'].get('_acct') or {})=={'u_acct_two':'T3'}, R.store['wb/_names'])
    # a seat with no account id (signed out / not given): unchanged behaviour
    z=R.seat('Z',uid=''); pick(z,'T4'); ok('v651 a seat with no account id chooses its team and is not locked', st(z).startswith('Team 4') and 'Change team' not in pop(z) and not z.evaluate("document.getElementById('wb-team').disabled"), st(z))
    ok('no page error on any seat', not any(s.errs for s in R.seats), [(s.name,s.errs[:2]) for s in R.seats if s.errs]); R.close()
print('SUMMARY',sum(OKS),'of',len(OKS))
