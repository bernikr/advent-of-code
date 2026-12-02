from collections.abc import Iterable
from typing import Any

from aocd_runner import NO_EXTRA, aocd_run_solver


def is_trap(s):
    return s in {"^^.", ".^^", "^..", "..^"}


def next_line(s):
    return "".join("^" if is_trap(("." + s + ".")[i : i + 3]) else "." for i in range(len(s)))


def solve_part(inp, rows):
    lines = [inp]
    for _ in range(rows - 1):
        lines.append(next_line(lines[-1]))
    return sum(c == "." for l in lines for c in l)


def solve(inp: str, extra: dict[str, Any] = NO_EXTRA) -> Iterable[tuple[int, int | str]]:
    yield 1, solve_part(inp, extra.get("n_rows", 40))
    yield 2, solve_part(inp, extra.get("n_rows", 400000))


if __name__ == "__main__":
    aocd_run_solver(solve)
