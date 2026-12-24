#!/bin/bash
# jalankan rentang di antrean.txt satu per satu
while pgrep -f "r2.py rng 0 100.8" >/dev/null; do sleep 3; done
i=1
while true; do l=$(sed -n "${i}p" antrean.txt); [ "$l" = "STOP" ] && break; if [ -z "$l" ]; then sleep 4; continue; fi; python3 r2.py rng $l >> antre.log 2>&1; i=$((i+1)); done
