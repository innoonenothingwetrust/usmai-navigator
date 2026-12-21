#!/bin/bash
R=/tmp/claude-0/-home-claude/e17813b9-0777-5729-9923-c388e58cb9da/scratchpad/r712m; cd /home/claude/tests
for t in t_core t_links t_tdz t_day3 t_ja632 t_e2e probe_load t_about t_view t_reuse t_audit t_k697 t_k697b; do timeout 1500 python3 $t.py > $R/$t.txt 2>&1; echo "exit $?" >> $R/$t.txt; done
timeout 2400 python3 t_k703.py > $R/t_k703.txt 2>&1; echo "exit $?" >> $R/t_k703.txt
timeout 1500 python3 t_k704.py > $R/t_k704.txt 2>&1; echo "exit $?" >> $R/t_k704.txt
timeout 2400 python3 t_k710.py > $R/t_k710.txt 2>&1; echo "exit $?" >> $R/t_k710.txt
timeout 2400 python3 t_k712.py > $R/t_k712.txt 2>&1; echo "exit $?" >> $R/t_k712.txt
echo done > $R/S1.done
