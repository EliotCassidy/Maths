#!/bin/sh
# hard.sh pairs.in(rank<=n/2) peeld spat outdir part parts : for each pair dump the prover's LP vertices without a level-m base, evaluate Rule 1' and S' there
i=0; while read -r l; do if [ $((i % $6)) -eq $5 ]; then echo "$l" > $4/o$5.in; timeout 900 $2 2000000000 0 1 < $4/o$5.in 2>$4/o$5.err | cut -c1-120
 sort -u $4/o$5.err | grep '^[MG] ' | sed 's/^\([MG]\) /\1 0 /' > $4/p$i.pts; echo "pair $i M $(grep -c ^M $4/p$i.pts) G $(grep -c ^G $4/p$i.pts)" $(timeout 900 $3 0 1 1 1 $4/p$i.pts < $4/o$5.in | tail -1 | cut -c1-300); fi; i=$((i+1)); done < $1
