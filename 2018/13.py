from dataclasses import dataclass
from typing import Any, Literal
lazy from collections.abc import Iterable

from aoc_utils import DOWN, LEFT, RIGHT, UP, Vec
from aocd_runner import NO_EXTRA, aocd_run_solver

dirs = "^>v<"
dir_map = {"^": UP, "v": DOWN, "<": LEFT, ">": RIGHT}
turns = {r"\>": "v", "/>": "^", r"\^": "<", "/<": "v", r"\<": "^", r"\v": ">", "/v": "<", "/^": ">"}


def intersection(d: str, state: int) -> tuple[str, int]:
    i = dirs.index(d) + state
    if i >= 4:
        i -= 4
    if i < 0:
        i += 4
    state += 1
    if state > 1:
        state -= 3
    return dirs[i], state


@dataclass
class Cart:
    pos: Vec
    dir: str
    state: int = -1


def solve(inp: str, extra: dict[str, Any] = NO_EXTRA) -> Iterable[tuple[Literal[1, 2], int | str]]:
    carts = []
    mapp = {}

    for y, l in enumerate(inp.splitlines()):
        for x, c in enumerate(l):
            pos = Vec(x, y)
            if c in "<>v^":
                carts.append(Cart(pos, c))
                c = {"<": "-", ">": "-", "^": "|", "v": "|"}[c]  # ruff: ignore[redefined-loop-name]
            if c in r"|-\/+":
                mapp[pos] = c
    do_part1 = True
    while carts:
        for c in sorted(carts, key=lambda x: (x.pos[1], x.pos[0])):
            c.pos += dir_map[c.dir]
            if any(c.pos == c2.pos for c2 in carts if c != c2):
                if do_part1:
                    yield 1, "{},{}".format(*c.pos)
                    do_part1 = False
                carts = [c2 for c2 in carts if c2.pos != c.pos]
            p = mapp[c.pos]
            if p in "|-":
                pass
            elif p in r"\/":
                c.dir = turns[p + c.dir]
            elif p == "+":
                c.dir, c.state = intersection(c.dir, c.state)
        if len(carts) == 1:
            yield 2, "{},{}".format(*carts[0].pos)
            return


if __name__ == "__main__":
    aocd_run_solver(solve)
