from helpers import read_input

# the 6 colors in order around the circle; after v it wraps back to r
C = "roygbv"


def parse(day: int, test) -> str:
    # glue all lines into one string of color letters, e.g. "rgbrgb..."
    return "".join(read_input(day, test).split())


def part1(p: str) -> int:
    # we start on r and move forward around the circle to each color in turn.
    # zip("r" + p, p) pairs each color with the one before it: (r, p0), (p0, p1), (p1, p2) ...
    # steps forward from a to b = (index(b) - index(a)) wrapped into 1..6:
    #   r -> o = 1 step, v -> r = 1 step (wraps around), r -> r = 6 steps (a full lap)
    # the "- 1 ... + 1" trick makes "same color" give 6 instead of 0.
    return sum((C.index(b) - C.index(a) - 1) % 6 + 1 for a, b in zip("r" + p, p))


def part2(p: str) -> int:
    # we may reorder the colors; we want the LARGEST total distance.
    # greedy: drain colors in order r, v, b, g, y, o (backwards around the circle).
    #   same color again -> 6 steps (full lap, the most possible)
    #   switching backwards r -> v, v -> b, ... -> 5 steps (the most for a different color)
    # the sort key turns r,o,y,g,b,v (0..5) into r=0, v=1, b=2, g=3, y=4, o=5,
    # then part1 measures the distance of that new order.
    return part1("".join(sorted(p, key=lambda c: -C.index(c) % 6)))
