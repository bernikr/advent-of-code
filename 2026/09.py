from collections.abc import Hashable
from itertools import chain, pairwise
from typing import TYPE_CHECKING, Literal

import networkx as nx

from aoc_utils import DOWN, LEFT, RIGHT, UP, Vec, create_map, dirs4
from aocd_runner import aocd_run_solver

if TYPE_CHECKING:
    from collections.abc import Iterable


def node_cost(g: nx.Graph[Vec[int]], n: Vec[int]) -> int:
    nns = set(g.neighbors(n))
    if nns == {n + UP, n + DOWN}:
        base_cost = 2
    elif nns == {n + LEFT, n + RIGHT}:
        base_cost = 3
    elif nns == {n + DOWN, n + RIGHT}:
        base_cost = 5
    elif nns == {n + LEFT, n + DOWN}:
        base_cost = 7
    elif nns == {n + UP, n + RIGHT}:
        base_cost = 11
    elif nns == {n + LEFT, n + UP}:
        base_cost = 13
    else:
        base_cost = 0
    return base_cost * (1 + n[1] + 1000 * n[0])


def hamilton_cycle[T: Hashable](g: nx.Graph[T]) -> list[T] | None:
    n = len(g)
    if n < 3:
        return None
    if any(d < 2 for _, d in g.degree()) or not nx.is_biconnected(g):
        return None

    stack = [[next(iter(g))]]
    seen = set()
    adj = {v: set(g[v]) for v in g}
    while stack:
        path = stack.pop()
        path_set = frozenset(path)
        last = path[-1]

        if (path_set, last) in seen:
            continue
        seen.add((path_set, last))

        if len(path) == n:
            if path[0] in g.neighbors(path[-1]):
                return path
            continue

        remaining_graph = set(g) - set(path)
        pool = remaining_graph | {path[0], last}
        pruned_neighbors = {k: {v for v in adj[k] if v in pool} for k in remaining_graph | {last}}

        if not pruned_neighbors[last]:
            continue

        if any(len(pruned_neighbors[x]) < 2 for x in remaining_graph):
            continue

        stack.extend(
            sorted(
                ([*path, n] for n in pruned_neighbors[last] if n not in path_set),
                key=lambda x: -len(pruned_neighbors[x[-1]]),
            ),
        )

    return None


def solve(inp: str) -> Iterable[tuple[Literal[1, 2], int | str]]:  # ruff: ignore[complex-structure, too-many-branches]
    mapp = create_map(inp)
    g: nx.Graph[Vec[int]] = nx.Graph()
    g.add_edges_from((a, a + d) for a in mapp for d in dirs4 if a + d in mapp)
    for p, c in mapp.items():
        match c:
            case ".":
                pass
            case "#":
                g.remove_node(p)
            case "|":
                g.remove_edges_from(((p, p + LEFT), (p, p + RIGHT)))
            case "-":
                g.remove_edges_from(((p, p + UP), (p, p + DOWN)))
            case "F":
                g.remove_edges_from(((p, p + UP), (p, p + LEFT)))
            case "7":
                g.remove_edges_from(((p, p + UP), (p, p + RIGHT)))
            case "L":
                g.remove_edges_from(((p, p + DOWN), (p, p + LEFT)))
            case "J":
                g.remove_edges_from(((p, p + DOWN), (p, p + RIGHT)))
            case _:
                raise NotImplementedError
    n_e = -1
    while n_e != len(g.edges):
        n_e = len(g.edges)
        for n in g:
            if g.degree(n) > 2 and sum(g.degree(nn) == 2 for nn in g.neighbors(n)) == 2:
                g.remove_edges_from([(n, nn) for nn in g.neighbors(n) if g.degree(nn) != 2])
    yield 1, sum(node_cost(g, n) for n in g)

    cycle = hamilton_cycle(g)
    if cycle:
        g = nx.Graph()
        g.add_edges_from(pairwise(chain(cycle, [cycle[0]])))

        yield 2, sum(node_cost(g, n) for n in g)


if __name__ == "__main__":
    aocd_run_solver(solve)
