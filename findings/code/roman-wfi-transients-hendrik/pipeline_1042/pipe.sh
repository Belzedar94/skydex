#!/bin/bash
cd "${WORKDIR:-.}"  # working directory that contains roman/ and review/
p=$1; f=$2
[ -f review/T2/trans_${p}_$f.pkl ] || python3 review/T2/evalc.py $p $f > review/T2/eval_${p}_$f.log 2>&1
python3 review/T2/refine.py $p $f > review/T2/refine_${p}_$f.log 2>&1
python3 review/T2/compl.py $p $f > review/T2/compl_${p}_$f.log 2>&1
python3 review/T2/short.py $p $f ${3:-270} > review/T2/short_${p}_$f.log 2>&1
python3 review/T2/var2.py $p $f > review/T2/var2_${p}_$f.log 2>&1
python3 review/T2/var3.py $p $f ${3:-270} > review/T2/var3_${p}_$f.log 2>&1
python3 review/T2/final.py $p $f
