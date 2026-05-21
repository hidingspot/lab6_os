#!/usr/bin/env bash
set -euo pipefail
N="${1:?Usage: $0 N [iterations]}"
ITERATIONS="${2:-80000000}"
mkdir -p tmp_outputs
for ((i=1; i<=N; i++)); do
  ./cpu_task "$i" "$ITERATIONS" > "tmp_outputs/cpu_${i}.txt"
done
