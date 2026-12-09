#!/bin/bash
# Retry Gaia DR4 data-server downloads for BH1-3 for up to ~45 min.
OUT=$1
LOG=$OUT/${LOGNAME_:-fetch}.log
deadline=$(( $(date +%s) + 2700 ))
pause=15
while :; do
  pending=0
  for sid in 4373465352415301632 5870569352746779008 4318465066420528000; do
    for rt in ${RTYPES:-EPOCH_ASTROMETRY EPOCH_PARAMETERS_RVS_SINGLE}; do
      f=$OUT/${rt}_${sid}.zip
      [ -s $f ] && continue
      pending=1
      code=$(curl -sS -m 180 -o $f.part -w '%{http_code}' -X POST https://gea.esac.esa.int/data-server/data \
        --data-urlencode "RETRIEVAL_TYPE=$rt" --data-urlencode "ID=$sid" --data-urlencode "RELEASE=Gaia DR4" \
        --data-urlencode "DATA_STRUCTURE=DATAMODEL_GAIA" --data-urlencode "FORMAT=csv" \
        --data-urlencode "USE_ZIP_ALWAYS=true" --data-urlencode "VALID_DATA=false" 2>>$LOG)
      sz=$(stat -c %s $f.part 2>/dev/null || echo 0)
      if [ "$code" = 200 ] && [ "$sz" -gt 0 ] && unzip -tq $f.part >/dev/null 2>&1; then
        mv $f.part $f; echo "$(date -u +%FT%TZ) OK $rt $sid $sz bytes" >>$LOG
      else
        rm -f $f.part; echo "$(date -u +%FT%TZ) FAIL $rt $sid http=$code size=$sz" >>$LOG
      fi
    done
  done
  [ $pending = 0 ] && { echo "$(date -u +%FT%TZ) ALL DONE" >>$LOG; exit 0; }
  [ $(date +%s) -gt $deadline ] && { echo "$(date -u +%FT%TZ) GAVE UP after 45 min" >>$LOG; exit 1; }
  sleep $pause; pause=$(( pause < 120 ? pause*3/2 : 120 ))
done
