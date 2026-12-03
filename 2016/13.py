from collections.abc import Iterable
from itertools import count
from typing import Any

from aoc_utils import Vec, dirs4
from aocd_runner import aocd_run_solver
from aocd_runner.helper import NO_EXTRA


def is_wall(c: Vec, fav: int) -> bool:
    x, y = c
    if x < 0 or y < 0:
        return True
    return sum(int(i) for i in format(x * x + 3 * x + 2 * x * y + y + y * y + fav, "b")) % 2 != 0


# TODO: example is missing extra parameter
def solve(inp: str, extra: dict[str, Any] = NO_EXTRA) -> Iterable[tuple[int, int | str]]:
    goal = Vec(extra.get("goal_x", 31), extra.get("goal_y", 39))
    done = [False, False]
    inp = int(inp)
    boundary = {Vec(1, 1)}
    visited = boundary.copy()
    for i in count(1):
        nb = set()
        for b in boundary:
            for d in dirs4:
                nc = b + d
                if nc == goal:
                    yield 1, i
                    done[0] = True
                if nc not in visited and not is_wall(nc, inp):
                    nb.add(nc)
                    visited.add(nc)
        boundary = nb
        if i == 50:
            yield 2, len(visited)
            done[1] = True
        if all(done):
            break


if __name__ == "__main__":
    aocd_run_solver(solve)
