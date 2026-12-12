from collections import deque

from helpers import Pos, in_bounds, read_grid

MOVES = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}
OPPOSITE = {"U": "D", "D": "U", "L": "R", "R": "L"}
SHAPES = {"|": "UD", "-": "LR", "F": "DR", "7": "DL", "L": "UR", "J": "UL"}
COST = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
SHAPE_OF = {frozenset(sides): shape for shape, sides in SHAPES.items()}


def parse(day: int, test):
    return read_grid(day, test)


def deduce(grid: list[str], one_loop: bool = False) -> dict[tuple[int, int, str], bool]:
    """Step 1: work out every side we can.
    side[(row, col, dir)] = True (joined) / False (not joined); missing = unknown."""
    rows, cols = len(grid), len(grid[0])
    side: dict[tuple[int, int, str], bool] = {}
    queue: deque[Pos] = deque()
    cells = rows * cols - sum(row.count("#") for row in grid)
    # part 2: joined sides form chains; for each chain end we keep its other end and length
    end: dict[Pos, Pos] = {}
    size: dict[Pos, int] = {}

    def link(a: Pos, b: Pos) -> None:
        # joining a-b glues two chains into one; the new ends are the far ends of both
        ea, eb = end.get(a, a), end.get(b, b)
        if ea == b:  # the loop just closed (only allowed once every cell is in it)
            return
        end[ea], end[eb] = eb, ea
        size[ea] = size[eb] = size.get(ea, 1) + size.get(eb, 1)
        queue.append(ea)
        queue.append(eb)

    def is_trace(r: int, c: int) -> bool:
        return in_bounds(r, c, rows, cols) and grid[r][c] != "#"

    def decide(r: int, c: int, d: str, joined: bool) -> None:
        # a side is shared, so deciding it decides the neighbour's side too;
        # both cells go back in the queue to be looked at again
        if (r, c, d) in side:
            return
        side[(r, c, d)] = joined
        queue.append((r, c))
        dr, dc = MOVES[d]
        nr, nc = r + dr, c + dc
        if is_trace(nr, nc):
            side[(nr, nc, OPPOSITE[d])] = joined
            queue.append((nr, nc))
            if one_loop and joined:
                link((r, c), (nr, nc))

    # facts at the start: edges and # block a side, known traces fix all 4 sides
    for r in range(rows):
        for c in range(cols):
            ch = grid[r][c]
            if ch == "#":
                continue
            for d, (dr, dc) in MOVES.items():
                if not is_trace(r + dr, c + dc):
                    decide(r, c, d, False)
            if ch in SHAPES:
                for d in MOVES:
                    decide(r, c, d, d in SHAPES[ch])

    # BFS, but a cell can come back whenever a neighbour learns something new
    while queue:
        r, c = queue.popleft()
        joined = [d for d in MOVES if side.get((r, c, d)) is True]
        unknown = [d for d in MOVES if (r, c, d) not in side]
        if not unknown:
            continue
        # every trace joins exactly 2 directions:
        # already 2 joined -> the rest are not joined
        if len(joined) == 2:
            for d in unknown:
                decide(r, c, d, False)
        # only just enough sides left -> they must all be joined
        elif len(joined) + len(unknown) == 2:
            for d in unknown:
                decide(r, c, d, True)
        # no small loops: if my chain's other end is my neighbour, joining us would close
        # a loop that misses some cells -> that side is not joined
        if one_loop and len(joined) == 1 and size.get((r, c), 1) < cells:
            other = end.get((r, c))
            for d in unknown:
                dr, dc = MOVES[d]
                if (r + dr, c + dc) == other:
                    decide(r, c, d, False)

    return side


def print_time(grid, side) -> int:
    # step 2: every cell with all 4 sides decided has a known shape -> add its print time
    total = 0
    for r, row in enumerate(grid):
        for c, ch in enumerate(row):
            if ch == "#" or any((r, c, d) not in side for d in MOVES):
                continue
            shape = SHAPE_OF.get(frozenset(d for d in MOVES if side[(r, c, d)]))
            if shape:
                total += COST[shape] * (1 + r + 1000 * c)
    return total


def part1(grid):
    return print_time(grid, deduce(grid))


def part2(grid):
    return print_time(grid, deduce(grid, one_loop=True))
