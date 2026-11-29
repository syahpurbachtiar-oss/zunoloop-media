#!/bin/bash
# render penuh + QC beberapa segmen 16:9 berurutan; log /tmp/L_<seg>.log, selesai → /tmp/L_<seg>.done
cd /home/claude/zunoloop-media; export ZL_LAND=1
for s in "$@"; do W=/home/claude/zl/long/$s; rm -rf $W/frames; rm -f /tmp/L_$s.done
 python3 pipeline/render.py $W full > /tmp/L_$s.log 2>&1 && python3 pipeline/qc.py $W $W/out.mp4 >> /tmp/L_$s.log 2>&1; echo "qc=$?" >> /tmp/L_$s.log
 python3 pipeline/zfight.py $W >> /tmp/L_$s.log 2>&1; echo "zf=$?" >> /tmp/L_$s.log; touch /tmp/L_$s.done; done
