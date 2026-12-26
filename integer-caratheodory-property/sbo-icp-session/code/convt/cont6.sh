# continue from last AAA (best) line of a log: cont.sh infile outfile secs mode CI fix seed
l=$(grep AAA $1 | tail -1); a=${l#*tv }; tva=${a%% tw*}; b=${l#*tw }; tvb=${b%% ;*}; p=${l##* p }; q=${l##*| }; n=${q%% *}; r=$(echo $tva | wc -w)
TRV="$n $r" TVA="$tva" TVB="$tvb" P0="$p" CI=$5 ./annt6 $7 $3 $6 $4 </dev/null > $2
