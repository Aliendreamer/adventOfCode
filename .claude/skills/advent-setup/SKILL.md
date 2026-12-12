---
name: advent-setup
description: Use when starting a new Advent of Code year in this repo, such as "start 2027", "set up advent", or "new year, new language", or when the current year has no adventofcodeYYYY folder yet.
---

# Advent of Code: set up a new year

## Core principle

Every year lives in its own `adventofcodeYYYY/` folder and uses a different language. Setting up a year means picking the language and building the same small toolkit each time, so that solving a day (the `advent-day` skill) works the same way in any language.

## Past years

| Year | Language | Layout | Run |
|---|---|---|---|
| 2023 | C# (.NET) | `days/`, `Program.cs`, `helpers.cs`, `Extensions.cs` | `dotnet run` |
| 2024 | JavaScript | `dayN/` folders | `node` |
| 2025 | Dart | `dayN/dayN.dart` exporting `runDayN()`, wired into `solve.dart` | `dart run solve.dart` |
| 2026 | Python 3.12 | `dayN/dayN.py` with `parse`, `part1`, `part2`, plus `helpers.py` | `python3 new_day.py N`, `python3 solve.py N [--test [K]] [--all]` |

2026 is the reference design. Copy its shape into the new language.

## Steps

1. **Ask which language** the user wants this year. Don't pick one for them.
2. **Check the toolchain** is installed, using its version command. If it's missing, tell the user and suggest they install it with `! <command>`.
3. **Create `adventofcodeYYYY/`** with these three pieces, written in that language using only its standard library:

   | Piece | What it does |
   |---|---|
   | helpers | Read `dayN/input.txt` or `dayN/test_inputK.txt` as text, lines or a grid. Grid helpers: 4- and 8-direction moves, in-bounds check, find a character, neighbours, BFS distances. |
   | new-day script | `new_day N` creates `dayN/` with a template (parse, part 1, part 2) and empty `input.txt` and `test_input.txt`. It never overwrites an existing file. |
   | runner | `solve N [--test [K]] [--all]` loads day N, parses once, runs both parts and prints each answer with its time in ms. `--all` runs every non-empty test input, then the real one. |

4. **Smoke test:** scaffold day 1, put a line in `test_input.txt`, and run the runner with `--test`. It should print both parts (the template returns nothing yet) without errors.
5. **Add the year** to the table in this skill and to the one in `advent-day`.
6. **Commit** when the user asks: `YYYY setup in <language>: helpers, new_day, solve`.

## Common mistakes

- Choosing the language yourself.
- Adding packages or a package manager setup. Stick to the standard library unless the user agrees.
- Building more than the three pieces before day 1. Helpers grow as the puzzles need them.
- Forgetting the timing output. It's how slow solutions get noticed.
