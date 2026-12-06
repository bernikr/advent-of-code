import contextlib
import importlib
import inspect
import io
import json
import multiprocessing
import os
import sys
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from collections.abc import Generator

# Python 3.14 defaults to the forkserver start method on Linux. aocd's runner passes
# per-example extras through os.environ, but a forkserver keeps the environment from
# when it was first started, so later examples would see stale extras. Forking keeps
# later environment changes visible in the child. Windows has no fork, so keep its default.
if "fork" in multiprocessing.get_all_start_methods():
    multiprocessing.set_start_method("fork", force=True)


@contextlib.contextmanager
def no_output() -> Generator[None]:
    save_stdout = sys.stdout
    sys.stdout = io.StringIO()
    save_stderr = sys.stderr
    sys.stderr = io.StringIO()
    try:
        yield
    finally:
        sys.stdout = save_stdout
        sys.stderr = save_stderr


def solve(year: int, day: int, data: str) -> tuple[str | int | None, str | int | None]:  # ruff: ignore[complex-structure]
    with no_output():
        mod_name = f"{year}.{day:02}"
        mod = importlib.import_module(mod_name)

        if (
            len(inspect.signature(mod.solve).parameters) == 2
            and inspect.signature(mod.solve).parameters.get("extra") is None
        ):
            try:
                a = mod.solve(data, True)  # ruff: ignore[boolean-positional-value-in-call]
            except:  # ruff: ignore[bare-except]
                a = None
            try:
                b = mod.solve(data, False)  # ruff: ignore[boolean-positional-value-in-call]
            except:  # ruff: ignore[bare-except]
                b = None
            return a, b  # ty: ignore[unsound-return]
        if (
            len(inspect.signature(mod.solve).parameters) == 2
            and inspect.signature(mod.solve).parameters.get("extra") is not None
        ):
            sol = [None, None]
            try:
                extra = dict(json.loads(os.environ.get("AOCD_EXTRA", "{}")).items())
                for part, solution in mod.solve(data, extra):
                    sol[part - 1] = solution
                    if all(sol):
                        break
            except:  # ruff: ignore[bare-except, try-except-pass]
                pass
            return tuple(sol)  # ty: ignore[invalid-explicit-return]
        if len(inspect.signature(mod.solve).parameters) == 1:
            sol = [None, None]
            try:
                for part, solution in mod.solve(data):
                    sol[part - 1] = solution
                    if all(sol):
                        break
            except:  # ruff: ignore[bare-except, try-except-pass]
                pass
            return tuple(sol)  # ty: ignore[invalid-explicit-return]

    raise NotImplementedError
