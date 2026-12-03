from collections import defaultdict
from collections.abc import Iterable
from typing import Any

from tqdm import tqdm

from aoc_utils import Dir, Vec
from aocd_runner import NO_EXTRA, aocd_run_solver

rules1 = {
    ".": ("#", lambda d: d.turn_left()),
    "#": (".", lambda d: d.turn_right()),
}

rules2 = {
    ".": ("W", lambda d: d.turn_left()),
    "W": ("#", lambda d: d),
    "#": ("F", lambda d: d.turn_right()),
    "F": (".", lambda d: d.turn_left().turn_left()),
}


def solve_part(inp, rules, iterations):
    sizex, sizey = len(inp[0]), len(inp)
    mapp = defaultdict(lambda: ".", {Vec(x, y): c for y, l in enumerate(inp) for x, c in enumerate(l)})
    pos = Vec(sizex // 2, sizey // 2)
    dir = Dir.UP
    count = 0
    for _ in tqdm(range(iterations)):
        new_state, action = rules[mapp[pos]]
        mapp[pos] = new_state
        dir = action(dir)
        pos += dir.value
        if new_state == "#":
            count += 1
    return count


def solve(inp: str, extra: dict[str, Any] = NO_EXTRA) -> Iterable[tuple[int, int | str]]:
    inp = inp.splitlines()
    yield 1, solve_part(inp, rules1, extra.get("iterations", 10000))
    yield 2, solve_part(inp, rules2, extra.get("iterations", 10000000))


if __name__ == "__main__":
    aocd_run_solver(solve)
