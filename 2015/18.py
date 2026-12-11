import itertools
from collections.abc import Iterable
from typing import Any

from aocd_runner import NO_EXTRA, aocd_run_solver

directions = [(1, 1), (1, 0), (1, -1), (0, 1), (0, -1), (-1, 1), (-1, 0), (-1, -1)]


def simulate(m, rounds, stuck_corners=False):
    def neighbors(m, x, y):
        return [m[x + i][y + j] for i, j in directions if 0 <= x + i < len(m) and 0 <= y + j < len(m[x])].count("#")

    rules = {
        ".": lambda m, x, y: "#" if neighbors(m, x, y) == 3 else ".",
        "#": lambda m, x, y: "#" if 2 <= neighbors(m, x, y) <= 3 else ".",
    }

    pattern = m
    size = len(m)
    for _ in range(rounds):
        if stuck_corners:
            for x, y in itertools.product([0, size - 1], repeat=2):
                pattern[x][y] = "#"
        pattern = [[rules[s](pattern, x, y) for y, s in enumerate(row)] for x, row in enumerate(pattern)]
    if stuck_corners:
        for x, y in itertools.product([0, size - 1], repeat=2):
            pattern[x][y] = "#"
    return pattern


def solve(inp: str, extra: dict[str, Any] = NO_EXTRA) -> Iterable[tuple[int, int | str]]:
    inp: list[list[str]] = [list(l) for l in inp.splitlines()]
    iters = extra.get("iterations", 100)
    yield 1, sum(row.count("#") for row in simulate(inp, iters, False))
    yield 2, sum(row.count("#") for row in simulate(inp, iters, True))


if __name__ == "__main__":
    aocd_run_solver(solve)
