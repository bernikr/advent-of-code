import itertools
import re
from typing import Literal
lazy from collections.abc import Iterable

from aoc_utils import a_star
from aocd_runner import aocd_run_solver


def custom_replace(s: str, rule: tuple[str, str]) -> list[str]:
    return [s[: match.start()] + rule[1] + s[match.end() :] for match in re.finditer(rule[0], s)]


def solve(inp: str) -> Iterable[tuple[Literal[1, 2], int | str]]:
    rules, molecule = inp.split("\n\n")
    rules: list[tuple[str, str]] = [(l.split(" =>")[0], l.split("=> ")[1]) for l in rules.splitlines()]

    yield 1, len(set(itertools.chain.from_iterable(custom_replace(molecule, rule) for rule in rules)))

    reverse_rules = sorted([(b, a) for a, b in rules], key=lambda x: -len(x[0]))

    def possible_next(mol: str) -> Iterable[tuple[str, int]]:
        # fast track
        reduced = mol
        c = 0
        for a, b in reverse_rules:
            if a in reduced:
                reduced = reduced.replace(a, b, 1)
                c += 1
                yield reduced, c

        # comprehensive search
        for a, b in reverse_rules:
            start = 0
            while a in mol[start:]:
                yield mol[:start] + mol[start:].replace(a, b, 1), 1  # not complete only tries first replacement
                start += mol[start:].index(a) + 1

    strongest_reduction = max(sum(c.isupper() for c in a) - sum(c.isupper() for c in b) for a, b in reverse_rules)

    try:
        yield (
            2,
            int(
                a_star(
                    molecule,
                    "e",
                    possible_next,
                    # would maybe work with better heuristic, currently too slow
                    lambda x: sum(c.isupper() for c in x) / strongest_reduction,
                    depth_first_tie_break=True,
                )[1],
            ),
        )
    except ValueError:
        yield 2, None


if __name__ == "__main__":
    aocd_run_solver(solve)
