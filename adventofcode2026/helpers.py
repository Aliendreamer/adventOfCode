from pathlib import Path

ROOT = Path(__file__).parent

# (dr, dc) moves
DIRS4 = [(-1, 0), (1, 0), (0, -1), (0, 1)]
DIRS8 = DIRS4 + [(1, 1), (1, -1), (-1, 1), (-1, -1)]


def input_name(test: bool | int = False) -> str:
    """False -> input.txt, True -> test_input.txt, N -> test_inputN.txt"""
    if test is False:
        return "input.txt"
    if test is True or test == 1:
        return "test_input.txt"
    return f"test_input{test}.txt"


def read_input(day: int, test: bool | int = False) -> str:
    return (ROOT / f"day{day}" / input_name(test)).read_text().rstrip("\n")


def read_lines(day: int, test: bool | int = False) -> list[str]:
    return [l.strip() for l in read_input(day, test).splitlines() if l.strip()]


def in_bounds(r: int, c: int, rows: int, cols: int) -> bool:
    return 0 <= r < rows and 0 <= c < cols


# ---- grid / maze helpers ----
from collections import deque

Pos = tuple[int, int]


def read_grid(day: int, test=False) -> list[str]:
    return read_input(day, test).splitlines()


def find(grid: list[str], ch: str) -> Pos:
    for r, row in enumerate(grid):
        if (c := row.find(ch)) != -1:
            return r, c
    raise ValueError(f"{ch!r} not in grid")


def neighbors(grid: list[str], pos: Pos, walls: str = "#", dirs=DIRS4):
    r, c = pos
    for dr, dc in dirs:
        nr, nc = r + dr, c + dc
        if in_bounds(nr, nc, len(grid), len(grid[0])) and grid[nr][nc] not in walls:
            yield nr, nc


def bfs(grid: list[str], start: Pos, walls: str = "#") -> dict[Pos, int]:
    """Shortest step count from start to every reachable cell."""
    dist = {start: 0}
    q = deque([start])
    while q:
        cur = q.popleft()
        for nxt in neighbors(grid, cur, walls):
            if nxt not in dist:
                dist[nxt] = dist[cur] + 1
                q.append(nxt)
    return dist
