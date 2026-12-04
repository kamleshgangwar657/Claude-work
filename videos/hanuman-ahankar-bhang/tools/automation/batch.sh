#!/bin/bash
D=${WORK:?set WORK to a scratch folder (browser profile, msgs/, clips/)}
VIDEO=${VIDEO:?set VIDEO to the video folder, e.g. /home/user/Claude-work/videos/<slug>}
R=$VIDEO/reference_sheets
OUTREPO=$VIDEO/clips
python3 -c "
import json
for c in json.load(open('$D/msgs/manifest.json')): print(c['id']+'|'+'|'.join(c['files']))
" | while IFS='|' read -r id rest; do
  [ -f $D/clips/$id.mp4 ] && continue
  args=()
  IFS='|' read -ra fs <<< "$rest"
  for f in "${fs[@]}"; do
    if [[ $f == *_last.png ]]; then args+=("$D/clips/$f"); else args+=("$R/$f.png"); fi
  done
  echo "=== $id $(date +%T)" >> $D/batch.log
  for try in 1 2; do
    "$(dirname "$0")/genclip.sh" $id $D/msgs/$id.txt "${args[@]}" >> $D/batch.log 2>&1 < /dev/null
    [ -f $D/clips/$id.mp4 ] && break
    echo "retry $id" >> $D/batch.log
  done
  if [ ! -f $D/clips/$id.mp4 ]; then echo "FAILED $id" >> $D/batch.log; exit 1; fi
  : clips stay in WORK, too big for git
  echo >> $D/batch.log
  [ -f $D/stop_after ] && grep -qx "$id" $D/stop_after && { echo STOPPED >> $D/batch.log; exit 0; }
done
echo ALLDONE >> $D/batch.log
