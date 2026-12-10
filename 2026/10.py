import operator
from functools import cache, reduce
from typing import TYPE_CHECKING, Literal

from frozendict import frozendict

from aoc_utils import Vec, a_star, create_map, dirs4
from aocd_runner import aocd_run_solver

if TYPE_CHECKING:
    from collections.abc import Iterable


@cache
def solve_single_robot(robot: Vec[int], shelters: frozenset[Vec[int]], mapp: frozendict[Vec[int], str]) -> int:
    return int(
        a_star(
            set(shelters),
            robot,
            lambda p: (p + d for d in dirs4 if mapp.get(p + d, "#") != "#"),
            lambda p: min((p - s).manhattan() for s in shelters),
            lambda _a, _b: 1,
        )[1],
    )


def part1(mapp: frozendict[Vec[int], str]) -> int:
    robots = {v for v, c in mapp.items() if c == "@"}
    shelters = frozenset(v for v, c in mapp.items() if c == "S")
    return sum(solve_single_robot(r, shelters, mapp) for r in robots)


@cache
def try_step(p: Vec[int], d: Vec[int], mapp: frozendict[Vec[int], str]) -> Vec[int]:
    return p + d if mapp.get(p + d, "#") != "#" else p


def part2(mapp: frozendict[Vec[int], str]) -> int:
    robots = frozenset(v for v, c in mapp.items() if c == "@")
    shelters = frozenset(v for v, c in mapp.items() if c == "S")

    return int(
        a_star(
            [robots],
            shelters,
            lambda ps: (frozenset(try_step(p, d, mapp) for p in ps) for d in dirs4),
            lambda ps: max(solve_single_robot(r, shelters, mapp) for r in ps),
            lambda _a, _b: 1,
        )[1],
    )


def solve(inp: str) -> Iterable[tuple[Literal[1, 2], int | str]]:
    maps: list[frozendict[Vec[int], str]] = [frozendict(create_map(m)) for m in inp.split("\n\n")]
    yield 1, reduce(operator.mul, (part1(m) for m in maps))
    yield 2, reduce(operator.mul, (part2(m) for m in maps))


if __name__ == "__main__":
    aocd_run_solver(solve)
