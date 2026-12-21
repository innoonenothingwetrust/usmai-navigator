#!/bin/bash
R=/tmp/claude-0/-home-claude/e17813b9-0777-5729-9923-c388e58cb9da/scratchpad/r712m; cd /home/claude/tests
for P in a b c; do PART=$P timeout 1500 python3 t_lead690.py > $R/t_lead690_$P.txt 2>&1; echo "exit $?" >> $R/t_lead690_$P.txt; done
for t in t_bk692 t_k693 t_k694 t_k695 t_k696 t_k696b; do timeout 900 python3 $t.py > $R/$t.txt 2>&1; echo "exit $?" >> $R/$t.txt; done
timeout 1500 python3 t_race690.py > $R/t_race690.txt 2>&1; echo "exit $?" >> $R/t_race690.txt
timeout 900 python3 t_win_audit.py 40 > $R/t_win_audit.txt 2>&1; echo "exit $?" >> $R/t_win_audit.txt
for t in t_k698 t_k699; do timeout 900 python3 $t.py > $R/$t.txt 2>&1; echo "exit $?" >> $R/$t.txt; done
timeout 1200 python3 t_k700.py > $R/t_k700.txt 2>&1; echo "exit $?" >> $R/t_k700.txt
timeout 1500 python3 t_k701.py > $R/t_k701.txt 2>&1; echo "exit $?" >> $R/t_k701.txt
timeout 1200 python3 t_k701b.py > $R/t_k701b.txt 2>&1; echo "exit $?" >> $R/t_k701b.txt
timeout 300 python3 t_ja701b.py /home/claude/proj/v712.html > $R/t_ja701b.txt 2>&1; echo "exit $?" >> $R/t_ja701b.txt
timeout 900 python3 t_k702.py > $R/t_k702.txt 2>&1; echo "exit $?" >> $R/t_k702.txt
timeout 1200 python3 t_k702b.py > $R/t_k702b.txt 2>&1; echo "exit $?" >> $R/t_k702b.txt
timeout 2400 python3 t_k711.py > $R/t_k711.txt 2>&1; echo "exit $?" >> $R/t_k711.txt
echo done > $R/S3.done
