#!/usr/bin/env bash
set -euo pipefail
N="${1:?Usage: $0 N work_directory}"
WORK_DIR="${2:?Usage: $0 N work_directory}"
pids=()
for ((i=1; i<=N; i++)); do
  ./io_task "${WORK_DIR}/file_${i}.txt" &
  pids+=("$!")
done
for pid in "${pids[@]}"; do
  wait "$pid"
done
