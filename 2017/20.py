import re
from collections import Counter
from collections.abc import Iterable

from aoc_utils import Vec
from aocd_runner import aocd_run_solver


def move(p):
    pos, vel, acc = p
    vel += acc
    pos += vel
    return pos, vel, acc


def part2(inp):
    parts = inp
    for _ in range(100):
        collisions = [p for p, n in Counter(p for p, _, _ in parts).items() if n > 1]
        parts = [move(p) for p in parts if p[0] not in collisions]
    return len(parts)


def solve(inp: str) -> Iterable[tuple[int, int | str]]:
    inp = [
        tuple(
            Vec(*map(int, x.split(","))) for x in re.match(r"^p=<([\d\s\,\-]+)>, v=<([\d\s\,\-]+)>, a=<([\d\s\,\-]+)>$", l).groups()
        )
        for l in inp.splitlines()
    ]
    yield 1, min(((a.manhatten(), v.manhatten(), p.manhatten(), n) for n, (p, v, a) in enumerate(inp)))[3]
    yield 2, part2(inp)


if __name__ == "__main__":
    aocd_run_solver(solve)
