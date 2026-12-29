# run.sh W LINE : generate and check the case in this line of cases.txt
d=$(dirname "$0"); set -- "$1" "$2" $(sed -n "$2p" "$d/cases.txt")
bash "$d/tree.sh" "$1" "$6" "$3" "$4" "$5" | "$1/check" 8 4 "$d/y8.txt" > "$1/out.$2"
