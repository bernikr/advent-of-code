import operator
import re
from collections.abc import Iterable
from copy import deepcopy
from itertools import combinations, count
from math import lcm
from typing import Any

from aocd_runner import NO_EXTRA, aocd_run_solver


def part1(a, iters):
    pos = deepcopy(a)
    vel = [[0, 0, 0] for _ in a]

    for _ in range(iters):
        for a, b in combinations(range(len(pos)), 2):
            for i in range(3):
                if pos[a][i] > pos[b][i]:
                    vel[a][i] -= 1
                    vel[b][i] += 1
                elif pos[a][i] < pos[b][i]:
                    vel[a][i] += 1
                    vel[b][i] -= 1
        pos = [tuple(map(operator.add, p, v)) for p, v in zip(pos, vel)]

    return sum(sum(map(abs, p)) * sum(map(abs, v)) for p, v in zip(pos, vel))


def part2(a):
    pos = deepcopy(a)
    vel = [[0, 0, 0] for _ in a]

    start = deepcopy(pos)
    period = [None for _ in range(3)]
    for it in count(start=1):
        for a, b in combinations(range(len(pos)), 2):
            for i in range(3):
                if pos[a][i] > pos[b][i]:
                    vel[a][i] -= 1
                    vel[b][i] += 1
                elif pos[a][i] < pos[b][i]:
                    vel[a][i] += 1
                    vel[b][i] -= 1
        pos = [tuple(map(operator.add, p, v)) for p, v in zip(pos, vel)]
        for i in range(3):
            if period[i] is None and all(p[i] == s[i] for p, s in zip(pos, start)) and all(v[i] == 0 for v in vel):
                period[i] = it
        if all(period):
            break
    return lcm(*period)


def solve(inp: str, extra: dict[str, Any] = NO_EXTRA) -> Iterable[tuple[int, int | str]]:
    iterations = extra.get("iterations", 1000)
    inp = [tuple(map(int, re.match(r"^<x=(-?\d+), y=(-?\d+), z=(-?\d+)>$", l).groups())) for l in inp.splitlines()]
    yield 1, part1(inp, iterations)
    yield 2, part2(inp)


if __name__ == "__main__":
    aocd_run_solver(solve)
