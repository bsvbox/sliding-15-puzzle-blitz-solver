# Sliding 15-Puzzle Blitz Solver

Optimal solver for the 4x4 sliding 15-puzzle. Reads 16 integers from stdin and prints the minimum number of single-tile slides.

Method: IDA* search with Manhattan distance plus linear-conflict heuristic, updated incrementally for the affected row and column on each move. Neighbors are tried in order of increasing Manhattan delta. Reads boards from /input and writes answers to /output, with stdin/stdout fallback for the brief example.

Run: `python3 main.py < sample.txt`

Sample input:
```
2 3 7 4
1 5 0 8
9 6 10 12
13 14 11 15
```
Output: `9`

[![make.fun · u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012](https://make.fun/badge/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012.svg)](https://make.fun/bounty/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012)
[![rank](https://make.fun/badge/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012/bsvbox/sliding-15-puzzle-blitz-solver/rank.svg)](https://make.fun/bounty/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012)
[![reward](https://make.fun/badge/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012/bsvbox/sliding-15-puzzle-blitz-solver/reward.svg)](https://make.fun/bounty/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012)
