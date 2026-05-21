#!/usr/bin/env python3
import argparse
import subprocess
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description="Find CPU iteration count close to target seconds.")
parser.add_argument("--target", type=float, default=2.5)
parser.add_argument("--start", type=int, default=80000000)
args = parser.parse_args()

iters = args.start
for _ in range(8):
    start = time.perf_counter()
    subprocess.run([str(ROOT / "cpu_task"), "1", str(iters)], cwd=ROOT, check=True, stdout=subprocess.DEVNULL)
    elapsed = time.perf_counter() - start
    print(f"iterations={iters}, seconds={elapsed:.3f}")
    if 2.0 <= elapsed <= 3.0:
        print(f"Recommended --cpu-iterations {iters}")
        break
    if elapsed <= 0:
        iters *= 2
    else:
        iters = max(1, int(iters * args.target / elapsed))
