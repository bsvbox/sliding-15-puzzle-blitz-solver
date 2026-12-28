# Sliding 15-Puzzle Blitz Solver

Optimal solver for the 4x4 sliding 15-puzzle. Reads 16 integers from stdin and prints the minimum number of single-tile slides.

Method: IDA* search with Manhattan distance plus linear-conflict heuristic, updated incrementally for the affected row and column on each move. Neighbors are tried in order of increasing Manhattan delta. A small embedded C implementation of the same search is compiled on first run for speed, with a pure-Python implementation of the identical algorithm as fallback.

Run: `python3 main.py < sample.txt`

Sample input:
```
2 3 7 4
1 5 0 8
9 6 10 12
13 14 11 15
```
Output: `9`
