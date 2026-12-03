import itertools
import re
from collections.abc import Iterable

from aocd_runner import aocd_run_solver


def part1(a):
    def custom_replace(s, rule):
        return [s[: match.start()] + rule[1] + s[match.end() :] for match in re.finditer(rule[0], s)]

    return len(set(itertools.chain.from_iterable(custom_replace(a[1], rule) for rule in a[0])))


def part2(a):
    # greedy algorithm, could get stuck, but works for the given input
    # TODO: fails on example 4
    reverse_rules = sorted([(b, a) for a, b in a[0]], key=lambda x: -len(x[0]))
    mol = a[1]
    c = 0
    prev_mol = None
    while mol != "e":
        if mol == prev_mol:
            return -1
        prev_mol = mol
        for a, b in reverse_rules:
            if a in mol:
                mol = mol.replace(a, b, 1)
                c += 1
    return c


def solve(inp: str) -> Iterable[tuple[int, int | str]]:
    inp = inp.split("\n\n")
    inp[0] = [(l.split(" =>")[0], l.split("=> ")[1]) for l in inp[0].splitlines()]
    yield 1, part1(inp)
    yield 2, part2(inp)


if __name__ == "__main__":
    aocd_run_solver(solve)
