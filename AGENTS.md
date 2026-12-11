# Agent instructions

## This is a competition repository

This is a personal Advent of Code competition repository. The day solutions
(`20*/DD.py`), the shared competition utilities (`aoc_utils/`), and `_.py` are
the user's competition work.

- Do **not** modify, refactor, format, "fix", or delete competition code on your
  own. That includes `20*/`, `aoc_utils/`, and `_.py`. Do not add solutions
  unless the user explicitly asks.
- `aocd_runner/` (the runner infrastructure, sometimes called `aoc_runner`) is
  the exception: it is infrastructure, not competition code. Changes there are
  allowed when the task calls for them, but keep them scoped to the request.
- Do not run repo-wide formatters or linters with auto-fix (`ruff --fix`,
  `ruff format`, etc.), because they rewrite competition code.

Running solutions is expected. Changing them is not.

## Check every account

The runner has several accounts configured, each with different puzzle inputs.
`github` is the main account; `google` and `twitter` are additional accounts.
Always validate on **all** of them, including for a normal (non-full) update.

- Run real-input checks with every account: `-u github google twitter` (or no
  `-u`, which defaults to all configured accounts). Examples are
  account-independent, so `-e` still runs once per day.
- A day is **solved** only when it passes on every account.
- If a day passes on the main account (`github`) but fails on any other
  account, count it as **partially complete**, not solved. The README must show
  the per-account failure.
- In the README, record per-account status; a day that is solved on some
  accounts and not others is never listed as fully solved.

## "Update" means update the README

When the user asks to "update" (or "update the readme"), do only this:

1. Start from current main:
   ```sh
   git switch main
   git pull --ff-only
   ```
   Do not discard uncommitted work. If the working tree is dirty in a way that
   blocks the pull or update, stop and ask.

2. Sync the environment:
   ```sh
   uv sync
   ```

3. Find what changed since the last snapshot. The baseline is the last commit
   that touched `README.md` (not the latest commit overall):
   ```sh
   base=$(git log -1 --format=%H -- README.md)
   git diff --name-only "$base"..HEAD
   ```

4. Run **only** the day slots (`YYYY/DD.py`) that changed since `$base`, in both
   real-input and example mode, and on every account. Do not run the whole suite.

5. If shared code changed, include the affected days:
   - `aoc_utils/*` changed: run every day that imports the changed module(s):
     ```sh
     grep -rl 'aoc_utils' --include='*.py' 20*/
     ```
     Narrow this to the specific module when only one file changed.
   - `pyproject.toml` / `uv.lock` changed: inspect the dependency diff, then run
     the days that import the added/updated package(s). If the impact cannot be
     narrowed down, say so and ask whether to do a full update.
   - `aocd_runner/` changed in a way that can affect solver execution: treat the
     affected days as changed, or propose a full update.
   - Never edit `uv.lock` by hand; change dependencies with `uv add` / `uv sync`.

6. Update `README.md` from the results: snapshot date, per-account counts,
   per-year status, open/failing/partially complete items, timings, and
   example-compatibility rows that were actually covered by this run. Leave
   sections and numbers for days that were not run unchanged. Keep the
   benchmark-machine description intact and only replace timing figures with
   measurements from that same machine.

7. As part of an update, only `README.md` (plus any `AGENTS.md` clarification
   the user explicitly requested) may be committed. The user has pre-authorized
   these snapshot updates: commit directly to `main` and push it without asking
   for push approval again. Do not create a branch or pull request for a README
   update. Never commit competition-code changes on your own.

## Running selected days

`aoc` treats `-y` and `-d` as sets, so one invocation is a cross product. Run
one year/day pair per invocation:

```sh
uv run aoc -y 2026 -d 8 -t 120   # real input
uv run aoc -y 2026 -d 8 -e       # examples (default 60 s timeout)
```

Or loop over the changed slots, checking every account:

```sh
for slot in 2025/12 2026/08; do
  year=${slot%/*}
  day=${slot#*/}
  uv run aoc -y "$year" -d "$day" -t 120 -u github google twitter
  uv run aoc -y "$year" -d "$day" -e
done
```

`aoc` submits answers to adventofcode.com by default. Let it submit: `aocd`
skips answers it already knows were accepted, so only genuinely new answers are
posted.

## Slow days and timeouts

The `-t` timeout only bounds a run; it is not a completion criterion. A day that
finishes is complete, however long it takes. When a day hits the batch timeout,
rerun it individually with no solver timeout, under an external wall-clock guard
so an accidental infinite loop cannot run forever:

```sh
timeout 3600 uv run aoc -y 2021 -d 22 -t 0
```

If that run finishes, record its real runtime and count the day as complete. If
it still does not finish under a generous guard, stop and record it as **does
not finish**; do not keep raising the guard. While a slow day runs, watch memory
and progress, and kill it if it grows without bound.

Examples are different: they always run with the 60 s example timeout
(`uv run aoc -e`). Examples should never take that long, so an example timeout
is a real failure to fix, not something to rerun without a limit.

## Only a full update runs every day

A normal update must never rerun all days. Run the whole suite only when the
user explicitly asks for a "full update" (or "run all days" / "rerun
everything"), after pulling and syncing as above:

```sh
uv run aoc -t 120 -u github google twitter
uv run aoc -e
```

Omitting `-u` also runs every configured account. Then run each day that hit the
120 s batch timeout individually as described above, and regenerate the whole
README snapshot, including all per-year, per-account, timing, and example
tables. Record real runtimes for days that finish; keep days that do not finish
in the open list. A day solved on `github` but failing on another account is
reported as partially complete. The reference benchmark machine is described in
`README.md`; if you are not running on that machine, do not overwrite its timing
figures.
