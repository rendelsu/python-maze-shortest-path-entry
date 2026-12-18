"""Fastest Python 3.13 maze shortest-path solver for make.fun.

Reads the single /input/<id>.in file (MAKEFUN_INPUT_DIR overrides the
directory for local grading), which holds one or more mazes separated by
exactly one empty line, and writes one answer per maze to
/output/<id>.out: the number of 4-directional moves on a shortest path
from S to E, or -1 when E is unreachable.

Algorithm: bidirectional breadth-first search, one whole level at a time,
always expanding the smaller frontier.  The maze bytes are translated in C
speed into a byte grid (0 = open, 1 = wall/newline, 2 = reached from S,
3 = reached from E) with a padding strip of walls appended, so neighbour
offsets of +-1 and +-stride can never wrap around an edge or leave the
grid: the newline at each row end, the padding after the last row, and
Python's negative indexing into that same padding cover every border.
A parallel list records each reached cell's distance from its own side,
which makes meeting edges exact.  A maze with no walls at all is answered
directly with the Manhattan distance.
"""

import os

# Translate table: '#' (35) and '\n' (10) become wall (1), all else open (0).
_TABLE = bytes(1 if i in (10, 35) else 0 for i in range(256))


def solve(chunk):
    """Shortest S->E move count for one maze given as raw bytes."""
    nl = chunk.find(b"\n")
    cols = len(chunk) if nl < 0 else nl
    stride = cols + 1
    start = chunk.find(b"S")
    goal = chunk.find(b"E")

    if b"#" not in chunk:
        sr, sc = divmod(start, stride)
        gr, gc = divmod(goal, stride)
        return abs(sr - gr) + abs(sc - gc)

    marks = bytearray(chunk.translate(_TABLE))
    marks += b"\x01" * (stride + 1)
    dist = [0] * len(marks)
    marks[start] = 2
    marks[goal] = 3

    front_f = [start]
    front_b = [goal]
    depth_f = 0
    depth_b = 0
    best = -1  # shortest meeting walk found so far; -1 means none yet

    while front_f and front_b:
        if len(front_f) <= len(front_b):
            frontier, own, other = front_f, 2, 3
            nd = depth_f + 1
        else:
            frontier, own, other = front_b, 3, 2
            nd = depth_b + 1
        nxt = []
        append = nxt.append
        for p in frontier:
            n = p - 1
            m = marks[n]
            if m == 0:
                marks[n] = own
                dist[n] = nd
                append(n)
            elif m == other:
                cand = nd + dist[n]
                if best < 0 or cand < best:
                    best = cand
            n = p + 1
            m = marks[n]
            if m == 0:
                marks[n] = own
                dist[n] = nd
                append(n)
            elif m == other:
                cand = nd + dist[n]
                if best < 0 or cand < best:
                    best = cand
            n = p - stride
            m = marks[n]
            if m == 0:
                marks[n] = own
                dist[n] = nd
                append(n)
            elif m == other:
                cand = nd + dist[n]
                if best < 0 or cand < best:
                    best = cand
            n = p + stride
            m = marks[n]
            if m == 0:
                marks[n] = own
                dist[n] = nd
                append(n)
            elif m == other:
                cand = nd + dist[n]
                if best < 0 or cand < best:
                    best = cand
        if own == 2:
            front_f = nxt
            depth_f = nd
        else:
            front_b = nxt
            depth_b = nd
        # Any path shorter than `best` would already have produced a
        # meeting candidate once depth_f + depth_b reaches best - 1:
        # along such a path the last S-side cell and first E-side cell
        # would force its length to at least depth_f + depth_b + 1.
        if best >= 0 and depth_f + depth_b >= best - 1:
            return best
    return best


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = None
    for entry in os.listdir(in_dir):
        if entry.endswith(".in"):
            name = entry
            break
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    if data.endswith(b"\n"):
        data = data[:-1]
    answers = [str(solve(chunk)) for chunk in data.split(b"\n\n")]
    os.umask(0o022)
    os.makedirs(out_dir, mode=0o755, exist_ok=True)
    out_name = name[:-3] + ".out"
    with open(os.path.join(out_dir, out_name), "wb") as fh:
        fh.write(("\n".join(answers) + "\n").encode())


if __name__ == "__main__":
    main()
