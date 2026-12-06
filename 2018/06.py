from collections import Counter
from collections.abc import Iterable
from operator import itemgetter
from typing import Any

from aocd_runner import NO_EXTRA, aocd_run_solver


def distance(i: tuple[int, ...], j: tuple[int, ...]) -> int:
    return sum(abs(a - b) for a, b in zip(i, j))


def closest(c: tuple[int, int], l: list[tuple[int, ...]]) -> int | None:
    next_points = sorted(((i, distance(c, x)) for i, x in enumerate(l)), key=itemgetter(1))
    if next_points[0][1] == next_points[1][1]:
        return None
    return next_points[0][0]


def part1(a: list[tuple[int, ...]]) -> int:
    area = {}
    infinite_areas = set()
    x_min, x_max = min(x[0] for x in a), max(x[0] for x in a)
    y_min, y_max = min(x[1] for x in a), max(x[1] for x in a)
    for i in range(x_min, x_max + 1):
        for j in range(y_min, y_max + 1):
            area[i, j] = closest((i, j), a)
            if i in {x_min, x_max} or j in {y_min, y_max}:
                infinite_areas.add(area[i, j])
    return max(c for a, c in Counter(area.values()).items() if a not in infinite_areas)


def part2(a: list[tuple[int, ...]], max_sum: int) -> int:
    area = {}
    x_min, x_max = min(x[0] for x in a), max(x[0] for x in a)
    y_min, y_max = min(x[1] for x in a), max(x[1] for x in a)
    for i in range(x_min, x_max + 1):
        for j in range(y_min, y_max + 1):
            area[i, j] = sum(distance((i, j), c) for c in a) < max_sum
    return sum(area.values())


def solve(inp: str, extra: dict[str, Any] = NO_EXTRA) -> Iterable[tuple[int, int | str]]:
    max_sum = extra.get("max_sum", 10000)
    inp: list[tuple[int, ...]] = [tuple(map(int, l.split(", "))) for l in inp.splitlines()]
    yield 1, part1(inp)
    yield 2, part2(inp, max_sum)


if __name__ == "__main__":
    aocd_run_solver(solve)
