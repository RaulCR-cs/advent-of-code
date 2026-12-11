"""Advent of Code runner. Save your input as inputs/dayNN.txt (never commit inputs: AoC rules).
  python run.py 1      # runs days/day01.py on inputs/day01.txt
Write the solutions yourself. AI help is only for explaining concepts or reviewing a day you've already solved."""
import importlib, sys, time
day = int(sys.argv[1]); name = f"day{day:02d}"
mod = importlib.import_module(f"days.{name}")
data = open(f"inputs/{name}.txt").read().rstrip("\n")
for part in ("part1", "part2"):
    t = time.perf_counter(); ans = getattr(mod, part)(data)
    print(f"{part}: {ans}  ({(time.perf_counter() - t) * 1000:.1f} ms)")
