"""t_ja632.py: the strings added in v632 are shown in Japanese (a text put on the page in Japanese mode is translated by the page), and Build / game links open in an already open tab."""
import sys,json
from playwright.sync_api import sync_playwright
NAV='file:///home/claude/site/index.html'
CASES=[("Linked: AV 4.1 validate SPr","リンクしました：AV 4.1 検証する SPr"),("Linked: SA 3.3 enable SPr · 2 other valid relationships: select the arrow to switch","リンクしました：SA 3.3 支える SPr · ほかに有効な関係が2件あります：矢印を選択して切り替え"),   # v701 (4 Dec 2026): the verb is in Japanese too (was "validate", "enable")

 ("No canonical USM relationship links Verifier and Value Asset.","検証者 と 価値資産 をつなぐ原則的なUSMの関係はありません。"),("Frozen","凍結済み"),("Hide reveal","公開を隠す"),("Slide end state","スライドの最終状態"),
 ("How the frameworks flow into the 22 security domains","フレームワークが22のセキュリティドメインへどう流れ込むか"),("Figures · 5","図 · 5"),("Nothing to undo","元に戻す操作はありません"),
 ("Saved in the Workbench as “Payments platform — my build” (notebook “Builds”). It keeps saving as you work.","ワークベンチに「Payments platform — my build」として保存しました（ノートブック「Builds」）。作業中も保存され続けます。"),("Added space on the right. Scroll the canvas to move around it.","右に余白を追加しました。キャンバスをスクロールして移動できます。")]
R=[]
with sync_playwright() as p:
    b=p.chromium.launch(); cx=b.new_context(); pg=cx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(NAV); pg.wait_for_timeout(2500); pg.evaluate("document.getElementById('langbtn').click()"); pg.wait_for_timeout(1500)
    for en,ja in CASES:
        got=pg.evaluate("t=>new Promise(r=>{const d=document.createElement('div'); d.id='__t'; d.textContent=t; document.body.appendChild(d); setTimeout(()=>{const x=d.textContent; d.remove(); r(x)},350)})",en)
        R.append(got==ja); print('PASS' if got==ja else 'FAIL',en[:50],'' if got==ja else '-> '+got)
    pg.evaluate("document.getElementById('langbtn').click()"); pg.wait_for_timeout(1200)
    for h,want in [('#game-E8','m-games'),('#build','m-build'),('#game-D4-P','m-games'),('#PAE-IA-0008','m-chains'),('#case-uc3','m-cases')]:
        pg.evaluate("h=>{location.hash=h}",h); pg.wait_for_timeout(1500)
        act=pg.evaluate("(()=>{const a=[...document.querySelectorAll('[id^=m-]')].find(e=>e.getAttribute('aria-pressed')==='true'||e.classList.contains('on')||e.getAttribute('aria-current')); return a?a.id:'?'})()")
        R.append(act==want); print('PASS' if act==want else 'FAIL','open tab, link',h,'->',act)
    R.append(not errs); print('errors',errs[:2]); b.close()
print('SUMMARY',sum(R),'of',len(R))
