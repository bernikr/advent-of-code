import heapq
from collections import Counter
from collections.abc import Iterable
from functools import reduce
from operator import itemgetter, mul
from typing import Literal

from aocd_runner import aocd_run_solver


def solve(inp: str) -> Iterable[tuple[Literal[1, 2], int]]:
    inp: list[int] = list(map(int, inp.splitlines()))
    c = Counter(inp)
    yield 1, reduce(mul, map(itemgetter(0), c.most_common(3)))
    yield 2, reduce(mul, map(itemgetter(0), heapq.nsmallest(3, c.items(), key=itemgetter(1))))


if __name__ == "__main__":
    aocd_run_solver(solve)
