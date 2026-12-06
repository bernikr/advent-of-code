import re
from itertools import count
from typing import TYPE_CHECKING, Any, Literal

from aocd_runner import aocd_run_solver

if TYPE_CHECKING:
    from collections.abc import Iterable


def press(button: tuple[Any, ...], val: int) -> int:
    match button:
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
    raise NotImplementedError(button)


def solve(inp: str) -> Iterable[tuple[Literal[1, 2], int]]:
    buttons = [
        re.match(
            r"^\[(\d+)?([^\d]+)?(\d+)?\]$",
            l,
        ).groups()  # ty: ignore[missing-union-attribute]
        for l in inp.split(" ")
    ]
    states = front = {0}
    for i in count(1):
        front = {press(button, x) for button in buttons for x in front}
        front = {x for x in front if x <= 9999 and x not in states}
        states |= front
        if i == 3:
            yield 1, sum(states)
        if not front:
            break
    yield 2, sum(states)


if __name__ == "__main__":
    aocd_run_solver(solve)
