#!/usr/bin/env python3
import argparse
import csv
from pathlib import Path
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description="Build graphs from avg_*.csv files.")
parser.add_argument("--results-dir", default=str(ROOT / "results"))
parser.add_argument("--plots-dir", default=str(ROOT / "plots"))
args = parser.parse_args()

results_dir = Path(args.results_dir)
plots_dir = Path(args.plots_dir)
plots_dir.mkdir(parents=True, exist_ok=True)

files = sorted(results_dir.glob("avg_*.csv"))
if not files:
    raise SystemExit("No avg_*.csv files found. Run scripts/measure.py first.")

for path in files:
    with path.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        continue
    n = [int(r["N"]) for r in rows]
    y = [float(r["avg_seconds"]) for r in rows]
    task = rows[0]["task"]
    mode = rows[0]["mode"]
    label = rows[0]["label"]

    plt.figure()
    plt.plot(n, y, marker="o")
    plt.xlabel("N - количество задач")
    plt.ylabel("Среднее время выполнения, сек")
    plt.title(f"{task.upper()}, {mode}, {label}")
    plt.grid(True)
    plt.tight_layout()
    out = plots_dir / f"plot_{task}_{mode}_{label}.png"
    plt.savefig(out, dpi=160)
    plt.close()
    print(f"Saved {out}")

# Combined graphs by task and label, useful for comparing sequential vs parallel.
groups = {}
for path in files:
    with path.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        continue
    key = (rows[0]["task"], rows[0]["label"])
    groups.setdefault(key, []).append(rows)

for (task, label), series_list in groups.items():
    plt.figure()
    for rows in sorted(series_list, key=lambda rs: rs[0]["mode"]):
        mode = rows[0]["mode"]
        n = [int(r["N"]) for r in rows]
        y = [float(r["avg_seconds"]) for r in rows]
        plt.plot(n, y, marker="o", label=mode)
    plt.xlabel("N - количество задач")
    plt.ylabel("Среднее время выполнения, сек")
    plt.title(f"Сравнение seq/par: {task.upper()}, {label}")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    out = plots_dir / f"compare_{task}_{label}.png"
    plt.savefig(out, dpi=160)
    plt.close()
    print(f"Saved {out}")
