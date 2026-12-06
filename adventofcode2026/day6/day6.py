from collections import deque
from math import isqrt

from helpers import read_lines

Graph = dict[int, set[int]]  # light id -> ids of the lights it is wired to


def parse(day: int, test) -> Graph:
    graph: Graph = {}
    for line in read_lines(day, test):
        # "5-7,6,2" -> light 5, connected to 7, 6 and 2
        light, others = line.split("-")
        a = int(light)
        for o in others.split(","):
            b = int(o)
            # wires work both ways, so record the connection on both lights
            graph.setdefault(a, set()).add(b)
            graph.setdefault(b, set()).add(a)
    return graph


def distances(graph: Graph, start: int) -> dict[int, int]:
    """BFS: fewest steps from start to every light."""
    dist = {start: 0}           # light -> fewest steps from start
    queue = deque([start])      # lights waiting to be explored, nearest first
    while queue:
        cur = queue.popleft()
        for nxt in graph[cur]:
            if nxt not in dist:  # first time we reach a light is the shortest way there
                dist[nxt] = dist[cur] + 1
                queue.append(nxt)
    return dist


def farthest(graph: Graph, start: int) -> int:
    """How many steps from start to the light that is farthest away from it."""
    return max(distances(graph, start).values())


def part1_brute(graph: Graph) -> int:
    # the middle light is the one whose farthest light is the closest:
    # in a 3x3 grid the middle reaches everything in 2 steps, a corner needs 4
    # (one BFS per light -> slow)
    return min(graph, key=lambda light: farthest(graph, light))


def grid_positions(graph: Graph) -> dict[int, tuple[int, int]]:
    """Unfold the grid: light -> (row, col), using only 2 BFS runs from corners."""
    n = isqrt(len(graph))       # grid is n x n
    side = n - 1                # steps along one edge, corner to corner
    corners = [light for light, nbrs in graph.items() if len(nbrs) == 2]
    a = corners[0]              # call this corner (0, 0)
    from_a = distances(graph, a)
    # of the other 3 corners, two share an edge with a (side steps away),
    # the third is diagonally opposite (2 * side steps away); take a neighbour corner
    b = next(c for c in corners if from_a[c] == side)   # call this corner (0, side)
    from_b = distances(graph, b)
    # steps from a = row + col, steps from b = row + (side - col); solve for row and col
    return {
        light: ((from_a[light] + from_b[light] - side) // 2,
                (from_a[light] - from_b[light] + side) // 2)
        for light in graph
    }


def part1(graph: Graph) -> int:
    # the middle is `side` steps from BOTH corners, i.e. at (side/2, side/2)
    pos = grid_positions(graph)
    mid = (isqrt(len(graph)) - 1) // 2
    return next(light for light, rc in pos.items() if rc == (mid, mid))


# where lights 1, 2, 3 must end up; the example uses smaller numbers
ANCHORS = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
TEST_ANCHORS = {1: (11, 20), 2: (10, 22), 3: (12, 20)}


def part2(graph: Graph) -> str:
    pos = grid_positions(graph)
    test = len(graph) < 100
    anchors = TEST_ANCHORS if test else ANCHORS
    target = 7 if test else 2026

    # our unfolded grid faces a random way (rotated/mirrored) compared to the real one.
    # light 1 tells us WHERE the grid is, lights 2 and 3 tell us WHICH WAY it faces.
    # e.g. example: real x = 11 - (col change), real y = 20 - (row change), from light 1
    p1, p2, p3 = (pos[i] for i in (1, 2, 3))
    q1, q2, q3 = (anchors[i] for i in (1, 2, 3))
    # moves from light 1 to lights 2 and 3: in our grid (d, row/col) and real (e, x/y)
    d2 = (p2[0] - p1[0], p2[1] - p1[1])
    d3 = (p3[0] - p1[0], p3[1] - p1[1])
    e2 = (q2[0] - q1[0], q2[1] - q1[1])
    e3 = (q3[0] - q1[0], q3[1] - q1[1])
    # find how a row/col move turns into an x/y move (m, a 2x2 table of -1/0/+1 here):
    # m * d2 = e2 and m * d3 = e3, solved with Cramer's rule
    det = d2[0] * d3[1] - d2[1] * d3[0]
    m = [
        [(e2[k] * d3[1] - e3[k] * d2[1]) / det, (e3[k] * d2[0] - e2[k] * d3[0]) / det]
        for k in (0, 1)
    ]

    # same rule works for every light; we only need the target:
    # take its move from light 1, turn it into x/y, add to light 1's real position
    p = pos[target]
    d = (p[0] - p1[0], p[1] - p1[1])
    x = q1[0] + m[0][0] * d[0] + m[0][1] * d[1]
    y = q1[1] + m[1][0] * d[0] + m[1][1] * d[1]
    return f"{round(x)},{round(y)}"
