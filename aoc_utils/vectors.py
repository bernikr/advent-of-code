from __future__ import annotations  # needed for self referential stuff

import math
import operator
from collections.abc import Iterable
from enum import Enum
from functools import reduce
from itertools import product
from math import sqrt
from typing import Self
from warnings import deprecated


class Vec[T: int | float = int](tuple[T, ...]):
    __slots__ = ()

    def __new__(cls, *args: T | Iterable[T]) -> Self:
        if len(args) == 1 and isinstance(args[0], Iterable):
            return super().__new__(cls, args[0])
        return super().__new__(cls, args)  # ty: ignore[invalid-argument-type]

    def __add__(self, other: tuple[T, ...]) -> Vec[T]:
        if self.__len__() == other.__len__() == 2:  # performance optimization for 2D vectors
            return tuple.__new__(Vec, (self[0] + other[0], self[1] + other[1]))  # ty: ignore[invalid-explicit-return, unsupported-operator]
        if len(self) != len(other):
            msg = "Adding vectors of different dimensions is not supported"
            raise ValueError(msg)
        return Vec(map(operator.add, self, other))

    def __sub__(self, other: tuple[float, ...]) -> Vec[T]:
        if len(self) != len(other):
            msg = "Subtracting vectors of different dimensions is not supported"
            raise ValueError(msg)
        return Vec(map(operator.sub, self, other))

    def __mul__(self, other: T) -> Vec[T]:  # ty: ignore[incompatible-method-override]
        if isinstance(other, int | float):
            return Vec(x * other for x in self)  # ty: ignore[invalid-explicit-return]
        raise NotImplementedError

    def __rmul__(self, other: T) -> Vec[T]:  # ty: ignore[incompatible-method-override]
        if isinstance(other, int | float):
            return Vec(x * other for x in self)  # ty: ignore[invalid-explicit-return]
        raise NotImplementedError

    def __truediv__(self, other: float) -> Vec[float]:
        if isinstance(other, int):
            return Vec(x // other if x % other == 0 else x / other for x in self)
        if isinstance(other, float):
            return Vec(x / other for x in self)
        raise NotImplementedError

    def __abs__(self) -> float:
        return sqrt(sum(x * x for x in self))  # ty: ignore[unsupported-operator]

    def pos_mod(self, other: int | Vec[int]) -> Vec[int]:
        if isinstance(other, int):
            other = Vec((other,) * len(self))
        if isinstance(other, Vec):
            if len(self) != len(other):
                msg = "Modulo of vectors of different dimensions is not supported"
                raise ValueError(msg)
            return Vec(map(lambda s, o: (s % o + o) % o, self, other))  # ty: ignore[invalid-explicit-return]
        raise NotImplementedError

    def manhattan(self) -> T:
        return sum(abs(x) for x in self)  # ty: ignore[invalid-explicit-return]

    @deprecated("Misspelt, use `manhattan` instead")
    def manhatten(self) -> T:
        return self.manhattan()

    def turn_left(self) -> Vec[T]:
        if len(self) != 2:
            msg = "Turning left is only defined for 2D vectors"
            raise ValueError(msg)
        return Vec(self[1], -self[0])  # ty: ignore[invalid-explicit-return]

    def turn_right(self) -> Vec[T]:
        if len(self) != 2:
            msg = "Turning right is only defined for 2D vectors"
            raise ValueError(msg)
        return Vec(-self[1], self[0])  # ty: ignore[invalid-explicit-return]

    @property
    def x(self) -> T:
        return self[0]

    @property
    def y(self) -> T:
        return self[1]

    @property
    def z(self) -> T:
        return self[2]

    def distance_squared(self) -> T:
        return sum(x * x for x in self)  # ty: ignore[unsound-return, unsupported-operator]


def create_map(inp: str) -> dict[Vec, str]:
    return {Vec(x, y): c for y, l in enumerate(inp.splitlines()) for x, c in enumerate(l)}


UP = Vec(0, -1)
DOWN = Vec(0, 1)
LEFT = Vec(-1, 0)
RIGHT = Vec(1, 0)

dirs4 = [UP, DOWN, LEFT, RIGHT]
dirs8 = [Vec(*c) for c in product([-1, 0, 1], repeat=2) if c != (0, 0)]


class Dir(Enum):
    UP = UP
    DOWN = DOWN
    LEFT = LEFT
    RIGHT = RIGHT

    def turn_left(self) -> Dir:
        return Dir((self.value[1], -self.value[0]))

    def turn_right(self) -> Dir:
        return Dir((-self.value[1], self.value[0]))


class Matrix(tuple[tuple[int, ...], ...]):
    __slots__ = ()

    def __new__(cls, *args: tuple[int, ...] | Iterable[tuple[int, ...]]) -> Self:
        if len(args) == 1 and isinstance(args[0], Iterable):
            return super().__new__(cls, args[0])  # ty: ignore[invalid-argument-type]
        return super().__new__(cls, args)  # ty: ignore[invalid-argument-type]

    def __add__(self, other: Matrix) -> Matrix:  # ty: ignore[incompatible-method-override]
        raise NotImplementedError

    def __mul__[T: Vec | Matrix](self, other: T) -> T:  # ty: ignore[incompatible-method-override]
        if isinstance(other, Vec):
            return Vec(sum(a * b for a, b in zip(row, other)) for row in self)  # ty: ignore[invalid-explicit-return]
        if isinstance(other, Matrix):
            if len(self[0]) != len(other):
                msg = "Matrix dimensions do not match"
                raise ValueError(msg)
            return Matrix(
                tuple(
                    sum(s_row[i] * other[i][column_i] for i in range(len(other))) for column_i in range(len(other[0]))
                )
                for s_row in self
            )  # ty: ignore[invalid-explicit-return]
        raise NotImplementedError

    def __rmul__(self, other: Matrix) -> Matrix:  # ty: ignore[incompatible-method-override]
        raise NotImplementedError


class Box:
    def __init__(self, *corners: Iterable[float]) -> None:
        corners: list[tuple[float, ...]] = [tuple(c) for c in corners]
        self.lower = Vec(*map(min, zip(*corners)))
        self.upper = Vec(*map(max, zip(*corners)))

    @classmethod
    def empty(cls, dim: int) -> Box:
        b = cls()
        b.lower = Vec(*(math.inf,) * dim)  # ty: ignore[invalid-assignment]
        b.upper = Vec(*(-math.inf,) * dim)  # ty: ignore[invalid-assignment]
        return b

    def __contains__(self, item: Iterable[float]) -> bool:
        return all(mi <= i <= ma for mi, ma, i in zip(self.lower, self.upper, item))

    def __repr__(self) -> str:
        return f"Box{{{self.lower}...{self.upper}}}"

    def overlaps(self, other: Box) -> bool:
        return all(
            sl <= ol <= su or sl <= ou <= su or ol <= sl <= ou or ol <= su <= ou
            for sl, su, ol, ou in zip(self.lower, self.upper, other.lower, other.upper)
        )

    def is_empty(self) -> bool:
        return all(sl == math.inf and su == -math.inf for sl, su in zip(self.lower, self.upper))

    def __and__(self, other: Box) -> Box:
        if isinstance(other, Box):
            if self.overlaps(other):
                return Box(map(max, zip(self.lower, other.lower)), map(min, zip(self.upper, other.upper)))
            return Box.empty(len(self.lower))
        raise NotImplementedError

    def size(self) -> float:
        return reduce(operator.mul, map(lambda l, u: u - l + 1, self.lower, self.upper))  # type: ignore[no-any-return]
