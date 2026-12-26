# part parts secs
i=0; while read -r l; do if [ $((i % $2)) -eq $1 ]; then echo "$l" | ./annt $((i+100)) $3 0 13 | tail -2 | sed "s/^/$i /"; fi; i=$((i+1)); done < hard144.txt
