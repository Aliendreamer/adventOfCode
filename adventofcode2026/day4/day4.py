from helpers import read_lines


def parse(day: int, test) -> list[str]:
    # one code per line, e.g. "o??v???y"
    return read_lines(day, test)


def fits(code: str, p: int) -> bool:
    # can this code be a pattern of length p repeated over and over?
    # if so, positions 0, p, 2p, ... must all be the same color,
    # positions 1, p+1, 2p+1, ... must all be the same color, and so on.
    # code[k::p] picks exactly one such group (start at k, jump by p).
    # '?' is unreadable and matches anything, so we drop it: set(...) - {"?"}.
    # the group is fine if at most 1 distinct color is left.
    return all(len(set(code[k::p]) - {"?"}) <= 1 for k in range(p))


def shortest(code: str) -> int:
    # try lengths 1, 2, 3, ... and return the first one that fits
    # (length == whole code always fits, so this always finds an answer)
    return next(p for p in range(1, len(code) + 1) if fits(code, p))


def part1(codes: list[str]) -> int:
    # shortest repeating length of each line, added up
    return sum(shortest(c) for c in codes)


def part2(codes: list[str]) -> int:
    # the whole document is one barcode: glue the lines together
    return shortest("".join(codes))
