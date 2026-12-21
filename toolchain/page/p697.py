#!/usr/bin/env python3
"""v697 (Jacques, 3 Dec 2026 08:41, live with the TAs: 'the application is constantly trying to back up and save. The icons in the
   panel appear to be flashing'): a member machine no longer saves and redraws in a loop.
   THE FAULT (in the page since the member sandbox was built; measured on v696 with nobody touching anything: one member machine
   made 17 saves and 17 full redraws in 20 seconds; a lead machine 0):
     a member machine listens to the collection prop (the sandboxes of every team). On EVERY change there it drew its whole
     project view again (renderBuild). Drawing the canvas saves it (bRedraw -> bSave -> bPush), and bPush wrote the sandbox to
     prop/<team>__<dev> with a new time, which is a change in prop: so the machine answered its own save, about every 1.2 s, for
     ever, and every other member machine of every team redrew on each of those saves too.
   THE FIX:
   (1) bPush, sandbox branch: a sandbox that is the same as the one this machine last sent is not sent again (compared without the
       time). A refused save is forgotten, so the next save tries again, as before.
   (2) tmPropsSub: a machine redraws from this listener only when what it shows has changed: a member, when the lead's verdict on
       ITS OWN proposal changes; the lead's Proposals list, when a proposal or a verdict of ITS team changes; an opened proposal,
       when a verdict of its team changes. Before: on every save of every sandbox of every team.
   (3) the lead's verdicts ('Mark seen', 'Adopt') are written to propst/<team>__<dev> (unchanged) but were read from the
       collection prop, where they never are: no member was ever told 'seen by the lead' or 'adopted by the lead', and 'Mark seen'
       changed nothing on the lead's list. They are now read from the collection propst (one new listener, same roles as the
       existing one, closed with it).
   (4) bBoardSub (the listener on the teams' saved projects, opened by any view that is not the own canvas): while the lead had a
       member's proposal OPEN, every save of ANY team's project replaced the opened proposal by the lead's own team project
       (bTeamView is shared by both views) and drew the view again: the picture became the team project, the 'Adopt' button lost
       the member's machine and did nothing, and its 'click again' was reset. Found 3 Dec while taking the pictures for v697.
       Now this listener leaves the lead's Proposals list and an opened proposal alone.
   (5) same listener, a view of ONE team's project ('Our project, read-only' of a member or a TA, 'View a team' of the trainer): it
       was drawn again on every save of every team's lead. Now only when the saved project of the team on the screen has changed
       (compared without the time). My addition, the same flashing as (2) on other screens; to be confirmed by Jacques.
   Nothing else changes: no new button, no new write, no new document, no text, no Japanese entry.
   usage: p697.py v696.html v697.html [version]"""
import sys
src, dst = sys.argv[1:3]; V = sys.argv[3] if len(sys.argv) > 3 else 'v697'
s = open(src, encoding='utf8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, f'{c} != {n} :: {a[:100]}'; s = s.replace(a, b)

# ---- (1) the sandbox is sent only when it has changed
rep("BDB.doc('prop/' + bTeam + '__' + DEV).set(pd).then(() => bStatus('Backed up as your sandbox'), () => bStatus('Sandbox not backed up yet; will retry')); return; }",
    "const sg = JSON.stringify(Object.assign({}, pd, { updated:'' })); if (sg === bPush.sg) return; /* v697: the same sandbox as the one last sent is not sent again: sending it made this machine, and every member machine of every team, draw the view again, which saved it again, about every 1.2 s for ever */ bPush.sg = sg; BDB.doc('prop/' + bTeam + '__' + DEV).set(pd).then(() => bStatus('Backed up as your sandbox'), () => { if (bPush.sg === sg) bPush.sg = ''; bStatus('Sandbox not backed up yet; will retry'); }); return; }")

# ---- (2) + (3) the proposals listener: redraw only when what this machine shows has changed; the verdicts are read where they are written
rep("""  function tmPropsSub(){ if (TM.punsub) { try { TM.punsub(); } catch(e) {} TM.punsub = null; } TM.props = null; TM.pst = null; if (!BDB || !bTeam) return; const r = tmRole(); if (r !== 'lead' && r !== 'member' && r !== 'trainer' && r !== 'ta') return;
    try { TM.punsub = BDB.collection('prop').onSnapshot(snap => { const all = snap.docs.map(x => x.data()).filter(Boolean); TM.props = all.filter(d => d && d.team === bTeam && d.kind === 'prop'); TM.pst = Object.fromEntries(all.filter(d => d && d.team === bTeam && d.kind === 'propst').map(d => [d.dev, d])); if (state.mode === 'build' && (bView === 'props' || bView === 'prop' || tmIsMember())) renderBuild(); }, () => { TM.punsub = null; }); } catch(e) { TM.punsub = null; } }""",
    """  function tmPropsSub(){ if (TM.punsub) { try { TM.punsub(); } catch(e) {} TM.punsub = null; } if (TM.pvunsub) { try { TM.pvunsub(); } catch(e) {} TM.pvunsub = null; } TM.props = null; TM.pst = null; TM.psig = { m:'', p:'[]', l:'-' }; if (!BDB || !bTeam) return; const r = tmRole(); if (r !== 'lead' && r !== 'member' && r !== 'trainer' && r !== 'ta') return;
    /* v697: draw again only when what this machine shows has changed. m: the lead's verdict on this machine's own proposal (a member's line); p: the verdicts of this team (an opened proposal); l: the proposals and verdicts of this team (the lead's list). Before v697 a member machine drew its whole view again on every save of every sandbox of every team, and drawing saved its own sandbox: a loop */
    const draw = () => { const P0 = TM.pst || {}, vs = Object.keys(P0).sort().map(k => [k, P0[k].status, P0[k].at]), mine = P0[DEV], o = TM.psig || {}, n = { m:mine ? mine.status + '|' + mine.at : '', p:JSON.stringify(vs), l:JSON.stringify([(TM.props || []).map(d => [d.dev, d.updated, d.status, d.at, d.who, d.note]).sort(), vs]) }; TM.psig = n; if (state.mode === 'build' && (bView === 'props' ? n.l !== o.l : bView === 'prop' ? n.p !== o.p : (tmIsMember() && n.m !== o.m))) renderBuild(); };
    try { TM.punsub = BDB.collection('prop').onSnapshot(snap => { TM.props = snap.docs.map(x => x.data()).filter(d => d && d.team === bTeam && d.kind === 'prop'); draw(); }, () => { TM.punsub = null; }); } catch(e) { TM.punsub = null; }
    try { TM.pvunsub = BDB.collection('propst').onSnapshot(snap => { TM.pst = Object.fromEntries(snap.docs.map(x => x.data()).filter(d => d && d.team === bTeam && d.kind === 'propst').map(d => [d.dev, d])); draw(); }, () => { TM.pvunsub = null; }); } catch(e) { TM.pvunsub = null; } /* v697: the lead's verdicts are written to propst/<team>__<dev>; they were read from the collection prop, where they never are */ }""")

# ---- (4) + (5) the listener on the teams' saved projects
rep("bBoard = snap.docs.map(d => d.data()).filter(d => d && !d.kind); if (bTeamView && !(bView === 'rvteam' && rvGame() === 'D4-P')) bTeamView = bBoard.find(d => d.team === bTeamView.team) || bTeamView; if (state.mode === 'build' && bView !== 'canvas') renderBuild(); }, () => { bUnsub = null; }); }",
    "bBoard = snap.docs.map(d => d.data()).filter(d => d && !d.kind); if (bView === 'props' || bView === 'prop') return; /* v697: the lead's Proposals list and an opened proposal do not come from this collection. Before, every save of any team's project replaced the opened proposal (bTeamView) by the team's own project and drew the view again: 'Adopt' then had no machine to adopt and did nothing */ if (bTeamView && !(bView === 'rvteam' && rvGame() === 'D4-P')) { const nx = bBoard.find(d => d.team === bTeamView.team) || bTeamView, sg = (d) => JSON.stringify(Object.assign({}, d, { updated:'' })), same = bView === 'team' && sg(nx) === sg(bTeamView); bTeamView = nx; if (same) return; /* v697: one team's project on the screen is drawn again only when that team's saved project has changed, not on every save of every team */ } if (state.mode === 'build' && bView !== 'canvas') renderBuild(); }, () => { bUnsub = null; }); }")

rep('>v696</span>', '>' + V + '</span>'); rep('<!-- build v696 -->', '<!-- build ' + V + ' -->')
open(dst, 'w', encoding='utf8').write(s); print('ok', len(s))
