#!/usr/bin/env python3
import argparse
from pathlib import Path

parser = argparse.ArgumentParser(description="Generate base input files for OS Lab 6 I/O experiment.")
parser.add_argument("--files", type=int, default=20, help="Number of base files to create")
parser.add_argument("--count", type=int, default=500000, help="Number of integers in each file; tune for 2-3 seconds per io_task run")
parser.add_argument("--out", default="base_files", help="Output directory")
args = parser.parse_args()

out = Path(args.out)
out.mkdir(parents=True, exist_ok=True)
for i in range(1, args.files + 1):
    path = out / f"file_{i}.txt"
    with path.open("w", encoding="ascii") as f:
        f.write(str(args.count))
        for j in range(args.count):
            f.write(" ")
            f.write(str((i * 1000003 + j) % 1000000))
        f.write("\n")
print(f"Created {args.files} files in {out.resolve()}, count={args.count}")
