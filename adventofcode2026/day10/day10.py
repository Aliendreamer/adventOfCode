import heapq
from collections import deque
from functools import cache
from itertools import combinations

from helpers import DIRS4, Pos, bfs, read_input


def parse(day: int, test):
    return [region.splitlines() for region in read_input(day, test).split("\n\n")]


def cells(grid: list[str], ch: str) -> list[Pos]:
    return [(r, c) for r, row in enumerate(grid) for c, x in enumerate(row) if x == ch]


def fewest_moves(grid: list[str]) -> int:
    robots, shelters = cells(grid, "@"), cells(grid, "S")
    # part 1: BFS distance from every robot to every shelter
    dist = [[bfs(grid, robot).get(s, float("inf")) for s in shelters] for robot in robots]

    # pairing: robot i tries each free shelter; taken = bitmask of used shelters.
    # nearest-shelter-each fails when two robots want the same one
    @cache
    def best(i: int, taken: int) -> float:
        if i == len(robots):
            return 0
        return min(
            dist[i][j] + best(i + 1, taken | 1 << j)
            for j in range(len(shelters))
            if not taken >> j & 1
        )

    return int(best(0, 0))


def part1(regions):
    product = 1
    for grid in regions:
        product *= fewest_moves(grid)
    return product


class Robot:
    """Part 2: one robot in its own walled-off section, cells numbered 0..size-1.
    move[k][cell] = where a broadcast in direction k takes it (stays put at a wall)."""

    def __init__(self, grid: list[str], start: Pos):
        cells = sorted(bfs(grid, start))
        index = {pos: i for i, pos in enumerate(cells)}
        self.size = len(cells)
        self.start = index[start]
        self.shelter = next(i for i, (r, c) in enumerate(cells) if grid[r][c] == "S")
        self.move = [
            [index.get((r + dr, c + dc), i) for i, (r, c) in enumerate(cells)]
            for dr, dc in DIRS4
        ]


def pair_distances(a: Robot, b: Robot) -> list[int]:
    """Exact instructions left for just these two robots, from every pair of positions:
    BFS backwards from (shelter a, shelter b)."""
    n = a.size * b.size
    came_from: list[list[int]] = [[] for _ in range(n)]
    for move_a, move_b in zip(a.move, b.move):
        for x in range(a.size):
            for y in range(b.size):
                came_from[move_a[x] * b.size + move_b[y]].append(x * b.size + y)
    goal = a.shelter * b.size + b.shelter
    dist = [-1] * n
    dist[goal] = 0
    queue = deque([goal])
    while queue:
        state = queue.popleft()
        for prev in came_from[state]:
            if dist[prev] == -1:
                dist[prev] = dist[state] + 1
                queue.append(prev)
    return dist


def fewest_broadcasts(grid: list[str]) -> int:
    robots = [Robot(grid, pos) for pos in cells(grid, "@")]
    pairs = [
        (i, j, robots[j].size, pair_distances(robots[i], robots[j]))
        for i, j in combinations(range(len(robots)), 2)
    ]

    # all robots together can't need fewer instructions than their hardest pair
    def estimate(state: tuple[int, ...]) -> int:
        return max((dist[state[i] * size + state[j]] for i, j, size, dist in pairs), default=0)

    start = tuple(robot.start for robot in robots)
    goal = tuple(robot.shelter for robot in robots)
    best = {start: 0}
    # A*: always continue from the state with the lowest (steps so far + estimate)
    heap = [(estimate(start), 0, start)]
    while heap:
        _, steps, state = heapq.heappop(heap)
        if state == goal:
            return steps
        if best[state] < steps:
            continue
        for k in range(4):
            nxt = tuple(robot.move[k][p] for robot, p in zip(robots, state))
            if steps + 1 < best.get(nxt, steps + 2):
                best[nxt] = steps + 1
                heapq.heappush(heap, (steps + 1 + estimate(nxt), steps + 1, nxt))
    raise ValueError("no way to get every robot home")


def part2(regions):
    product = 1
    for grid in regions:
        product *= fewest_broadcasts(grid)
    return product
