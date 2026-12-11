P=$1; FS=$2
for f in ${FS//,/ }; do
  if [ -f cats_${P}_$f.parquet ]; then
    python3 var.py $P $f > log_var_${P}_$f.txt 2>&1; grep -q "zp spread" log_var_${P}_$f.txt || { echo VARFAIL $P $f; exit 1; }
    python3 stats.py $P $f 2>/dev/null | head -1; python3 stats.py $P $f shuf 2>/dev/null | head -1; rm -f cats_${P}_$f.parquet
  fi
done
python3 comb.py $P $FS; python3 comb.py $P $FS shuf; python3 post.py $P; python3 post.py $P _shuf; python3 npt.py $P $FS; python3 npt.py $P $FS _shuf
