from helpers import read_input

C = "roygbv"


def parse(day: int, test) -> str:
    return "".join(read_input(day, test).split())


def part1(p: str) -> int:
    # pair each instruction with the previous position (start on r); distance is 1..6
    return sum((C.index(b) - C.index(a) - 1) % 6 + 1 for a, b in zip("r" + p, p))


def part2(p: str) -> int:
    # greedy = drain colors in order r, v, b, g, y, o
    return part1("".join(sorted(p, key=lambda c: -C.index(c) % 6)))
