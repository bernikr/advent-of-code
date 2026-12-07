import re
from functools import cache
from typing import TYPE_CHECKING, Literal

from frozendict import frozendict

from aoc_utils import Vec
from aocd_runner import aocd_run_solver

if TYPE_CHECKING:
    from collections.abc import Iterable


@cache
def get_pos(p: str, inst: frozendict[str, tuple[str | None]]) -> Vec:
    match inst[p]:
        case (x, y, None, None, None):
            return Vec(int(x), int(y))
        case (x, y, p2, None, None):
            return Vec(int(x), int(y)) + get_pos(p2, inst)
        case (None, None, None, p1, p2):
            return (get_pos(p1, inst) + get_pos(p2, inst)) / 2  # ty: ignore[invalid-explicit-return]
    raise NotImplementedError


def solve(inp: str) -> Iterable[tuple[Literal[1, 2], int | str]]:
    instructions: frozendict[str, tuple[str | None]] = frozendict(
        {
            a: tuple(b)
            for a, *b in (
                re.match(
                    r"^([A-Z]+) is (?:(?:at )?\+?(\-?\d+),\+?(\-?\d+)(?: from ([A-Z]+))?|between ([A-Z]+) and ([A-Z]+))$",  # ruff: ignore[line-too-long]
                    l,
                ).groups()  # ty: ignore[missing-union-attribute]
                for l in inp.splitlines()
            )
        },
    )  # ty: ignore[invalid-assignment]
    res = get_pos("SHOVEL", instructions)
    yield 1, f"{res[0]},{res[1]}"
    if "X" in instructions:
        res = get_pos("X", instructions)
        yield 2, f"{res[0]},{res[1]}"


if __name__ == "__main__":
    aocd_run_solver(solve)
