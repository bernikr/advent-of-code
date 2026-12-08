from itertools import count
from typing import TYPE_CHECKING, Any, Literal

from aocd_runner import NO_EXTRA, aocd_run_solver

if TYPE_CHECKING:
    from collections.abc import Iterable


def solve(inp: str, extra: dict[str, Any] = NO_EXTRA) -> Iterable[tuple[Literal[1, 2], int | str]]:
    seed, start, length = [l.split(": ")[1] for l in inp.splitlines()]
    start, length = int(start), int(length)
    s = seed
    for i in count(1):
        if len(s) > start + length:
            yield 1, s[start - 1 : start + length - 1]
            return
        s += s[i - 1 : i * 2 - 1][::-1]
    yield 1, ""


if __name__ == "__main__":
    aocd_run_solver(solve)
