#!/usr/bin/env python3
"""v705 (Jacques, Monday 7 Dec 2026, 09:37, on the Issues list of his project, v704 on the screen):
   "A challenge in interacting with the issues panel. I open one up, I respond, it does the action and closes back up. I have to
    refind it, reopen it. So when you're working with one entity with multiple things to do, make sure that stays open."
   usage: p705.py IN OUT      IN = proj/v704.html (published 7 Dec), OUT = proj/v705.html

   WHAT HAPPENED (v704 and before). A line of the Issues list is open (its "Do:" and its buttons shown) when it is the line that was
   clicked, or when its icon is the one selected on the canvas. An action that places a NEW icon selects that new icon, so that it can
   be named: the line that was being worked on closes, and the list goes to the line of the new icon. His case: a Value Asset with no
   component has three things to do on one line ("+ Add Value Code", "+ Add Value Data", "+ Add Value Hardware"); after each, the
   asset's line closed and had to be found and clicked again. The same after "Enable it with: + a new Value Asset" on a process that
   also has no operator.

   NOW. The icon whose line you acted on stays open in the list, with every line it still has, while it has something left to fix:
     - the action is taken in the list (a button under a line, or a choice in its "pick" box);
     - after it, every line of that icon is open; the line you were on, if it is still there, stays at the same place in the panel
       (the list does not go to the line of the new icon); when that line is done and the icon has another one, the list goes to
       that one if it is out of view, as it always did for the selected icon;
     - it ends when the icon has nothing left to fix, or as soon as you select anything else: another line, "Next issue", another
       icon or arrow on the canvas, or Deselect. From then on the list behaves exactly as in v704.
   HOW. One value held in memory with the list's other view state (BD.issPin: the icon, and the selection the action left), never
   saved, never sent. bIssKeep() wraps the two existing entries of an action (bIssDo, bIssApply); bIssHtml opens the lines of that
   icon; bLeftRender keeps the place of the line. No new button, no new text (the dictionary is untouched), no new stored value,
   no database operation. The version."""
import sys, json, re
IN, OUT = sys.argv[1], sys.argv[2]
s = open(IN, encoding='utf8').read(); assert '<!-- build v704 -->' in s and 'bIssKeep' not in s and 'issPin' not in s and 'data-bd-pin' not in s and 'gFindNode' in s
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, f'{c} != {n} :: {a[:110]}'; s = s.replace(a, b)

# ---- 1. bIssHtml: which lines are open -------------------------------------------------------------------------------------------
rep("isCur = (x) => cur ? cur === x.ids.join(',') : (selId != null && x.ids[0] === selId);",
    "isCur = (x) => cur ? cur === x.ids.join(',') : (selId != null && x.ids[0] === selId);\n"
    "    /* v705 (Jacques, 7 Dec 2026: 'I open one up, I respond, it does the action and closes back up. I have to refind it, reopen it. So when you're working with one entity with multiple things to do, make sure that stays open'): the icon whose line an action was taken on (bIssKeep) keeps every line it still has open, while the selection is the one that action left. Anything else selected (a line, Next issue, an icon, Deselect), or nothing left to fix on it, ends it */\n"
    "    if (BD.issPin && !BD.issPin.pend && (BD.hl || (BD.sel || null) !== BD.issPin.sel || !all.some(x => x.n.id === BD.issPin.id))) BD.issPin = null; const pinId = BD.issPin ? BD.issPin.id : null, isPin = (x) => pinId != null && x.n.id === pinId, isOpen = (x) => isCur(x) || isPin(x);")
rep("""<li><button class="bd-issl${isCur(x) ? ' on' : ''}" type="button" data-bd-hl="${x.ids.join(',')}\"""",
    """<li><button class="bd-issl${isOpen(x) ? ' on' : ''}" type="button" data-bd-k="${x.k}"${isPin(x) ? ' data-bd-pin' : ''} data-bd-hl="${x.ids.join(',')}\"""")
rep("${(isCur(x) || G.length === 1 && L.length <= 3) ? bIssFixHtml(x) : ''}</li>", "${(isOpen(x) || G.length === 1 && L.length <= 3) ? bIssFixHtml(x) : ''}</li>")

# ---- 2. bLeftRender: the line that was worked on keeps its place ----------------------------------------------------------------------
rep("il.innerHTML = bIssHtml(); const on = il.querySelector('.bd-issl.on'); if (on && bLeftRender.follow) {",
    "il.innerHTML = bIssHtml(); /* v705: during an action taken in the list (bLeftRender.keep), the line it was taken on is put back where it was in the panel if it is still there: the list does not go to the line of a new icon. When that line is done, the list goes, as it always did for the selected icon, to the first line the icon still has. Afterwards, while that icon is kept open, the list stays where it is */ { const K = bLeftRender.keep, pl = K ? il.querySelector('.bd-issl[data-bd-pin][data-bd-k=\"' + K.k + '\"][data-bd-hl=\"' + K.hl + '\"]') : null; if (pl) { const sc = il.closest('aside, .bd-fspal') || il; sc.scrollTop += (pl.getBoundingClientRect().top - sc.getBoundingClientRect().top) - K.top; } if (pl || (!K && BD.issPin)) bLeftRender.follow = false; } const on = il.querySelector('.bd-issl.on[data-bd-pin]') || il.querySelector('.bd-issl.on'); if (on && bLeftRender.follow) {")

# ---- 3. bIssKeep: wraps an action taken in the list -----------------------------------------------------------------------------------
rep("  function bIssApply(k, id, val){ if (BD.frozen)",
    "  /* v705: an action taken under a line of the Issues list. el = the button or the pick box; run = the action as before (bIssDo, bIssApply). The icon of that line is noted before the action, with the place of the line in the panel; after the action it stays noted, with the selection the action left, if it still has something to fix. Held in memory only: bSave and the undo history write their own fields */\n"
    "  function bIssKeep(el, run){ const il = $('bdissl'), li = el && il && il.contains(el) ? el.closest('li') : null, b = li ? li.querySelector(':scope > .bd-issl') : null; if (!b || !b.dataset.bdHl) { run(); return; } const id = +b.dataset.bdHl.split(',')[0], sc = il.closest('aside, .bd-fspal') || il; BD.issPin = { id, pend:true }; bLeftRender.keep = { k:b.dataset.bdK || '', hl:b.dataset.bdHl, top:b.getBoundingClientRect().top - sc.getBoundingClientRect().top }; const was = bSnapStr(); try { run(); } finally { const K = bLeftRender.keep; bLeftRender.keep = null; /* an action that changed nothing (a frozen model) notes nothing */ BD.issPin = (BD.issPin && BD.issPin.pend && BD.issPin.id === id && bSnapStr() !== was && bIssues().some(x => x.n.id === id)) ? { id, sel:BD.sel || null } : null; /* the texts drawn after the action can still change the height of the lines on the next frame (in Japanese they are put in then): the line is put back at its place once those are in */ if (K && BD.issPin) { const again = () => { const l2 = $('bdissl'), pl = l2 && BD.issPin && BD.issPin.id === id && !bLeftRender.keep ? l2.querySelector('.bd-issl[data-bd-pin][data-bd-k=\"' + K.k + '\"][data-bd-hl=\"' + K.hl + '\"]') : null; if (!pl) return; const s2 = l2.closest('aside, .bd-fspal') || l2, d = (pl.getBoundingClientRect().top - s2.getBoundingClientRect().top) - K.top; if (d) s2.scrollTop += d; }; Promise.resolve().then(() => requestAnimationFrame(again)); requestAnimationFrame(() => requestAnimationFrame(again)); } } }\n"
    "  function bIssApply(k, id, val){ if (BD.frozen)")
rep("const [w, a, b] = idb.dataset.bdIssdo.split('|'); bIssDo(w, a, b); return; }", "const [w, a, b] = idb.dataset.bdIssdo.split('|'); bIssKeep(idb, () => bIssDo(w, a, b)); return; }")
rep("const [k, id] = e.target.dataset.bdIssfix.split('|'); bIssApply(k, id, e.target.value);", "const [k, id] = e.target.dataset.bdIssfix.split('|'), el = e.target, v = el.value; bIssKeep(el, () => bIssApply(k, id, v));", 2)

# ---- the number -------------------------------------------------------------------------------------------------------------------
rep('>v704</span>', '>v705</span>'); rep('<!-- build v704 -->', '<!-- build v705 -->')
print('counts', s.count('bIssKeep'), s.count('data-bd-pin'), s.count('issPin'), s.count('bLeftRender.keep')); assert (s.count('bIssKeep'), s.count('data-bd-pin'), s.count('issPin'), s.count('bLeftRender.keep')) == (5, 4, 16, 6)
open(OUT, 'w', encoding='utf8').write(s); print('written', OUT, len(s.encode('utf8')), 'bytes')
