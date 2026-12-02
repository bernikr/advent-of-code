import operator
import re
from collections import defaultdict
from collections.abc import Iterable
from functools import reduce
from typing import Any

from aocd_runner import NO_EXTRA, aocd_run_solver

p1 = ""
limits = ()


class Bot:
    def __init__(self, id, low, high, bots):
        self.id = id
        self.low = low
        self.high = high
        self.bots = bots
        self.saved_num = None

    def __repr__(self):
        return '<Bot id:"{}">'.format(self.id)

    def append(self, i):
        if self.saved_num is None:
            self.saved_num = i
        else:
            high = max(self.saved_num, i)
            low = min(self.saved_num, i)

            # part1
            if (high, low) == limits:
                global p1
                p1 = self.id

            self.bots[self.low].append(low)
            self.bots[self.high].append(high)


def simulate(a):
    bots = defaultdict(list)
    for b in a["rules"]:
        bots[b[0]] = Bot(*b, bots)
    for v, id in a["input"]:
        bots[id].append(int(v))

    # part2
    return reduce(operator.mul, [bots[f"output {i}"][0] for i in range(3)])


def solve(inp: str, extra: dict[str, Any] = NO_EXTRA) -> Iterable[tuple[int, int | str]]:
    inp = {
        "rules": re.findall(r"^(\w+ \d+) gives low to (\w+ \d+) and high to (\w+ \d+)$", inp, re.MULTILINE),
        "input": re.findall(r"^value (\d+) goes to (\w+ \d+)$", inp, re.MULTILINE),
    }
    global limits
    limits = (extra.get("chip1", 61), extra.get("chip2", 17))
    p2 = simulate(inp)
    yield 1, p1[4:]
    yield 2, p2


if __name__ == "__main__":
    aocd_run_solver(solve)
