"""Usage: python solve.py <day or dayN> [--test [N]] [--all]

  --test      run on test_input.txt
  --test 2    run on test_input2.txt
  --all       run every test_input*.txt, then the real input
"""
import importlib
import sys
import time
from pathlib import Path


def run(mod, day: int, test) -> None:
    from helpers import input_name

    label = input_name(test)
    data = mod.parse(day, test)
    for part, fn in (("1", mod.part1), ("2", mod.part2)):
        start = time.perf_counter()
        result = fn(data)
        ms = (time.perf_counter() - start) * 1000
        print(f"Day {day} [{label}] part {part}: {result}  ({ms:.1f} ms)")


def main() -> None:
    args = " ".join(sys.argv[1:]).split()  # VS Code may pass "--test 2" as one arg
    day = int(next(a for a in args if not a.startswith("-")).removeprefix("day"))
    mod = importlib.import_module(f"day{day}.day{day}")

    if "--all" in args:
        folder = Path(__file__).parent / f"day{day}"
        tests = sorted(
            int(f.stem.removeprefix("test_input") or 1)
            for f in folder.glob("test_input*.txt")
            if f.stat().st_size
        )
        for n in tests:
            run(mod, day, True if n == 1 else n)
        run(mod, day, False)
        return

    test: bool | int = False
    if "--test" in args:
        i = args.index("--test")
        nxt = args[i + 1] if i + 1 < len(args) else ""
        test = int(nxt) if nxt.isdigit() and int(nxt) > 1 else True
    run(mod, day, test)


if __name__ == "__main__":
    main()
