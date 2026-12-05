import math
import re
from collections.abc import Iterable
from dataclasses import dataclass

from aoc_utils import Vec, ocr
from aocd_runner import aocd_run_solver


@dataclass
class Point:
    pos: Vec
    vel: Vec


def solve(inp: str) -> Iterable[tuple[int, int | str]]:
    ex = re.compile(r"<\s*(-?\d+),\s*(-?\d+)\s*>")
    inp: list[Point] = [Point(*(Vec(int(c[0]), int(c[1])) for c in ex.findall(l))) for l in inp.splitlines()]
    minspan = math.inf
    max_y_speed = max(abs(p.vel[1]) for p in inp)
    t = 0
    timestep = 0
    while True:
        yvals = [p.pos[1] for p in inp]
        span = max(yvals) - min(yvals)
        last_timestep = timestep
        timestep = max(1, int(span / 2 / max_y_speed) - 5)
        t += timestep
        for p in inp:
            p.pos += p.vel * timestep
        if span < minspan:
            minspan = span
        else:
            t -= timestep + last_timestep
            for p in inp:
                p.pos -= p.vel * (timestep + last_timestep)
            ps = {p.pos - Vec(min(p.pos[0] for p in inp), min(p.pos[1] for p in inp)) for p in inp}
            yield 1, ocr(ps)
            yield 2, t
            return


if __name__ == "__main__":
    aocd_run_solver(solve)
