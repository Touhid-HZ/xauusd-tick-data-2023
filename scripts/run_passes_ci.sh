#!/bin/bash
# CI pass loop: re-run the WAF-aware downloader until all 53 weeks complete.
set -o pipefail
cd "$(dirname "$0")/.."
for pass in $(seq 1 12); do
  echo "=== PASS $pass $(date -u +%H:%M:%S) ==="
  python3 scripts/download_ticks_v2.py --from 2023-01-01 --to 2024-01-01 \
    --out-dir data/tick --workers 10 --gzip-level 6
  if [ $? -eq 0 ]; then echo "ALL WEEKS COMPLETE (pass $pass)"; exit 0; fi
  sleep 45
done
echo "STILL INCOMPLETE AFTER 12 PASSES"
exit 1
