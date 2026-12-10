import math
from collections import defaultdict
from collections.abc import Callable, Collection, Hashable, Iterable

from .containers import PriorityQueue


def reconstruct_path[T](predecessors: dict[T, T], current: T) -> list[T]:
    path = [current]
    while current in predecessors:
        current = predecessors[current]
        path.append(current)
    return path[::-1]


def reconstruct_paths[T](predecessors: dict[T, Collection[T]], goal: T) -> Iterable[list[T]]:
    linear_path = reconstruct_path({k: next(iter(v)) for k, v in predecessors.items() if len(v) == 1}, goal)
    new_goal = linear_path[0]
    if new_goal not in predecessors or len(predecessors[new_goal]) == 0:
        yield linear_path
    else:
        for pre in predecessors[new_goal]:
            yield from ([*path, *linear_path] for path in reconstruct_paths(predecessors, pre))


def a_star[T: Hashable](  # ruff: ignore[complex-structure, too-many-arguments, too-many-branches]
    start: T | dict[T, float] | list[T] | set[T],
    is_goal: T | Callable[[T], bool],
    get_neighbors: Callable[[T], Iterable[T | tuple[T, float]]],
    h: Callable[[T], float] = lambda _: 0,  # h is 0 by default to use Dijkstra if no h is supplied
    d: Callable[[T, T], float] | None = None,
    *,
    depth_first_tie_break: bool = False,
) -> tuple[dict[T, set[T]], float]:
    if not callable(is_goal):  # if goal is not a lambda, create a simple equals lambda
        goal = is_goal
        is_goal = lambda x: x == goal

    if d is not None:  # if d is not supplied, expect get_neighbors to yield (state, distance)
        get_neighbors_without_distance = get_neighbors
        get_neighbors = lambda x: ((n, d(x, n)) for n in get_neighbors_without_distance(x))  # ty: ignore[invalid-assignment, not-callable, invalid-argument-type]

    open_set = PriorityQueue[T, tuple[float, float]]()
    g_score = defaultdict[T, float](lambda: math.inf)
    predecessors = defaultdict[T, set[T]](set)
    seen = set()

    if isinstance(start, dict):  # if start is a dict, it can supply starting distances
        for s, g in start.items():
            g_score[s] = g
    elif isinstance(start, list | set):  # if list or set: multiple starts provided
        for s in start:
            g_score[s] = 0
    else:  # otherwise assume single start
        g_score[start] = 0

    for s, g in g_score.items():
        open_set.put(s, (g + h(s), -g if depth_first_tie_break else 0))

    while open_set:
        current = open_set.get()

        if current in seen:
            continue
        seen.add(current)

        if is_goal(current):
            return dict(predecessors), g_score[current]

        for neighbor, distance in get_neighbors(current):  # ty: ignore[not-iterable]
            tentative_g_score = g_score[current] + distance
            if tentative_g_score <= g_score[neighbor]:
                predecessors[neighbor].add(current)
            if tentative_g_score < g_score[neighbor]:
                g_score[neighbor] = tentative_g_score
                open_set.put(
                    neighbor,
                    (
                        tentative_g_score + h(neighbor),
                        -tentative_g_score if depth_first_tie_break else 0,
                    ),
                )
    msg = "No path found"
    raise ValueError(msg)
