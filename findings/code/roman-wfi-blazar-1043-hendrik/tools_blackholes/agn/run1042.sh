P=$1; FS=$2
for f in ${FS//,/ }; do (python3 var.py $P $f >/dev/null && python3 stats.py $P $f | head -1 && python3 stats.py $P $f shuf | head -1) & done; wait
python3 comb.py $P $FS & python3 comb.py $P $FS shuf; wait; python3 cut.py $P
