from bisect import bisect_right
from itertools import combinations

from helpers import read_grid


def parse(day: int, test) -> set[tuple[int, int]]:
    # set of (row, col) for every tree '#' -> fast "is there a tree here?" lookups
    return {(r, c) for r, row in enumerate(read_grid(day, test)) for c, ch in enumerate(row) if ch == "#"}


def part1(trees: set[tuple[int, int]]) -> int:
    # every square has one top edge: two trees in the same row, side s = c2 - c1.
    # it's a square iff the two trees s rows below are there too.
    # group tree columns by row: {row: [cols sorted left to right]}
    rows: dict[int, list[int]] = {}
    for r, c in sorted(trees):
        rows.setdefault(r, []).append(c)
    # try every pair of trees in the same row as a top edge; True counts as 1
    return sum(
        (r + c2 - c1, c1) in trees and (r + c2 - c1, c2) in trees
        for r, cols in rows.items()
        for c1, c2 in combinations(cols, 2)
    )


def part2(trees: set[tuple[int, int]]) -> int:
    # treat each pair of trees as a DIAGONAL a -> b of the square. the other diagonal has the
    # same midpoint and length, turned 90 degrees:
    #   other corners = (a + b) / 2 +- rot90((b - a) / 2),  rot90(dr, dc) = (-dc, dr)
    #
    # count each square exactly once: of its 4 diagonal directions (d, rot d, -d, -rot d)
    # exactly one points "down-right" (dr >= 0, dc > 0). so for tree a we only look at
    # trees b in rows >= r1 with columns > c1.
    #
    # the corners are whole numbers only when dr + dc is even, so each row's columns are
    # split by parity and we only scan the half that can match.
    rows: dict[int, tuple[list[int], list[int]]] = {}
    for r, c in sorted(trees):
        rows.setdefault(r, ([], []))[c & 1].append(c)
    items = sorted(rows.items())  # rows top to bottom
    # where each row sits in items, so we can start scanning from tree a's own row
    row_index = {r: i for i, (r, _) in enumerate(items)}

    count = 0
    for r1, c1 in trees:
        for r2, by_parity in items[row_index[r1]:]:
            dr, sr = r2 - r1, r1 + r2
            cols = by_parity[(c1 + dr) & 1]  # c2 with dr + dc even
            for c2 in cols[bisect_right(cols, c1):]:  # c2 > c1
                dc, sc = c2 - c1, c1 + c2
                # the other two corners, (a + b +- rot90(b - a)) / 2; >> 1 halves exactly
                count += ((sr - dc) >> 1, (sc + dr) >> 1) in trees and ((sr + dc) >> 1, (sc - dr) >> 1) in trees
    return count
