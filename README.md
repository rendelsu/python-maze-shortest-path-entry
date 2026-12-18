# Fastest Python 3.13 Maze Shortest-Path Solver

[![make.fun · u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/rendelsu/python-maze-shortest-path-entry/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/rendelsu/python-maze-shortest-path-entry/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

Entry for the make.fun bounty
[u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447):
for every maze in the input file, print the number of moves on a shortest
4-directional path from `S` to `E`, or `-1` when `E` is unreachable.
Scoring is fastest CPU time among entries that pass every hidden test.

## Approach

- The input file holds one or more mazes separated by exactly one empty
  line; it is read as bytes and split once.
- A maze with no walls is answered directly with the Manhattan distance.
- Otherwise the maze bytes are translated at C speed into a byte grid
  (open / wall / reached-from-S / reached-from-E) with a wall padding
  strip appended, so neighbour offsets of ±1 and ±stride can never wrap
  around an edge or leave the grid — row-end newlines, the padding, and
  negative indexing into that padding cover every border, with or without
  a wall border in the maze itself.
- Bidirectional breadth-first search expands one whole level at a time,
  always the smaller frontier, which halves the explored area on open
  grids and stops early when one side is boxed in. A parallel distance
  list makes meeting edges exact, and the search stops as soon as the two
  frontier depths prove no shorter meeting walk can still appear.
- Python 3.13 standard library only; no imports beyond `os`.

## Run

The grader runs `python3 -P -s main.py` with the test mounted at
`/input/<id>.in`; answers are written to `/output/<id>.out`, one per maze.
For local runs, `MAKEFUN_INPUT_DIR` and `MAKEFUN_OUTPUT_DIR` override those
directories.
