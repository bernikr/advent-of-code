import contextlib
from collections import defaultdict
from itertools import count
from typing import Literal
lazy from collections.abc import Iterable

import networkx as nx
from tqdm import tqdm

from aoc_utils import LEFT, UP, Vec, create_map, dirs4
from aocd_runner import aocd_run_solver


def get_label_for(mapp: dict[Vec[int], str], c: Vec[int]) -> str | None:
    try:
        d = next(d for d in dirs4 if "A" <= mapp[c + d] <= "Z")
    except StopIteration:
        return None
    first = mapp[c + d]
    second = mapp[c + d * 2]
    if d in {LEFT, UP}:
        first, second = second, first
    return first + second


def is_outer_label(mapp: dict[Vec[int], str], c: Vec[int]) -> bool:
    return min(c) == 2 or c[0] == max(p[0] for p in mapp) - 2 or c[1] == max(p[1] for p in mapp) - 2


def solve(inp: str) -> Iterable[tuple[Literal[1, 2], int | str]]:  # ruff: ignore[complex-structure]
    mapp: dict[Vec[int], str] = create_map(inp)
    g: nx.Graph[Vec[int]] = nx.Graph()
    g.add_edges_from((p, p + d) for p, c in mapp.items() for d in dirs4 if c == "." and mapp[p + d] == ".")

    labels: dict[str, list[Vec[int]]] = defaultdict(list)
    for n in g:
        l = get_label_for(mapp, n)
        if l:
            labels[l].append(n)

    for n in list(g.nodes()):
        if g.degree(n) == 2:
            n1, n2 = g.neighbors(n)
            g.add_edge(n1, n2, weight=g.get_edge_data(n, n1).get("weight", 1) + g.get_edge_data(n, n2).get("weight", 1))
            g.remove_node(n)

    donut = g.copy()
    for portal in labels.values():
        if len(portal) == 2:
            donut.add_edge(*portal)

    with contextlib.suppress(nx.NetworkXNoPath):
        yield 1, nx.shortest_path_length(donut, labels["AA"][0], labels["ZZ"][0], weight="weight")

    def get_layer(i: int) -> nx.Graph[tuple[int, Vec[int]]]:
        return nx.relabel_nodes(g, {n: (i, n) for n in g}, copy=True)  # ty: ignore[invalid-explicit-return]

    recursive = get_layer(0)
    for i in tqdm(range(50)):  # exhaust search after 50 layers
        with contextlib.suppress(nx.NetworkXNoPath):
            yield 2, nx.shortest_path_length(recursive, (0, labels["AA"][0]), (0, labels["ZZ"][0]), weight="weight")
            return

        recursive = nx.compose(recursive, get_layer(i + 1))
        for portal in labels.values():
            if len(portal) == 2:
                outer, inner = portal
                if is_outer_label(mapp, inner):
                    outer, inner = inner, outer
                recursive.add_edge((i, inner), (i + 1, outer))


if __name__ == "__main__":
    aocd_run_solver(solve)
