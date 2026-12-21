#!/bin/bash
# the full run of v712 with the Manual corrected on 8 Dec 2026 (his "B") in the test site: the three streams side by side; the page is v712, unchanged
S=/tmp/claude-0/-home-claude/e17813b9-0777-5729-9923-c388e58cb9da/scratchpad; R=$S/r712m; cd /home/claude
[ -f $R/HOLD ] && { echo "held: not started" > $R/_setup.txt; exit 0; }
if grep -n "proj/v7[0-9][0-9]\|index_v7[0-9][0-9]" $R/s1.sh $R/s2.sh $R/s3.sh | grep -v "proj/v712.html"; then echo "SETUP FAILED: a stream names another build" > $R/_setup.txt; exit 1; fi
cp site/index_v712.html site/index.html && python3 tools/swap2.py 712 > $R/_setup.txt 2>&1 || { echo SETUP FAILED >> $R/_setup.txt; exit 1; }
grep -c "build v712" site/index.html site/index_live.html site/index_cap.html >> $R/_setup.txt; sha256sum proj/v712.html >> $R/_setup.txt
sha256sum tests/t_k679.py tests/t_k706.py tests/t_k708.py tests/t_k709.py tests/t_k710.py tests/t_k711.py tests/t_k712.py tests/census709.py >> $R/_setup.txt
date -u +%H:%M:%S > $R/_start.txt
bash $R/s1.sh & bash $R/s2.sh & bash $R/s3.sh & wait
date -u +%H:%M:%S > $R/_end.txt
ls $R/*.txt | grep -v "/_" | wc -l; cd /home/claude && python3 tools/tally2.py $R | tail -3
