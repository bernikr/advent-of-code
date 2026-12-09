from collections.abc import Hashable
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


def propagate[T: Hashable](g: nx.Graph[T]) -> None:
    n_e = -1
    while n_e != len(g.edges):
        n_e = len(g.edges)
        for n in g:
            if g.degree(n) > 2 and sum(g.degree(nn) == 2 for nn in g.neighbors(n)) == 2:
                g.remove_edges_from([(n, nn) for nn in g.neighbors(n) if g.degree(nn) != 2])


def find_cycle[T: Hashable](g: nx.Graph[T]) -> nx.Graph[T] | None:
    if any(g.degree(n) < 2 for n in g):
        return None
    if not nx.is_biconnected(g):
        return None
    if all(g.degree(n) == 2 for n in g):
        return g
    n = min(
        (n for n in g if g.degree(n) > 2),
        key=lambda x: (g.degree(x), -sum(g.degree(nn) == 2 for nn in g.neighbors(x))),
    )
    for nn in list(g.neighbors(n)):
        if g.degree(nn) > 2:
            edges = list(g.edges)
            g.remove_edge(n, nn)
            propagate(g)
            res = find_cycle(g)
            if res:
                return res
            # restore edges if unsuscessfull (saves copying graph)
            g.add_edges_from(edges)
    return None


def solve(inp: str) -> Iterable[tuple[Literal[1, 2], int | str]]:  # ruff: ignore[complex-structure]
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
    propagate(g)
    yield 1, sum(node_cost(g, n) for n in g)

    g: nx.Graph[Vec[int]] | None = find_cycle(g)
    if g:
        yield 2, sum(node_cost(g, n) for n in g)


if __name__ == "__main__":
    aocd_run_solver(solve)
