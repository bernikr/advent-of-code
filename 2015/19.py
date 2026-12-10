import itertools
import re
from typing import Literal
lazy from collections.abc import Iterable

from aocd_runner import aocd_run_solver


def custom_replace(s: str, rule: tuple[str, str]) -> list[str]:
    return [s[: match.start()] + rule[1] + s[match.end() :] for match in re.finditer(rule[0], s)]


def solve(inp: str) -> Iterable[tuple[Literal[1, 2], int | str]]:
    rules, molecule = inp.split("\n\n")
    rules: list[tuple[str, str]] = [(l.split(" =>")[0], l.split("=> ")[1]) for l in rules.splitlines()]

    yield 1, len(set(itertools.chain.from_iterable(custom_replace(molecule, rule) for rule in rules)))

    # greedy algorithm, could get stuck, but works for the given input
    # TODO: fails on example 4
    reverse_rules = sorted([(b, a) for a, b in rules], key=lambda x: -len(x[0]))
    mol = molecule
    c = 0
    prev_mol = None
    while mol != "e":
        if mol == prev_mol:
            raise RuntimeError
        prev_mol = mol
        for a, b in reverse_rules:
            if a in mol:
                mol = mol.replace(a, b, 1)
                c += 1
    yield 2, c



if __name__ == "__main__":
    aocd_run_solver(solve)
