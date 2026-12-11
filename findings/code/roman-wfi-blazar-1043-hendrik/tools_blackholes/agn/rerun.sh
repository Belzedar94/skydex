P=$1; FS=$2
for f in ${FS//,/ }; do python3 stats.py $P $f 2>/dev/null | head -1; python3 stats.py $P $f shuf 2>/dev/null | head -1; done
python3 comb.py $P $FS; python3 comb.py $P $FS shuf; python3 post.py $P; python3 post.py $P _shuf; python3 npt.py $P $FS; python3 npt.py $P $FS _shuf
