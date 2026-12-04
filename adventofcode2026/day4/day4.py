from helpers import read_lines


def parse(day: int, test) -> list[str]:
    return read_lines(day, test)


def fits(code: str, p: int) -> bool:
    # instructions of length p repeat, so every position i uses instruction i % p.
    # within each group (same i % p) all readable colors must agree; '?' matches anything.
    return all(len(set(code[k::p]) - {"?"}) <= 1 for k in range(p))


def shortest(code: str) -> int:
    return next(p for p in range(1, len(code) + 1) if fits(code, p))


def part1(codes: list[str]) -> int:
    return sum(shortest(c) for c in codes)


def part2(codes: list[str]) -> int:
    # the whole document is one barcode: glue the lines together
    return shortest("".join(codes))
