"""Fastest maze shortest-path solver.

Each test file holds several mazes separated by one empty line.
For each maze, print the fewest moves from S to E (4-directional,
never through '#'), or -1 when unreachable.

Bidirectional BFS over the raw bytes: the grid is padded with a
wall border so neighbour checks need no bounds tests, visited is
a bytearray stamped per side, and frontiers are plain lists of
flat indices. Both sides expand level by level, always the
smaller frontier, and meet in the middle. Unreachable mazes
print -1.
"""

import os


def solve_maze(rows):
    r_count = len(rows)
    c_count = len(rows[0])
    width = c_count + 2
    grid = bytearray(b"#" * width)
    start = goal = -1
    for r, row in enumerate(rows):
        base = (r + 1) * width
        grid += b"#" + row + b"#"
        s = row.find(83)  # 'S'
        if s >= 0:
            start = base + s + 1
        e = row.find(69)  # 'E'
        if e >= 0:
            goal = base + e + 1
    grid += b"#" * width

    # dist_a / dist_b: -1 unseen, else distance from S / from E.
    size = len(grid)
    dist_a = [-1] * size
    dist_b = [-1] * size
    dist_a[start] = 0
    dist_b[goal] = 0
    front_a = [start]
    front_b = [goal]
    depth_a = depth_b = 0
    wall = 35  # '#'
    best = -1

    while front_a and front_b:
        if best >= 0 and depth_a + depth_b >= best:
            break
        if len(front_a) <= len(front_b):
            depth_a += 1
            nxt = []
            append = nxt.append
            for cell in front_a:
                for nb in (cell - width, cell + width, cell - 1, cell + 1):
                    if grid[nb] != wall and dist_a[nb] < 0:
                        if dist_b[nb] >= 0:
                            total = depth_a + dist_b[nb]
                            if best < 0 or total < best:
                                best = total
                        dist_a[nb] = depth_a
                        append(nb)
            front_a = nxt
        else:
            depth_b += 1
            nxt = []
            append = nxt.append
            for cell in front_b:
                for nb in (cell - width, cell + width, cell - 1, cell + 1):
                    if grid[nb] != wall and dist_b[nb] < 0:
                        if dist_a[nb] >= 0:
                            total = depth_b + dist_a[nb]
                            if best < 0 or total < best:
                                best = total
                        dist_b[nb] = depth_b
                        append(nb)
            front_b = nxt
    return best


def solve(data):
    answers = []
    rows = []
    for line in data.split(b"\n"):
        if line:
            rows.append(line)
        elif rows:
            answers.append(str(solve_maze(rows)))
            rows = []
    if rows:
        answers.append(str(solve_maze(rows)))
    return "\n".join(answers) + "\n"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        names = [n for n in os.listdir(in_dir) if n.endswith(".in")]
    except OSError:
        names = []
    if names:
        os.makedirs(out_dir, exist_ok=True)
        for name in sorted(names):
            with open(os.path.join(in_dir, name), "rb") as f:
                data = f.read()
            with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as f:
                f.write(solve(data))
    else:
        import sys

        sys.stdout.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
