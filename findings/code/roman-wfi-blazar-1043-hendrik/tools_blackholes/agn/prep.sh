export SSL_CERT_FILE=/root/.ccr/ca-bundle.crt
vs(){ P=$1; f=$2; python3 var.py $P $f > log_var_${P}_$f.txt 2>&1; grep -q "zp spread" log_var_${P}_$f.txt || { echo VARFAIL $P $f; return 1; }; python3 stats.py $P $f 2>/dev/null|head -1; python3 stats.py $P $f shuf 2>/dev/null|head -1; rm -f cats_${P}_$f.parquet; }
for f in f087 f158; do python3 fetch.py 1043 $f && python3 trim.py cats_1043_$f.parquet 8 && vs 1043 $f; done
for f in f062 f146 f184; do python3 fetch.py 1042 $f && vs 1042 $f; done
for f in f184 f158; do python3 fetch.py 1084 $f && python3 split.py 1084 $f 264.3; done
python3 trim.py cats_1084a_f158.parquet 15; python3 trim.py cats_1084b_f158.parquet 15
for t in a b; do for f in f184 f158; do vs 1084$t $f; done; done
echo PREPDONE
