from aocd_runner import NO_EXTRA, aocd_run_solver
from typing import Any
from collections.abc import Iterable
import itertools
import re
from collections import defaultdict


def get_dependencies(rules):
    dep = defaultdict(list)
    for prev_step, next_step in rules:
        dep[next_step].append(prev_step)
        if prev_step not in dep:
            dep[prev_step] = []
    return dict(dep)


def part1(a):
    dep = get_dependencies(a)
    order = []
    while len(dep) > 0:
        next_step = min(dep.keys(), key=lambda x: (len(dep[x]), x))
        order.append(next_step)
        del dep[next_step]
        for l in dep.values():
            if next_step in l:
                l.remove(next_step)
    return "".join(order)


def part2(a, delay, n_workers):
    dep = get_dependencies(a)
    workers = []
    for t in itertools.count():
        for finished, step in workers.copy():
            if finished == t:
                for l in dep.values():
                    if step in l:
                        l.remove(step)
                workers.remove((finished, step))
        while len(workers) < n_workers and any(len(l) == 0 for l in dep.values()):
            next_step = min(s for s in dep.keys() if len(dep[s]) == 0)
            del dep[next_step]
            workers.append((t + delay + ord(next_step) - ord("A") + 1, next_step))
        if len(workers) == 0:
            return t


def solve(inp: str, extra: dict[str, Any] = NO_EXTRA) -> Iterable[tuple[int, int | str]]:
    delay = extra.get("delay", 60)
    n_workers = extra.get("n_workers", 5)
    inp = [
        re.match(r"Step ([A-Z]) must be finished before step ([A-Z]) can begin.", l).groups() for l in inp.splitlines()
    ]
    yield 1, part1(inp)
    yield 2, part2(inp, delay, n_workers)


if __name__ == "__main__":
    aocd_run_solver(solve)
