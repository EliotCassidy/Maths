# tree.sh W VARIANT H0 H1 PATTERN [0] : one proof tree, or with 0 only the result. Settings of the variant are in variants.txt.
d=$(dirname "$0"); export PROBE=16 PP=1 PM=2 CANDW=8 SCORE=3 DL=100 CL=30 SPLIT="$3 $4" PATTERN="$5" SRANGE="0 1 1 1"
for z in $(sed -n "s/^$2 //p" "$d/variants.txt"); do export "$z"; done
echo "CASE $3 $4 $5 0 1 1 1"; "$1/search" 8 4 "$d/y8.txt" 8 4 "$d/y8.txt" 40000000 "${6:-1}" 2>/dev/null | sed 's/^events [0-9]* *//'
