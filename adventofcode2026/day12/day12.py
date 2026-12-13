import heapq
import re
from collections import deque

from helpers import read_input

SIDES = "ULDR"
STEP = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}
OPPOSITE = {"U": "D", "D": "U", "L": "R", "R": "L"}
INF = float("inf")
EXPANSIONS = 8

Rooms = dict[str, tuple[list[str], list[str]]]  # name -> (recursive grid, mundane grid)
Doors = dict[tuple[str, str], float]  # (from side, to side) -> steps
Port = tuple[int, int, str]  # (row, col of a sub-block, side)


def parse(day: int, test) -> Rooms:
    rooms: Rooms = {}
    pattern = r'Room "(.)":\n\n((?:[^\n]+\n)+)\n((?:[^\n]+\n?)+)'
    for m in re.finditer(pattern, read_input(day, test) + "\n"):
        rooms[m.group(1)] = (m.group(2).split(), m.group(3).split())
    return rooms


def mundane_doors(grid: list[str]) -> Doors:
    # level 0: BFS inside one mundane room between its 4 middle doors
    n = len(grid)
    mid = n // 2
    door = {"U": (0, mid), "D": (n - 1, mid), "L": (mid, 0), "R": (mid, n - 1)}
    doors: Doors = {}
    for a in SIDES:
        dist = {door[a]: 0}
        queue = deque([door[a]])
        while queue:
            r, c = queue.popleft()
            for dr, dc in STEP.values():
                nr, nc = r + dr, c + dc
                if 0 <= nr < n and 0 <= nc < n and grid[nr][nc] == "." and (nr, nc) not in dist:
                    dist[(nr, nc)] = dist[(r, c)] + 1
                    queue.append((nr, nc))
        for b in SIDES:
            doors[(a, b)] = dist.get(door[b], INF)
    return doors


def expand(names: list[str], below: dict[str, Doors]) -> Doors:
    """One level up: a block made of n x n sub-blocks, each acting as a 4-door room
    with the distances from the level below. Returns the block's own 4-door distances."""
    n = len(names)
    mid = n // 2

    def neighbours(port: Port):
        i, j, side = port
        # through the sub-block to one of its other doors
        for other in SIDES:
            steps = below[names[i][j]][(side, other)]
            if other != side and steps < INF:
                yield (i, j, other), steps
        # one step through the door into the next sub-block
        dr, dc = STEP[side]
        if 0 <= i + dr < n and 0 <= j + dc < n:
            yield (i + dr, j + dc, OPPOSITE[side]), 1

    def dijkstra(start: Port) -> dict[Port, float]:
        dist: dict[Port, float] = {start: 0}
        heap: list[tuple[float, Port]] = [(0, start)]
        while heap:
            d, port = heapq.heappop(heap)
            if d > dist[port]:
                continue
            for nxt, steps in neighbours(port):
                if d + steps < dist.get(nxt, INF):
                    dist[nxt] = d + steps
                    heapq.heappush(heap, (d + steps, nxt))
        return dist

    edge: list[Port] = (
        [(0, j, "U") for j in range(n)] + [(n - 1, j, "D") for j in range(n)]
        + [(i, 0, "L") for i in range(n)] + [(i, n - 1, "R") for i in range(n)]
    )
    middle = {"U": (0, mid, "U"), "D": (n - 1, mid, "D"), "L": (mid, 0, "L"), "R": (mid, n - 1, "R")}

    # the trick only holds if every non-middle edge door is a dead end:
    # it must not reach any other door on the block's edge
    for port in edge:
        if port not in middle.values():
            reach = dijkstra(port)
            assert not any(p != port and p in reach for p in edge), "a side door leads somewhere"

    doors: Doors = {}
    for a in SIDES:
        dist = dijkstra(middle[a])
        for b in SIDES:
            doors[(a, b)] = dist.get(middle[b], INF)
    return doors


def part1(rooms: Rooms):
    # level 0 = mundane rooms; each expansion wraps one more recursive level around them
    level = {name: mundane_doors(mundane) for name, (_, mundane) in rooms.items()}
    for _ in range(EXPANSIONS + 1):
        level = {name: expand(recursive, level) for name, (recursive, _) in rooms.items()}
    return int(level["T"][("L", "R")])


def part2(rooms: Rooms):
    return None
