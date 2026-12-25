#!/bin/sh
# allpairs.sh Mfile part parts out : every M1 in Mfile against every labelled N
awk -v p=$2 -v q=$3 'NR%q==p' $1 | while read sb rest; do echo "M1 sbo=$sb $rest"; echo $rest | ./verif 0 1; done > $4
