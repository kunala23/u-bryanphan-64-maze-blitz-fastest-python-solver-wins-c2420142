"""64-Maze Blitz: fastest exact shortest-path solver (Python 3.13, stdlib only).

Reads one batch file from /input/<id>.in (or $MAKEFUN_INPUT_DIR) and writes one
answer line per maze to /output/<id>.out (or $MAKEFUN_OUTPUT_DIR). If no input
file is mounted, it reads stdin and writes stdout instead (sample-check
fallback only; grading always mounts /input, so file mode is what counts).

Method: bidirectional breadth-first search over a flat bytearray grid padded
with a one-cell wall border, so neighbours never need bounds checks and rows
can never run together. One int list holds both search directions: positive
values are steps-from-S + 1, negative values are -(steps-from-E + 1), and 0
means unvisited. Each layer expands from the smaller frontier, so a start
boxed in a small pocket finishes fast, open grids meet in the middle, and long
serpentine corridors are searched from both ends at once.
"""
import os
import sys

WALL = 35  # ord('#')


def _bfs(grid, w, n, s, e):
    """Shortest 4-directional steps from s to e on the padded flat grid.

    grid is a bytearray of length n with '#' on the border; w is its width.
    s and e are flat indices of 'S' and 'E'. Returns -1 when unreachable.
    """
    dist = [0] * n
    dist[s] = 1
    dist[e] = -1
    front_s = [s]
    front_e = [e]
    ds = 0  # steps from S for the current S frontier
    de = 0  # steps from E for the current E frontier
    while front_s and front_e:
        if len(front_s) <= len(front_e):
            nxt = []
            append = nxt.append
            nd = ds + 2  # dist value stored for the next S layer
            for u in front_s:
                for v in (u - 1, u + 1, u - w, u + w):
                    if grid[v] != WALL:
                        dv = dist[v]
                        if dv == 0:
                            dist[v] = nd
                            append(v)
                        elif dv < 0:
                            return ds + (-dv - 1) + 1
            front_s = nxt
            ds += 1
        else:
            nxt = []
            append = nxt.append
            nd = de + 2  # stored negated for the next E layer
            for u in front_e:
                for v in (u - 1, u + 1, u - w, u + w):
                    if grid[v] != WALL:
                        dv = dist[v]
                        if dv == 0:
                            dist[v] = -nd
                            append(v)
                        elif dv > 0:
                            return (dv - 1) + de + 1
            front_e = nxt
            de += 1
    return -1


def solve(data):
    """Solve every maze in one batch. data is the raw input bytes.

    Returns a list of ints, one per maze, in input order. Parsing uses one
    split() over the whole file (C speed): tokens are T, then per maze R, C
    and R row strings. Each row is copied into the padded grid and 'S'/'E'
    are located with bytes.find while copying, so no second scan is needed.
    """
    toks = data.split()
    total = int(toks[0])
    i = 1
    out = []
    append = out.append
    for _ in range(total):
        r = int(toks[i])
        c = int(toks[i + 1])
        i += 2
        w = c + 2
        n = (r + 2) * w
        grid = bytearray(b'#') * n
        s = -1
        e = -1
        base = w + 1
        for row_i in range(r):
            row = toks[i]
            i += 1
            off = base + row_i * w
            grid[off:off + c] = row
            j = row.find(b'S')
            if j >= 0:
                s = off + j
            j = row.find(b'E')
            if j >= 0:
                e = off + j
        append(_bfs(grid, w, n, s, e))
    return out


def main():
    in_dir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    try:
        names = sorted(os.listdir(in_dir))
    except OSError:
        names = []
    if names:
        name = names[0]
        with open(os.path.join(in_dir, name), 'rb') as f:
            data = f.read()
        answers = solve(data)
        os.makedirs(out_dir, exist_ok=True)
        stem = os.path.splitext(name)[0]
        with open(os.path.join(out_dir, stem + '.out'), 'wb') as f:
            f.write(('\n'.join(map(str, answers)) + '\n').encode('ascii'))
    else:
        data = sys.stdin.buffer.read()
        answers = solve(data)
        sys.stdout.write('\n'.join(map(str, answers)) + '\n')


if __name__ == '__main__':
    main()
