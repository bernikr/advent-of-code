from collections.abc import Iterable
from itertools import islice
from typing import Literal


def sign(x: float) -> Literal[0, 1, -1]:
    return x and (1, -1)[x < 0]  # ty: ignore[invalid-explicit-return]


def nth[T](iterable: Iterable[T], n: int) -> T:
    return next(islice(iterable, n, None))


# helpers for typechecking tuples
def tuple2[T](x: Iterable[T]) -> tuple[T, T]:
    x = tuple(x)
    if len(x) != 2:
        msg = "Expected a tuple of length 2"
        raise ValueError(msg)
    return x


def tuple3[T](x: Iterable[T]) -> tuple[T, T, T]:
    x = tuple(x)
    if len(x) != 3:
        msg = "Expected a tuple of length 3"
        raise ValueError(msg)
    return x
