---
name: advent-day
description: Use when creating or solving an Advent of Code day in this repo, in any year or language, such as "day 9", "create days 9 to 12", "let's do day 10", "part 2 is out", or when the user pastes a puzzle description or input.
---

# Advent of Code: create and solve a day

## Core principle

The goal is for the user to **understand** each solution. Writing the code is the easy part and Claude may do it, but the day isn't finished until the user can explain the approach in their own words. Go slowly, one step at a time.

## Find the year's setup

Work in the current year's `adventofcodeYYYY/` folder. If it doesn't exist, use the `advent-setup` skill first. Before writing code, look at that year's helpers, runner and most recent day, and follow their style.

| Year | Language | Create a day | Run |
|---|---|---|---|
| 2023 | C# (.NET) | add to `days/` | `dotnet run` |
| 2024 | JavaScript | `dayN/` folder | `node` |
| 2025 | Dart | `dayN/dayN.dart`, wire `runDayN()` into `solve.dart` | `dart run solve.dart` |
| 2026 | Python 3.12 | `python3 new_day.py N` | `python3 solve.py N [--test [K]] [--all]` from `adventofcode2026/` |

## Workflow for a day

1. **Create the day** with that year's new-day script. Creating several days ahead is fine, but solve them one at a time.
2. **Get the puzzle.** Claude can't see adventofcode.com. Ask the user to paste the description. Write the example into `test_input.txt` (extra examples go in `test_input2.txt` and so on), and the user's input into `input.txt`.
3. **Talk through the approach first.** Before writing code, restate the problem briefly, give the expected example answer, and propose an algorithm. Wait for the user to engage.
4. **Write the code.** Keep parsing separate from the parts, and use that year's helpers instead of reimplementing them. Only use the standard library unless the user agrees to a package. Don't add comments yet.
5. **Verify on the example**, comparing with the puzzle's example answer. Only then run the real input.
6. **Walk through it by hand** on the example, one step at a time (for example, BFS rings outward from the start), until the user can explain it back.
7. **Then add comments.** Write short plain-language comments that match what was discussed. Never comment a day before that conversation has happened.
8. **Part 2** appears only after the user submits part 1. Ask them to paste it, then repeat steps 3 to 7.
9. **Commit** when the user asks. Use the existing message style, and say what the trick was:
   `YYYY day N in <language>: <one-line idea, e.g. gaussian elimination for X>`

## Common mistakes

- Running the real input before the example passes.
- Writing explanatory comments before the user has talked the approach through.
- Rushing several days or both parts in one go, when the user wants to go slowly.
- Guessing the puzzle text. Always ask the user to paste it.
- Simulating a huge part 2 ("do it 10^14 times") step by step. Look for a closed form, a cycle, or a way to trace back instead.
- When something is slow, reaching for a library instead of a better algorithm (pruning, sets, binary search, math, memoisation, cycle detection).
- 2026: `read_lines` strips lines and drops blank ones. Use `read_input` or `read_grid` when blank lines or leading spaces matter.
