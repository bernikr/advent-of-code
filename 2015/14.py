import re
from collections.abc import Iterable
from typing import Any

from aocd_runner import NO_EXTRA, aocd_run_solver


def solve(inp: str, extra: dict[str, Any] = NO_EXTRA) -> Iterable[tuple[int, int | str]]:
    inp = [
        re.match(r"^(\w+) can fly (\d+) km/s for (\d+) seconds, but then must rest for (\d+) seconds.$", l).groups()
        for l in inp.splitlines()
    ]
    inp = [(a, int(b), int(c), int(d)) for a, b, c, d in inp]

    flying = {r[0]: True for r in inp}
    distance = {r[0]: 0 for r in inp}
    last_state_change = {r[0]: 0 for r in inp}
    points = {r[0]: 0 for r in inp}
    for i in range(1, extra.get("t", 2503) + 1):
        for r in inp:
            n = r[0]
            if flying[n]:
                distance[n] += r[1]
                if i - last_state_change[n] == r[2]:
                    flying[n] = False
                    last_state_change[n] = i
            elif i - last_state_change[n] == r[3]:
                flying[n] = True
                last_state_change[n] = i
        for r, v in distance.items():
            if v == max(distance.values()):
                points[r] += 1
    yield 1, max(distance.values())
    yield 2, max(points.values())


if __name__ == "__main__":
    aocd_run_solver(solve)
