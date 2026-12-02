from collections import Counter
from collections.abc import Iterable
from itertools import chain, pairwise, starmap

from aocd_runner import aocd_run_solver


def solve(inp: str) -> Iterable[tuple[int, int | str]]:
    yield 1, distance(inp)

    c = Counter(inp)
    yield 2, distance(sorted(c.keys(), key="rvbgyo".index)) + sum(v - 1 for v in c.values()) * 6


def distance(inp: Iterable[str]) -> int:
    return sum(starmap(pair_distance, pairwise(chain("r", inp))))


def pair_distance(a: str, b: str) -> int:
    order = "roygbv"
    d = order.index(b) - order.index(a)
    return d if d > 0 else d + 6


if __name__ == "__main__":
    aocd_run_solver(solve)
