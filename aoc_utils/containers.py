from collections import UserList
from heapq import heappop, heappush
from typing import assert_never


class PriorityQueue[T]:
    def __init__(self) -> None:
        self.items: dict[int, T] = {}
        self.index: int = 0
        self.queue: list[tuple[float, int]] = []

    def __len__(self) -> int:
        return len(self.queue)

    def put(self, item: T, priority: float) -> None:
        self.items[self.index] = item
        heappush(self.queue, (priority, self.index))
        self.index += 1

    def get(self) -> T:
        i = heappop(self.queue)[1]
        item = self.items[i]
        del self.items[i]
        return item


class CircularList[T](UserList[T]):
    def __getitem__(self, key: int | slice) -> T | list[T]:  # ty: ignore[incompatible-method-override]
        if isinstance(key, int):
            return super().__getitem__(key % len(self))
        if isinstance(key, slice):
            return [
                self[i]
                for i in range(
                    key.start if key.start is not None else 0,
                    key.stop if key.stop is not None else len(self),
                    key.step if key.step is not None else 1,
                )
            ]  # ty: ignore[invalid-explicit-return]
        assert_never()

    def __setitem__(self, key: int | slice, value: T | list[T]) -> None:  # ty: ignore[incompatible-method-override]
        if isinstance(key, int):
            super().__setitem__(key % len(self), value)  # ty: ignore[no-matching-overload]
        elif isinstance(key, slice):
            keys = list(
                range(
                    key.start if key.start is not None else 0,
                    key.stop if key.stop is not None else len(self),
                    key.step if key.step is not None else 1,
                ),
            )
            if len(keys) != len(value):  # ty: ignore[invalid-argument-type]
                msg = "CircularList: Replacing slices of different length is currently not implemented"
                raise NotImplementedError(msg)
            for k, v in zip(keys, value):  # ty: ignore[invalid-argument-type]
                self[k] = v
        else:
            assert_never()
