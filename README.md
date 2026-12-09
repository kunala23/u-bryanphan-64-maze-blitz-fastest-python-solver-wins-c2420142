# 64-Maze Blitz: Fastest Python Solver Wins

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/kunala23/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/kunala23/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Exact shortest-path solver for batches of grid mazes, written for the
[64-Maze Blitz](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
bounty on make.fun. For each maze it finds the fewest 4-directional steps
from `S` to `E`, or `-1` when `E` cannot be reached.

## How it works

`main.py` (Python 3.13, standard library only) reads the batch from
`/input/<id>.in` and writes one answer line per maze to `/output/<id>.out`
(`$MAKEFUN_INPUT_DIR` / `$MAKEFUN_OUTPUT_DIR` override the directories when
set; with no input file mounted it falls back to stdin/stdout for the public
sample check).

The solver is a **bidirectional breadth-first search** over a flat bytearray
grid padded with a one-cell wall border, so neighbours never need bounds
checks and rows can never run together. One int list holds both directions
(positive = steps from `S` + 1, negative = -(steps from `E` + 1)), and each
layer expands from the smaller frontier — a start boxed in a small pocket
finishes fast, open grids meet in the middle, and long serpentine corridors
are searched from both ends at once.

## Local check

The kit's local grading passes 3/3 public examples (score 100/100), and the
solver was cross-checked against an independent reference BFS on random,
corridor, open, dense-wall and serpentine batches up to ~246,000 cells
(practice test: ~0.06 s wall on this machine; cap is 0.75 s per test).

## License

MIT — see [LICENSE](LICENSE).
