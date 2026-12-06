import re

from helpers import read_lines

Button = tuple  # ("app", "A") | ("mul", A) | ("div", A) | ("rep", "A", "B") | ("oct",) | ("bksp",)


def parse_button(tok: str) -> Button:
    if tok == "oct":
        return ("oct",)
    if tok == "bksp":
        return ("bksp",)
    if tok.startswith("*"):
        return ("mul", int(tok[1:]))
    if tok.startswith("/"):
        return ("div", int(tok[1:]))
    if "->" in tok:
        a, b = tok.split("->")
        return ("rep", a, b)
    return ("app", tok)


def parse(day: int, test) -> list[list[Button]]:
    # one microwave (row of buttons) per line
    return [[parse_button(t) for t in re.findall(r"\[([^\]]+)\]", line)] for line in read_lines(day, test)]


def press(v: int, b: Button) -> int:
    match b:
        case ("app", a):
            return int(a) if v == 0 else int(f"{v}{a}")
        case ("mul", a):
            return v * a
        case ("div", a):
            return v // a
        case ("rep", a, c):
            return int(str(v).replace(a, c))
        case ("oct",):
            return int(oct(v)[2:])
        case ("bksp",):
            return v // 10
        case _:
            # never happens with parse_button, but tells the type checker every path returns
            raise ValueError(f"unknown button: {b}")


def reachable(buttons: list[Button], presses: int | None = 3, limit: int | None = None) -> set[int]:
    """All values reachable from 0 in <= presses presses (None = unlimited).
    With limit, a press whose result would exceed limit does nothing."""
    seen = {0}              # every number found so far (we start on 0)
    frontier = {0}          # numbers that were new in the last round
    step = 0
    # part 1: stop after `presses` rounds; part 2 (presses=None): stop when a round finds nothing new
    while frontier and (presses is None or step < presses):
        nxt = set()
        for v in frontier:              # each number from last round...
            for b in buttons:           # ...press every button on it (repeats allowed)
                w = press(v, b)
                if limit is None or w <= limit:   # too many digits -> button does nothing
                    nxt.add(w)
        frontier = nxt - seen           # keep only numbers we haven't seen before
        seen |= frontier                # remember them
        step += 1
    return seen


def part1(machines: list[list[Button]]) -> int:
    return sum(sum(reachable(m)) for m in machines)


def part2(machines: list[list[Button]]) -> int:
    # any number of presses, screen capped at 4 digits -> at most 10000 states
    return sum(sum(reachable(m, None, 9999)) for m in machines)
