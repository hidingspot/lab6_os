#!/usr/bin/env python3
import argparse
import csv
import shutil
import statistics
import subprocess
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

parser = argparse.ArgumentParser(description="Run OS Lab 6 measurements.")
parser.add_argument("--task", choices=["cpu", "io"], required=True)
parser.add_argument("--mode", choices=["seq", "par"], required=True)
parser.add_argument("--label", required=True, help="Example: 1cpu or 2cpu")
parser.add_argument("--max-n", type=int, default=20)
parser.add_argument("--repeats", type=int, default=10)
parser.add_argument("--cpu-iterations", type=int, default=80000000)
parser.add_argument("--base-dir", default=str(ROOT / "base_files"))
parser.add_argument("--results-dir", default=str(ROOT / "results"))
args = parser.parse_args()

results_dir = Path(args.results_dir)
results_dir.mkdir(parents=True, exist_ok=True)
raw_path = results_dir / f"raw_{args.task}_{args.mode}_{args.label}.csv"
avg_path = results_dir / f"avg_{args.task}_{args.mode}_{args.label}.csv"
script = ROOT / f"run_{args.task}_{args.mode}.sh"

if not script.exists():
    raise SystemExit(f"Script not found: {script}")

raw_rows = []
avg_rows = []

for n in range(1, args.max_n + 1):
    series = []
    for repeat in range(1, args.repeats + 1):
        if args.task == "io":
            base_dir = Path(args.base_dir)
            if not base_dir.exists():
                raise SystemExit("base_files not found. Run: ./scripts/generate_io_files.py --files 20 --count 500000")
            work_dir = ROOT / "work" / f"io_{args.mode}_{args.label}_n{n}_r{repeat}"
            if work_dir.exists():
                shutil.rmtree(work_dir)
            work_dir.mkdir(parents=True)
            for i in range(1, n + 1):
                shutil.copy2(base_dir / f"file_{i}.txt", work_dir / f"file_{i}.txt")
            cmd = [str(script), str(n), str(work_dir)]
        else:
            cmd = [str(script), str(n), str(args.cpu_iterations)]

        start = time.perf_counter()
        subprocess.run(cmd, cwd=ROOT, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
        elapsed = time.perf_counter() - start
        series.append(elapsed)
        raw_rows.append({"task": args.task, "mode": args.mode, "label": args.label, "N": n, "repeat": repeat, "seconds": f"{elapsed:.6f}"})

        if args.task == "io":
            shutil.rmtree(work_dir, ignore_errors=True)

        print(f"{args.task} {args.mode} {args.label}: N={n:02d}, repeat={repeat:02d}, seconds={elapsed:.3f}", flush=True)

    avg = statistics.mean(series)
    stdev = statistics.stdev(series) if len(series) > 1 else 0.0
    avg_rows.append({"task": args.task, "mode": args.mode, "label": args.label, "N": n, "avg_seconds": f"{avg:.6f}", "stdev_seconds": f"{stdev:.6f}"})

with raw_path.open("w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["task", "mode", "label", "N", "repeat", "seconds"])
    writer.writeheader()
    writer.writerows(raw_rows)

with avg_path.open("w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["task", "mode", "label", "N", "avg_seconds", "stdev_seconds"])
    writer.writeheader()
    writer.writerows(avg_rows)

print(f"Saved: {raw_path}")
print(f"Saved: {avg_path}")
