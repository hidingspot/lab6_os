#!/usr/bin/env bash
set -euo pipefail
N="${1:?Usage: $0 N [iterations]}"
ITERATIONS="${2:-80000000}"
mkdir -p tmp_outputs
pids=()
for ((i=1; i<=N; i++)); do
  ./cpu_task "$i" "$ITERATIONS" > "tmp_outputs/cpu_${i}.txt" &
  pids+=("$!")
done
for pid in "${pids[@]}"; do
  wait "$pid"
done
