#!/bin/bash
R=/tmp/claude-0/-home-claude/e17813b9-0777-5729-9923-c388e58cb9da/scratchpad/r712m; cd /home/claude/tests
for t in t_compall t_flow t_seats t_seats_d4 t_names t_acct t_col t_mach t_less t_low t_brief t_rz t_find t_race t_tm677 t_ta677 t_mg678 t_nm678 t_k679 t_w680 t_e681 t_g683 t_v684 t_j687 t_tie688 t_t689 t_wide t_sweep; do timeout 1800 python3 $t.py > $R/$t.txt 2>&1; echo "exit $?" >> $R/$t.txt; done
timeout 1500 python3 t_k705.py > $R/t_k705.txt 2>&1; echo "exit $?" >> $R/t_k705.txt
timeout 1500 python3 t_k706.py > $R/t_k706.txt 2>&1; echo "exit $?" >> $R/t_k706.txt
timeout 1500 python3 t_k708.py > $R/t_k708.txt 2>&1; echo "exit $?" >> $R/t_k708.txt
timeout 2400 python3 t_k709.py > $R/t_k709.txt 2>&1; echo "exit $?" >> $R/t_k709.txt
echo done > $R/S2.done
