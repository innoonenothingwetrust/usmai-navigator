#!/bin/bash
# build_page.sh: rebuilds the Navigator page v712 from the v665 base page, one patch script after the other.
# Run from this folder:   bash build_page.sh [OUTDIR]      (OUTDIR defaults to ./out; needs python3, nothing else)
# Result: OUTDIR/v712.html, the BUILT page: 9,497,178 bytes, sha256 8e48da77f2e5dec5264622f63a716a2bdb73314c572d9a26e25d67db3d628af4.
# Every step is compared with EXPECTED_SHA256.txt (made on 19 Dec 2026 by running this same chain); the script stops at the first difference.
# Not in the chain: p673.py (a number on every icon; held, never published). v690, v691, v692 have no line of their own in the history file; their scripts take IN OUT like the others.
set -e
cd "$(dirname "$0")"; O="${1:-out}"; mkdir -p "$O"
step(){ # step NAME command...   -> runs it, then checks O/NAME.html
  local name="$1"; shift
  "$@" > "$O/_last_step.log" 2>&1 || { tail -5 "$O/_last_step.log"; echo "FAILED at $name"; exit 1; }
  local got exp; got=$(sha256sum "$O/$name.html" | cut -d' ' -f1); exp=$(grep " $name.html\$" EXPECTED_SHA256.txt | cut -d' ' -f1)
  [ "$got" = "$exp" ] || { echo "DIFFERENT at $name: got $got, expected $exp"; exit 1; }
  echo "ok $name"
}
step v667 python3 p667.py v665_page_base_for_p667.html "$O/v667.html"
for n in 668 669 670 671 672; do step v$n python3 p$n.py "$O/v$((n-1)).html" "$O/v$n.html"; done
step v674 python3 p674.py "$O/v672.html" "$O/v674.html"
step v675 python3 p675.py "$O/v674.html" "$O/v675.html"
MD676='{"m01":{"n":45,"date":"26 November 2026"},"m02":{"n":70,"date":"26 November 2026"},"m13":{"n":87,"date":"26 November 2026"}}' \
  step v676 python3 p676.py "$O/v675.html" "$O/v676.html" inputs/MN_OUTLINE.json inputs/MN_OUTLINE_JA.json
for n in 677 678 679 680 681; do step v$n python3 p$n.py "$O/v$((n-1)).html" "$O/v$n.html"; done
MD682='{"m02":{"n":69,"date":"28 November 2026"},"m13":{"n":87,"date":"28 November 2026"}}' \
  step v682 python3 p682.py "$O/v681.html" "$O/v682.html" inputs/MN_OUTLINE.json inputs/MN_OUTLINE_JA.json
step v683 python3 p683.py "$O/v682.html" "$O/v683.html"
step v684 python3 p684.py "$O/v683.html" "$O/v684.html"
step v685 python3 p685.py "$O/v684.html" "$O/v685.html" inputs/ja683
step v686 python3 p686.py "$O/v685.html" "$O/v686.html" inputs/ja683
for n in 687 688 689 690 691 692 693 694 695 696 697 698 699 700; do step v$n python3 p$n.py "$O/v$((n-1)).html" "$O/v$n.html"; done
step v701_code python3 p701.py "$O/v700.html" "$O/v701_code.html"
step v701b_code python3 p701b.py "$O/v701_code.html" "$O/v701b_code.html"
MD701='{"m01":{"n":45,"date":"30 November 2026"},"m02":{"n":69,"date":"30 November 2026"},"m13":{"n":87,"date":"30 November 2026"}}' \
  step v701 python3 p701m.py "$O/v701b_code.html" "$O/v701.html" inputs/MN_OUTLINE_2026-12-05.json inputs/MN_OUTLINE_JA_2026-12-05.json "5 December 2026" "2026年12月5日" "5 Dec 2026"
for n in 702 703 704 705 706 707 708 709 710 711 712; do step v$n python3 p$n.py "$O/v$((n-1)).html" "$O/v$n.html"; done
echo "BUILT: $O/v712.html  $(wc -c < "$O/v712.html") bytes  $(sha256sum "$O/v712.html" | cut -d' ' -f1)"
