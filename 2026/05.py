import re
from collections.abc import Iterable
from itertools import count
from typing import Any, reveal_type

from aocd_runner import aocd_run_solver


def apply(act: tuple[Any, ...], val: int) -> int:
    match act:
        case (x, None, None):
            return val * 10 + int(x)
        case (None, "*", x):
            return val * int(x)
        case (None, "/", x):
            return val // int(x)
        case (x, "->", y):
            return int(str(val).replace(x, y))
        case (None, "oct", None):
            return int(format(val, "o"))
        case (None, "bksp", None):
            return val // 10
    raise NotImplementedError(act)


def solve(inp: str) -> Iterable[tuple[int, int | str]]:
    inp: list[tuple[str | Any, ...]] = [re.match(r"^\[(\d+)?([^\d]+)?(\d+)?\]$", l).groups() for l in inp.split(" ")]  # ty: ignore[missing-union-attribute]
    reveal_type(inp)
    states = front = {0}
    for i in count(1):
        front = {apply(action, x) for action in inp for x in front}
        front = {x for x in front if x <= 9999 and x not in states}
        states |= front
        if i == 3:
            yield 1, sum(states)
        if not front:
            break
    yield 2, sum(states)


if __name__ == "__main__":
    aocd_run_solver(solve)
