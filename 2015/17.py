from collections.abc import Iterable
from itertools import chain, combinations
from typing import Any

from aocd_runner import NO_EXTRA, aocd_run_solver


def solve(inp: str, extra: dict[str, Any] = NO_EXTRA) -> Iterable[tuple[int, int | str]]:
    inp = list(map(int, inp.splitlines()))
    liters = extra.get("liters", 150)
    yield 1, sum(sum(c) == liters for c in chain.from_iterable(combinations(inp, i) for i in range(len(inp))))
    lengths = [len(c) for c in chain.from_iterable(combinations(inp, i) for i in range(len(inp))) if sum(c) == liters]
    yield 2, len([l for l in lengths if l == min(lengths)])


if __name__ == "__main__":
    aocd_run_solver(solve)
