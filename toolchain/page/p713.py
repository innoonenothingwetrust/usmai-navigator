#!/usr/bin/env python3
"""v713 — THE PUBLIC EDITION (Jacques, Saturday 19 Dec 2026, 13:19–13:48, white-paper chat: "these documents need to be uploaded in a
   generic navigator artifact ... extracted from the one we have ... all the appropriate copyright notices on the documents and on the
   tool, and one needs to decide whether the training modules would stay. I would think not."  13:46: "I'll go with your
   recommendations" — AGPL-3.0 for the code, CC BY-SA 4.0 in his name for the registry, attribution list for the sources, course
   features compiled out by a build switch, local storage instead of the shared store, published from his personal account.)
   usage: p713.py IN OUT      IN = v712.html (the built page of 8 Dec 2026), OUT = v713.html, the public edition

   ONE SWITCH, `PUB`, AT THE TOP OF THE MAIN SCRIPT. With it on:
   1. The shared store and the account are never opened (no window.claude.use('db'), no ('user')): the page runs "in this browser
      only", as it already did when tested without a store on 19 Dec; projects are saved in the browser and downloaded/loaded as files.
   2. The Team button (#tmhud), the mode Training (#m-games, #t-games) and the tab Training modules are not shown; the language and
      background buttons, which lived in the Team window, come back to the header (the rule that hid them is removed).
   3. setMode('games') goes to Theory; a #game-… link is ignored.
   4. Theory holds the four white papers only; its search covers the papers only.
   5. The project is no longer a "work period" in "days": its four steps are Step 1 · Value, Step 2 · Threat & risk,
      Step 3 · Protection & assurance, Step 4 · Present; the button reads "My project" (an example: "Example project").
   6. The use-case source line no longer names the ICSCoE one-pager.
   7. The © line in the header opens the notices of the public edition: copyright, CC BY-SA 4.0 for the registry, AGPL-3.0 for the
      software, and the attribution of the 21 sources.
   Nothing is deleted from the code: the course edition is this same page with PUB off. The registry data (line 2137) is untouched."""
import sys
IN, OUT = sys.argv[1], sys.argv[2]
s = open(IN, encoding='utf8').read(); assert '<!-- build v712 -->' in s and 'v713' not in s
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, f'{c} != {n} :: {a[:120]}'; s = s.replace(a, b)

# ---- 0. version marks
rep('<!-- build v712 -->', '<!-- build v713 -->')
rep('<span class="usm-ver" id="usm-ver" title="Version of the Navigator">v712</span>', '<span class="usm-ver" id="usm-ver" title="Version of the Navigator">v713 · public edition</span>')

# ---- 0b. what the page is, for search (a new public page)
rep('<title>USM^AI Cybersecurity Navigator</title>', '<title>USM^AI Cybersecurity Navigator</title>\n<meta name="claude:search" content="The USM^AI Cybersecurity Navigator, public edition: a free, open registry of 3,092 Protection Assurance Expressions lifted from 21 security regulations, standards and catalogues onto one semantic layer, in 22 security domains. Browse the expressions by domain and stage, map targets against threats, follow the graph, compose a PAE from USM icons, build a project of your own Digital System in your browser, and project it onto any framework to see what it addresses and how well it is proven. English and Japanese. A cybersecurity knowledge navigator and framework crosswalk tool.">')

# ---- 1. the switch, first statement of the main script
rep("<script>\n  var XV_PAGE = ", "<script>\n  const PUB = true; /* v713: the public edition. Off = the course edition (teams, trainer, games, shared store). */\n  var XV_PAGE = ")

# ---- 2. no store, no account
rep("if (window.claude && typeof window.claude.use === 'function') window.claude.use('db').then(db => { BDB = db;",
    "if (!PUB && window.claude && typeof window.claude.use === 'function') window.claude.use('db').then(db => { BDB = db;")
rep("if (window.claude && typeof window.claude.use === 'function') { window.claude.use('user').then(u => {",
    "if (!PUB && window.claude && typeof window.claude.use === 'function') { window.claude.use('user').then(u => {")

# ---- 3. what is not shown; the language and background buttons back in the header
rep('#langbtn,#themebtn{display:none}', '')
rep('</style>\n\n<div class="shell">', '/* v713: the public edition shows no Team button, no Training mode and no Training modules */ .pub #tmhud,.pub #m-games,.pub #t-games,.pub [data-thtab="md"]{display:none!important}\n.usm-legal__pop{max-width:min(720px,92vw);max-height:min(70vh,640px);overflow:auto}.usm-legal__h{margin:0 0 8px;font-size:15px}.usm-legal__src{margin:6px 0 10px 18px;padding:0;font-size:12.5px;line-height:1.45}.usm-legal__src li{margin:2px 0}.usm-legal__pop a{color:inherit;text-decoration:underline}\n</style>\n\n<div class="shell">', 1)
rep('<div class="shell">', '<div class="shell pub">')

# ---- 4. Training is not a mode of the public edition
rep('  function setMode(m){ try { if (FS.el', "  function setMode(m){ if (PUB && m === 'games') m = 'theory'; /* v713 */ try { if (FS.el")
rep("if (/^game-/.test(location.hash.slice(1))) { const [gpart, q]", "if (!PUB && /^game-/.test(location.hash.slice(1))) { const [gpart, q]")

# ---- 5. Theory: the white papers only
rep("const tab = TH.tab || (cur.kind === 'md' ? 'md' : 'wp'); TH.tab = tab;", "const tab = PUB ? 'wp' : (TH.tab || (cur.kind === 'md' ? 'md' : 'wp')); TH.tab = tab; /* v713 */")
rep("${tb === 'wp' ? wp : mdTree(cur)}", "${tb === 'wp' || PUB ? wp : mdTree(cur)}")
rep("M = I.md.map(score).filter(Boolean).sort((a, b) => b.n - a.n);", "M = PUB ? [] : I.md.map(score).filter(Boolean).sort((a, b) => b.n - a.n); /* v713 */")
rep('placeholder="Search the papers & the modules…" aria-label="Search the white papers and the training modules"', 'placeholder="Search the white papers…" aria-label="Search the white papers"')
rep('<span>Theory</span><span class="ctx">the white papers &amp; the training modules</span>', '<span>Theory</span><span class="ctx">the four white papers</span>')
rep('<span>Workbench</span><span class="ctx" id="wb-ctx">team · lens · project · notebooks · protection plans</span>', '<span>Workbench</span><span class="ctx" id="wb-ctx">lens · project · notebooks · protection plans</span>')

# ---- 6. the project: steps, not days; "my project", not a work period
for a, b in [("'Day 1 · Value'", "'Step 1 · Value'"), ("'Day 2 · Threat & risk'", "'Step 2 · Threat & risk'"), ("'Day 3 · Protection & assurance'", "'Step 3 · Protection & assurance'"), ("'Day 4 · Present'", "'Step 4 · Present'")]:
    rep(a, b, s.count(a))
rep('Day ${D.d}', 'Step ${D.d}', 3)
rep('Day ${d.day}', 'Step ${d.day}', 2)
rep("Work period · ${TM.owner ? 'my project' : 'our project'}", "My project")
rep("TM.owner ? 'Work period · my project' : 'Work period · our project'", "'My project'", 2)
rep("'Work period · example project'", "'Example project'", 2)
rep("${BIAV ? 'Work period' : (() => {", "${BIAV ? 'Project' : (() => {")

# Japanese for the new labels (the dictionary J and the patterns P; the old entries stay, they do no harm)
rep('const J = {', 'const J = {"Step 1": "ステップ1", "Step 2": "ステップ2", "Step 3": "ステップ3", "Step 4": "ステップ4", "Step 1 · Value": "ステップ1 · 価値", "Step 2 · Threat & risk": "ステップ2 · 脅威とリスク", "Step 3 · Protection & assurance": "ステップ3 · 保護と保証", "Step 4 · Present": "ステップ4 · 発表", ')
rep('const P = [["^statements? of this regulation', 'const P = [["^Step ([1-4]) · (.+)$", "ステップ$1 · $T2"], ["^Step ([1-4]) (\\\\d+/\\\\d+)$", "ステップ$1 $2"], ["^statements? of this regulation')

# ---- 7. the use cases' source line
rep("const UC_SRC = 'USM^AI one-pager for the ICSCoE Alumni: “Cut your time to nearly zero to …”';", "const UC_SRC = 'USM^AI one-pager: “Cut your time to nearly zero to …”'; /* v713: no longer names the course */")

# ---- 8. the notices of the public edition (the © line in the header)
SOURCES = [
  ('CRI Profile v2.0', 'Cyber Risk Institute; used under its terms of use'),
  ('NIST SP 800-53 Rev. 5, NIST SP 800-171 Rev. 3, NIST CSF 2.0, NIST IR 8374', 'U.S. National Institute of Standards and Technology; public domain'),
  ('ISO/IEC 27001:2022 Annex A', 'ISO/IEC; the controls are paraphrased and traced by control number, no text is reproduced'),
  ('CIS Controls v8', 'Center for Internet Security; the safeguards are paraphrased and traced by number, no text is reproduced'),
  ('CISA Cross-Sector Cybersecurity Performance Goals v1.0.1', 'U.S. Cybersecurity and Infrastructure Security Agency; public domain'),
  ('SEC cybersecurity disclosure rules (2023)', 'U.S. Securities and Exchange Commission; public domain'),
  ('NYDFS 23 NYCRR Part 500', 'New York State Department of Financial Services; public regulation'),
  ('JFSA Comprehensive Guidelines', 'Japan Financial Services Agency; used under the Government of Japan standard terms of use'),
  ('OCC Cybersecurity Supervision Work Program, FFIEC AIO and BCM Examination Handbooks, FFIEC Cybersecurity Assessment Tool', 'U.S. federal banking agencies; public domain'),
  ('EBA Guidelines on ICT and security risk management', 'European Banking Authority; reused with attribution'),
  ('ECB Cyber Resilience Oversight Expectations', 'European Central Bank; reused with attribution'),
  ('MAS Technology Risk Management Guidelines and Cyber Hygiene Notice', 'Monetary Authority of Singapore; reused with attribution'),
  ('MITRE ATT&amp;CK® Enterprise v15.1', '© 2026 The MITRE Corporation. ATT&amp;CK® is a registered trademark of The MITRE Corporation; reproduced and distributed with its permission under the ATT&amp;CK terms of use'),
  ('PCI DSS v4.0.1 and PCI Key Management Operations v1.0', 'PCI Security Standards Council; the requirements are traced by number'),
]
SRC_HTML = ''.join(f'<li><b>{a}</b> — {b}</li>' for a, b in SOURCES)
OLD = """      <p>© 2026 Jacques R. Francoeur. All rights reserved. USM<sup>AI</sup> Cybersecurity Navigator is the sole property of Jacques Francoeur. All uses — specifically any commercial use — requires a prior license. Request at <b>jacques@securityinclusionnow.org</b>.</p>`;"""
NEW = """      <h3 class="usm-legal__h">USM<sup>AI</sup> Cybersecurity Navigator · public edition</h3>
      <p>© 2026 Jacques Remi Francoeur.</p>
      <p><b>The registry</b> — the Protection Assurance Expressions, the security domains and chains, the Japanese lexicon and every other text of the USM — is licensed under the <a href="https://creativecommons.org/licenses/by-sa/4.0/" target="_blank" rel="noopener">Creative Commons Attribution-ShareAlike 4.0 International licence</a> (CC BY-SA 4.0): use it, share it, build on it, name the author, and share what you build under the same terms. The four USM white papers carry the same licence.</p>
      <p><b>The Navigator software</b> is free software under the <a href="https://www.gnu.org/licenses/agpl-3.0.html" target="_blank" rel="noopener">GNU Affero General Public License, version 3</a> (AGPL-3.0): run it, study it, change it and pass it on; if you run a changed copy for others, give them its source. It comes with no warranty.</p>
      <p><b>The sources.</b> Nothing is in the registry that a source did not put there. Each PAE names the statements it was lifted from; the statements are quoted or paraphrased from the following publications, whose rights stay with their owners:</p>
      <ul class="usm-legal__src">""" + SRC_HTML + """</ul>
      <p>The d3-force modules are © Mike Bostock, ISC licence. Fonts are loaded from Google Fonts under their open licences.</p>
      <p><b>Source code, white papers and licences</b>: <a href="https://github.com/innoonenothingwetrust/usmai-navigator" target="_blank" rel="noopener">github.com/innoonenothingwetrust/usmai-navigator</a> · front door: <a href="https://usmai.app" target="_blank" rel="noopener">usmai.app</a> · contact@usmai.app</p>`; /* v713: the notices of the public edition (Jacques, 19 Dec 2026: he is the owner; CC BY-SA 4.0 for the registry as for the papers; AGPL-3.0 for the code; the sources attributed; 21 Dec: the repository and the front door named) */"""
rep(OLD, NEW)

# ---- 8b. the Manual of the public edition: the abridged User Guide (21 Dec 2026) — no Training chapter, no teams/trainer/access sections
import json as _json
def _prune_outline(name):
    global s
    i = s.index('const %s = ' % name); j = s.index(';', i)
    o = _json.loads(s[i + len('const %s = ' % name):j])
    drop = {'training', 'teams-roles-and-the-trainer', 'the-bia-and-the-days-of-the-project', 'access-and-sharing'}
    keep = []; skip = 0
    for lvl, hid, t in o:
        if hid in drop: skip = lvl; continue
        if skip and lvl > skip: continue
        skip = 0; keep.append([lvl, hid, t])
    for e in keep:
        if e[1] == 'the-nine-modes': e[2] = 'The eight modes' if name == 'MN_OUTLINE' else '8つのモード'
    s = s[:i] + 'const %s = ' % name + _json.dumps(keep, ensure_ascii=False) + s[j:]
    return len(o), len(keep)
print('outline EN', _prune_outline('MN_OUTLINE'), 'JA', _prune_outline('MN_OUTLINE_JA'))
rep("s: '5 December 2026 · matches the Navigator as published on this date (v701)', url: 'papers/USM_Navigator_User_Guide.pdf'",
    "s: 'public edition · 21 December 2026 (v713) · abridged from the course guide of 5 December 2026', url: 'papers/USM_Navigator_User_Guide.pdf'")
rep("s: '2026年12月5日 · この日に公開されたナビゲーター（v701）に対応 · 英語版ユーザーガイドの翻訳', url: 'papers/USM_Navigator_User_Guide_JA.pdf'",
    "s: '公開版 · 2026年12月21日（v713） · 2026年12月5日のコース版ガイドの抄録 · 英語版の翻訳', url: 'papers/USM_Navigator_User_Guide_JA.pdf'")

# ---- 8c. saving a file for a visitor without an account (21 Dec 2026): the artifact's downloads capability is null for anonymous
#          viewers and the sandbox refuses <a download>, so the six "save a file" paths go through pubSave: the anchor is still tried
#          (it works on GitHub Pages or a local copy) and, in the public edition, the text is also copied to the clipboard with a toast.
import re as _re
_pat = _re.compile(r"const a = document\.createElement\('a'\); a\.href = URL\.createObjectURL\(new Blob\(\[body\], \{ type: ?([^}]+?) \}\)\); a\.download = filename; document\.body\.appendChild\(a\); a\.click\(\); a\.remove\(\); setTimeout\(\(\) => URL\.revokeObjectURL\(a\.href\), 2000\);")
_n = len(_pat.findall(s)); assert _n == 6, _n
s = _pat.sub(lambda m: "pubSave(filename, body, %s);" % m.group(1), s)
rep("  const PUB = true; /* v713: the public edition. Off = the course edition (teams, trainer, games, shared store). */\n",
    "  const PUB = true; /* v713: the public edition. Off = the course edition (teams, trainer, games, shared store). */\n"
    "  function pubSave(filename, body, type){ /* v713 (21 Dec 2026): save a text file; in the public edition also copy it, since the hosted page cannot download for a visitor without an account */\n"
    "    try { const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([body], { type })); a.download = filename; document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 2000); } catch (e) { console.warn('download', e); }\n"
    "    if (!PUB) return;\n"
    "    const ja = window.USM_LANG === 'ja', say = (t) => { try { (typeof wbToast === 'function' ? wbToast : console.log)(t); } catch (e) {} };\n"
    "    try { navigator.clipboard.writeText(body).then(() => say(ja ? `テキストをクリップボードにコピーしました。ダウンロードが始まらない場合は「${filename}」という名前のファイルに貼り付けてください。` : `Copied to the clipboard as text. If no download started, paste it into a file named “${filename}”.`), () => say(ja ? 'ダウンロードが始まらない場合は「テキストとしてコピー」をお使いください。' : 'If no download started, use “Copy as text” instead.')); } catch (e) {}\n"
    "  }\n")

# ---- 9. course wording in the parts that stay (Workbench, project, BIA, Build, example projects), with the Japanese to match
#        The code lines are reworded; for every reworded sentence that had a Japanese entry, the new sentence gets one (the old entries stay).
import json, re
lines = s.split('\n')
ji = next(i for i, l in enumerate(lines) if l.startswith('  const J = {')); J = json.loads(lines[ji][len('  const J = '):].rstrip(';'))
pi = next(i for i, l in enumerate(lines) if l.startswith('  const P = ['))
mi = next(i for i, l in enumerate(lines) if 'const PUB = true;' in l)
ADD = {'the four white papers': '4本のホワイトペーパー', 'v713 · public edition': 'v713 · 公開版', 'Search the white papers…': 'ホワイトペーパーを検索…',
       'The eight modes': '8つのモード', 'user guide · public edition · 21 Dec 2026': 'ユーザーガイド · 公開版 · 2026年12月21日'}  # 21 Dec: labels of the public edition that had no Japanese
rep('<span class="ctx">user guide · 5 Dec 2026</span>', '<span class="ctx">user guide · public edition · 21 Dec 2026</span>')
def reword(old, new, ja=None, n=None):
    """replace old by new in every code line of the main script (not the dictionaries); ja = Japanese of the new sentence"""
    cnt = 0
    for i in range(mi, len(lines)):
        if i in (ji, pi): continue
        c = lines[i].count(old)
        if c: lines[i] = lines[i].replace(old, new); cnt += c
    assert cnt >= 1 if n is None else cnt == n, f'{cnt} :: {old[:80]}'
    if ja: ADD[new] = ja
reword("'1 · Your team', 'the Team button at the top: choose it, name it, and choose your industry (fixed for the course once chosen).'",
       "'1 · Your industry', 'in the Lens box on the left: the industry names the icons in Build and picks the frameworks in scope.'")
ADD['1 · Your industry'] = '1 · 自分の業種'
reword("'in the Project box on the left: built over the three days on its own page, and saved for the course.'", "'in the Project box on the left: built in four steps on its own page, and saved in this browser.'")
reword('The industry is fixed for the course; the frameworks you may tighten or widen.', 'Change the industry whenever you like; the frameworks you may tighten or widen.')
reword(' Each team’s canvas is shared with the TAs and judges on the Judge board when a team is chosen.', '')
K = next(k for k in J if k.startswith('Relationships follow the canonical USM table')); ADD[K.replace(' Each team’s canvas is shared with the TAs and judges on the Judge board when a team is chosen.', '')] = J[K].replace('チームを選ぶと、各チームのキャンバスが審査ボードでTAと審査員に共有されます。', '')
reword('Work period: the team’s four-day project, saved for the course', 'The project: your Digital System in four steps, saved in this browser', 'プロジェクト：4つのステップで作るデジタルシステム、このブラウザに保存')
reword('Compose a PAE from USM icons, or a team project.', 'Compose a PAE from USM icons, or your project.', 'USMアイコンでPAEを構成、または自分のプロジェクト。')
reword('Read-only: this is what your team built.', 'Read-only: this is what the project holds.')
reword('Nothing saved yet for this team.', 'Nothing saved yet.', 'まだ保存がありません。')
reword("Your team\\'s project: built over the three days and saved", 'Your project: built in three steps and saved in this browser', 'あなたのプロジェクト：3つのステップで構築し、このブラウザに保存')
reword('Day 4: your team presents the process in focus in five passes, from the tool. The members of a colour present the pass of that colour; your team lead presents the close.',
       'Step 4: present the process in focus in five passes, from the tool: value, threat, security, validation, close.', 'ステップ4：注目するプロセスを、ツールから5つのパスで発表します：価値、脅威、セキュリティ、検証、まとめ。')
reword('The other teams score each pass on Correctness, Reasoned and Completeness, 0 to 5, on their lead machine.', 'Your audience scores each pass on Correctness, Reasoned and Completeness, 0 to 5.', '聞き手は各パスを、正確さ・根拠・網羅性について 0〜5 で採点します。')
reword('as its team drew it over three days.', 'as it was drawn in three steps.')
reword('A project to study, as another team would have built it. Nothing here is saved for your team.', 'A project to study, as another organisation would have built it. Nothing here touches your own project.', '他の組織が作ったものとして学ぶためのプロジェクトです。ここでの操作は自分のプロジェクトには影響しません。')
K = next(k for k in J if k.startswith('The notebooks of a team are saved together')); reword('The notebooks of a team are saved together', 'The notebooks are saved together'); ADD[K.replace('The notebooks of a team are saved together', 'The notebooks are saved together')] = J[K].replace('チームのノートブックはまとめて保存されます', 'ノートブックはまとめて保存されます')

reword("return x ? 'example project · ' + esc(x) : TM.owner ? 'my project' : 'our project'; })()}</b>", "return x ? 'example project · ' + esc(x) : 'my project'; })()}</b>")
reword("<b>Work period · ${(() => { const x =", "<b>${(() => { const x =")
reword("'my project'; })()}</b>", "'My project'; })()}</b>")
reword("""<label class="gm-f bd-teamf"><span>${TM.owner ? 'View a team' : 'Our team'}</span>""", """${PUB ? '' : `<label class="gm-f bd-teamf"><span>${TM.owner ? 'View a team' : 'Our team'}</span>""")
reword("""(TM.owner ? 'My own project' : 'Choose…')}</option>`).join('')}</select></label>""", """(TM.owner ? 'My own project' : 'Choose…')}</option>`).join('')}</select></label>`}""")
reword('<span class="wk-stp">2 · Today</span>', '<span class="wk-stp">2 · Step</span>', '2 · Step'); ADD['2 · Step'] = '2 · ステップ'
reword("3 · Today's task", '3 · The task', '3 · 課題')
reword("5 · Write today's notes", "5 · Write this step's notes", '5 · このステップのノートを書く')
reword("Drag the icons from the left; today's checks tick as you link them.", "Drag the icons from the left; this step's checks tick as you link them.", '左からアイコンをドラッグしてください。リンクするとこのステップのチェックが付きます。')
reword("<i class=\"ck\">✓</i> Today\\'s checks are all done", "<i class=\"ck\">✓</i> This step\\'s checks are all done"); ADD["This step's checks are all done"] = 'このステップのチェックはすべて完了'
reword("The whole PAE · later days", "The whole PAE · later steps", 'PAE 全体 · 後のステップ')
reword("tmIsMember() ? 'My sandbox' : 'Our project'}</button>", "'My project'}</button>")
reword("return TM.owner ? 'My project' : 'Our project'; })()}", "return 'My project'; })()}")
reword("const own = ex ? 'Example project' : TM.owner ? 'My project' : 'Our project', F = compFws();", "const own = ex ? 'Example project' : 'My project', F = compFws();")
reword('The project is what you hand in; notebooks are where you think;', 'The project is your Digital System and its protection; notebooks are where you think;')
ADD['The project is your Digital System and its protection; notebooks are where you think; protection plans are sandboxes of security acts around one objective.'] = 'プロジェクトはあなたのデジタルシステムとその保護、ノートブックは考える場所、保護計画は1つの目標をめぐるセキュリティ行為のサンドボックスです。'

# the days of the project become steps, everywhere in the code (not in the dictionaries); the Japanese entries follow: N日目 → ステップN
DAY = re.compile(r'\bDay ([1-4])\b'); DAYS = re.compile(r'\bDays ([1-4])–([1-4])\b')
for i in range(mi, len(lines)):
    if i in (ji, pi): continue
    lines[i] = DAYS.sub(r'Steps \1–\2', DAY.sub(r'Step \1', lines[i]))
for k, v in list(J.items()):
    if DAY.search(k) or DAYS.search(k):
        nk = DAYS.sub(r'Steps \1–\2', DAY.sub(r'Step \1', k))
        nv = re.sub(r'([1-4])〜([1-4])\s?日目', r'ステップ\1〜\2', v); nv = re.sub(r'([1-4])\s?日目', r'ステップ\1', nv)
        if nk not in J: ADD[nk] = nv
for k, v in ADD.items(): J[k] = v
pl = lines[pi]; Pj = json.loads(pl[len('  const P = '):pl.index('].map(') + 1]); addP = []
for a, b in Pj:
    if 'Day' in a:
        na = a.replace('Day', 'Step'); nb = re.sub(r'(\$?\d)\s?日目', r'ステップ\1', b); nb = nb.replace('日間の', 'ステップ中の')
        if na not in [x[0] for x in Pj]: addP.append([na, nb])
Pj = addP + Pj
lines[pi] = '  const P = ' + json.dumps(Pj, ensure_ascii=False) + pl[pl.index('].map(') + 1:]
lines[ji] = '  const J = ' + json.dumps(J, ensure_ascii=False, separators=(', ', ': ')) + ';'
s = '\n'.join(lines)
print('reworded; Japanese entries added:', len(ADD))

open(OUT, 'w', encoding='utf8').write(s)
print('v713 written', len(s), 'bytes')
