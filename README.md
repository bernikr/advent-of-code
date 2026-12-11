# Advent of Code — Progress Overview

Status snapshot for this repository, based on:

- `aoc -t 120` — full real-input run with a 120 second timeout on the main
  account (`github`), followed by a full run on the additional accounts
  (`google`, `twitter`).
- `aoc -e` — example run with a 60 second timeout per example. Examples are
  account-independent, so they are run once.

Snapshot date: 2026-12-11.

## Benchmark environment

All timings in this snapshot were measured on the following machine, which is
the reference for future timing comparisons:

- CPU: 11th Gen Intel Core i5-1135G7 @ 2.40 GHz (4 vCPU KVM guest)
- Memory: 7.6 GiB
- OS: Debian 13, Linux 6.12.117
- Python: 3.15.3

This snapshot is a full re-run after the interpreter upgrade to Python 3.15, so
its timings are not directly comparable with earlier snapshots taken on 3.14.

## Accounts

Every real-input check runs against all configured accounts. The accounts have
different puzzle inputs, so a solution is only trusted when it passes on each of
them.

| Account | Role | Solved days |
| --- | --- | ---: |
| `github` | main account | 263 / 273 |
| `google` | additional account | 258 / 273 |
| `twitter` | additional account | 255 / 273 |

`2020/21b` passed on `github` in this run but is non-deterministic; it failed on
both alternate accounts, so it is not counted as solved anywhere.

A day counts as **solved** when it finishes and both parts are accepted on
every account, and the solution is deterministic, or when the day is a one-part
final day and part A is accepted on every account. Runtime does not affect
this: the 120 s timeout only bounds the batch run, and days that hit it are
rerun individually. A day that does not finish stays open.

A day that passes on the main account (`github`) but fails on at least one other
account is **partially complete**, not solved. If `github` fails, the day is
open regardless of what the other accounts do.

A year counts as **complete** only when every day is solved on every account and
no counted example fails. A year where every day passes on `github` but at
least one day is only partially complete is **partially complete**. A fully
solved year with at least one counted failing example, or with a
non-deterministic day, is **nearly complete** instead.

## At a glance

| Area | Count |
| --- | ---: |
| Day slots in scope | 273 |
| Solved on all accounts | 255 (93.4%) |
| Partially complete (passes `github`, fails another account) | 8 |
| Open on `github` | 10 |
| — Missing implementation | 5 |
| — Does not finish | 2 |
| — Part B unknown / unimplemented | 2 |
| — Part B flaky | 1 |
| Implemented days with a failing example (counted) | 7 |

The 273 day slots in this snapshot are 2015–2024 (250 days), 2025 (12 days), and the 11 released days of 2026.

## Per-year status

| Year | Day slots | Solved on all | `github` | `google` | `twitter` | Completion | Status | Open / partial items |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 2015 | 25 | 22 | 25 | 24 | 22 | 88% | 🟠 Partially complete | `18b` (google, twitter), `19` (twitter, does not finish), `20b` (twitter) |
| 2016 | 25 | 23 | 25 | 24 | 23 | 92% | 🟠 Partially complete | `08b` (twitter), `14a` (google, twitter) |
| 2017 | 25 | 24 | 25 | 24 | 24 | 96% | 🟠 Partially complete | `23b` (google, twitter) |
| 2018 | 25 | 20 | 20 | 20 | 20 | 80% | ❌ Incomplete | `19` (does not finish), `21`, `22b`, `23b`, `24`; 3 example failures |
| 2019 | 25 | 23 | 25 | 23 | 23 | 92% | 🟠 Partially complete | `17b`, `25a` (google, twitter) |
| 2020 | 25 | 24 | 24 | 24 | 24 | 96% | 🟡 Nearly complete | `21b` flaky; failed google, twitter |
| 2021 | 25 | 21 | 21 | 21 | 21 | 84% | ❌ Incomplete | `22` (does not finish), `23`, `24`, `25` |
| 2022 | 25 | 25 | 25 | 25 | 25 | 100% | 🟡 Nearly complete | `22` example |
| 2023 | 25 | 25 | 25 | 25 | 25 | 100% | 🟡 Nearly complete | `21` example |
| 2024 | 25 | 25 | 25 | 25 | 25 | 100% | 🟡 Nearly complete | `24` example |
| 2025 | 12 | 12 | 12 | 12 | 12 | 100% | 🟡 Nearly complete | `12` example |
| 2026 | 11 | 11 | 11 | 11 | 11 | 100% of released | 🟢 In progress | Event ongoing |

### Complete years

- **2026** — 11/11 released days solved on every account with no failing examples; the event is still running

No earlier year is complete under the all-account rule.

### Years still open

- **2015** — `18b` fails on both alternates, `19` does not finish on twitter, and `20b` fails on twitter
- **2016** — `08b` fails on twitter and `14a` fails on both alternates
- **2017** — `23b` is hardcoded to the main input and fails on both alternates
- **2018** — day 19 does not finish, two days are missing, two part B answers are unverified, and three days have failing examples
- **2019** — `17b` and `25a` fail on both alternate accounts
- **2020** — part B of day 21 is non-deterministic; it failed on both alternates
- **2021** — day 22 does not finish and three days are missing
- **2022** — day 22 has a failing example
- **2023** — day 21 has a failing example
- **2024** — day 24 has a failing example
- **2025** — day 12 has a failing example

## Missing implementations

| Day | Title | Evidence |
| --- | --- | --- |
| 2018/21 | [Chronal Conversion](https://adventofcode.com/2018/day/21) | No `2018/21.py`; run reports `ModuleNotFoundError` |
| 2018/24 | [Immune System Simulator 20XX](https://adventofcode.com/2018/day/24) | No `2018/24.py`; run reports `ModuleNotFoundError` |
| 2021/23 | [Amphipod](https://adventofcode.com/2021/day/23) | No `2021/23.py`; run reports `ModuleNotFoundError` |
| 2021/24 | [Arithmetic Logic Unit](https://adventofcode.com/2021/day/24) | No `2021/24.py`; run reports `ModuleNotFoundError` and has no example entry |
| 2021/25 | [Sea Cucumber](https://adventofcode.com/2021/day/25) | No `2021/25.py`; run reports `ModuleNotFoundError` |

## Open or failing solutions

These items are open or failing on the main account. Alternate-account-only
failures are listed under [Partially complete solutions](#partially-complete-solutions).

| Day | Title | Part | State | Notes |
| --- | --- | --- | --- | --- |
| [2018/19](2018/19.py) | [Go With The Flow](https://adventofcode.com/2018/day/19) | both | ⏳ Does not finish | Part A finishes in ~2 s; part B evaluates ~10,551,292² ≈ 1.1 × 10¹⁴ loop iterations, so it hit the 120 s batch timeout and did not finish under a 1 h guard (nor in 2 h previously), and `19b` is still unsolved. The example now short-circuits instead of timing out |
| [2018/22](2018/22.py) | [Mode Maze](https://adventofcode.com/2018/day/22) | b | ❔ Unknown | Part A passes; part B returns `None`, so the answer is unverified |
| [2018/23](2018/23.py) | [Experimental Emergency Teleportation](https://adventofcode.com/2018/day/23) | b | ❔ Unknown | Part A passes; part B returns `None`, so the answer is unverified |
| [2020/21](2020/21.py) | [Allergen Assessment](https://adventofcode.com/2020/day/21) | b | 🎲 Flaky | Part B passed on `github` in this run but failed 4 of 12 isolated runs with `KeyError`, and it failed on both alternate accounts in this snapshot (part B `None`); the source has a TODO saying it is non-deterministic |
| [2021/22](2021/22.py) | [Reactor Reboot](https://adventofcode.com/2021/day/22) | both | ⏳ Does not finish | Did not finish under a 1 h guard in this run (nor in 2 h previously); examples pass |

## Partially complete solutions

These days pass on the main account (`github`) but fail on at least one
alternate account, so they are not counted as solved.

| Day | Title | Failed on | Part | Notes |
| --- | --- | --- | --- | --- |
| [2015/18](2015/18.py) | [Like a GIF For Your Yard](https://adventofcode.com/2015/day/18) | google, twitter | b | Part A passes. Part B returns `861`, rejected as too low. The stuck-corner rule is applied only after each step, not to the initial grid; the alternate input starts with three corners off, while the main input starts with all four on |
| [2015/19](2015/19.py) | [Medicine for Rudolph](https://adventofcode.com/2015/day/19) | twitter | both | Hit the 120 s batch timeout and did not finish under a 1 h guard. Google finishes in 0.1 s, so the search order is input-dependent |
| [2015/20](2015/20.py) | [Infinite Elves and Infinite Houses](https://adventofcode.com/2015/day/20) | twitter | b | Part A passes. Part B returns `718200`, rejected as too high. Each elf visits 49 houses instead of 50 because the range stops one short |
| [2016/08](2016/08.py) | [Two-Factor Authentication](https://adventofcode.com/2016/day/8) | twitter | b | Part A passes. OCR returns `EFEFRFJ` instead of `EFEYKFRFIJ`; the alternate message uses glyphs missing from `aoc_utils/ocr.py`, so letters are dropped |
| [2016/14](2016/14.py) | [One-Time Pad](https://adventofcode.com/2016/day/14) | google, twitter | a | Part A raises `StopIteration`: the search is capped at `range(22729)`, which is too short for the alternate salt. Part B computes `22045` but cannot be scored until part A is solved |
| [2017/23](2017/23.py) | [Coprocessor Conflagration](https://adventofcode.com/2017/day/23) | google, twitter | b | Part B is hardcoded (`manually_decompiled_code(1)`), so it always returns the main account's `913` |
| [2019/17](2019/17.py) | [Set and Forget](https://adventofcode.com/2019/day/17) | google, twitter | b | Part B hardcodes the starting direction (`WEST`) and manually tweaked compression; the alternate maps fail an assertion and return `None` |
| [2019/25](2019/25.py) | [Cryostasis](https://adventofcode.com/2019/day/25) | google, twitter | a | The exploration path is hardcoded for the main input's ship layout, so the alternate programs return no answer |

Some days do not have independent alternate inputs: AoC served the same input to
`google` and `twitter` for `2015/18` and `2016/14`, and `google` shares the main
input for `2016/08`. Those rows list the accounts whose input actually differs.

## Optimization backlog

### Critical: >120 s

| Day | Title | Time |
| --- | --- | ---: |
| [2026/09](2026/09.py) | [Peaceful Parlor](https://adventofcode.com/2026/day/9) | 189.17 s |
| [2023/23](2023/23.py) | [A Long Walk](https://adventofcode.com/2023/day/23) | 166.63 s |

### Alternate-account outliers: >120 s

The same machine and solvers, but with alternate puzzle inputs:

| Day | Title | Account | Time |
| --- | --- | --- | ---: |
| [2015/19](2015/19.py) | [Medicine for Rudolph](https://adventofcode.com/2015/day/19) | twitter | did not finish (1 h guard) |
| [2022/16](2022/16.py) | [Proboscidea Volcanium](https://adventofcode.com/2022/day/16) | google | 569.94 s |
| [2023/23](2023/23.py) | [A Long Walk](https://adventofcode.com/2023/day/23) | google / twitter | 164.42 s / 164.10 s |
| [2026/09](2026/09.py) | [Peaceful Parlor](https://adventofcode.com/2026/day/9) | google / twitter | 254.73 s / 236.85 s |

For comparison, `2022/16` takes 28.43 s on `github`, and `2015/19` takes 0.1 s on
`github` and `google`.

### Heavy: 30–120 s

| Day | Title | Time |
| --- | --- | ---: |
| [2024/24](2024/24.py) | [Crossed Wires](https://adventofcode.com/2024/day/24) | 66.72 s |
| [2024/14](2024/14.py) | [Restroom Redoubt](https://adventofcode.com/2024/day/14) | 33.36 s |
| [2018/15](2018/15.py) | [Beverage Bandits](https://adventofcode.com/2018/day/15) | 32.68 s |
| [2017/15](2017/15.py) | [Dueling Generators](https://adventofcode.com/2017/day/15) | 31.96 s |

### Moderate: 10–30 s

| Day | Title | Time |
| --- | --- | ---: |
| [2022/16](2022/16.py) | [Proboscidea Volcanium](https://adventofcode.com/2022/day/16) | 28.43 s |
| [2022/15](2022/15.py) | [Beacon Exclusion Zone](https://adventofcode.com/2022/day/15) | 28.26 s |
| [2022/18](2022/18.py) | [Boiling Boulders](https://adventofcode.com/2022/day/18) | 28.16 s |
| [2024/06](2024/06.py) | [Guard Gallivant](https://adventofcode.com/2024/day/6) | 27.45 s |
| [2016/05](2016/05.py) | [How About a Nice Game of Chess?](https://adventofcode.com/2016/day/5) | 27.25 s |
| [2024/20](2024/20.py) | [Race Condition](https://adventofcode.com/2024/day/20) | 23.85 s |
| [2020/15](2020/15.py) | [Rambunctious Recitation](https://adventofcode.com/2020/day/15) | 22.15 s |
| [2016/14](2016/14.py) | [One-Time Pad](https://adventofcode.com/2016/day/14) | 20.94 s |
| [2018/05](2018/05.py) | [Alchemical Reduction](https://adventofcode.com/2018/day/5) | 20.64 s |
| [2026/10](2026/10.py) | [Icy Expanse](https://adventofcode.com/2026/day/10) | 19.34 s |
| [2018/18](2018/18.py) | [Settlers of The North Pole](https://adventofcode.com/2018/day/18) | 18.43 s |
| [2017/22](2017/22.py) | [Sporifica Virus](https://adventofcode.com/2017/day/22) | 17.74 s |
| [2022/23](2022/23.py) | [Unstable Diffusion](https://adventofcode.com/2022/day/23) | 15.63 s |
| [2016/11](2016/11.py) | [Radioisotope Thermoelectric Generators](https://adventofcode.com/2016/day/11) | 15.54 s |
| [2016/12](2016/12.py) | [Leonardo's Monorail](https://adventofcode.com/2016/day/12) | 14.33 s |
| [2020/23](2020/23.py) | [Crab Cups](https://adventofcode.com/2020/day/23) | 14.13 s |
| [2018/14](2018/14.py) | [Chocolate Charts](https://adventofcode.com/2018/day/14) | 13.63 s |
| [2021/18](2021/18.py) | [Snailfish](https://adventofcode.com/2021/day/18) | 13.43 s |
| [2026/11](2026/11.py) | [Sprawling Warehouse](https://adventofcode.com/2026/day/11) | 13.43 s |
| [2021/20](2021/20.py) | [Trench Map](https://adventofcode.com/2021/day/20) | 13.03 s |
| [2016/18](2016/18.py) | [Like a Rogue](https://adventofcode.com/2016/day/18) | 11.52 s |

### Borderline: 5–10 s

These are not yet a problem, but they are close enough to the 10 s line to watch:

`2015/22` 9.92 s, `2015/20` 9.62 s, `2024/07` 9.62 s, `2017/17` 9.12 s, `2022/24` 9.02 s, `2018/06` 7.31 s, `2017/14` 6.31 s, `2018/09` 5.91 s, `2021/19` 5.81 s, `2017/25` 5.41 s, `2019/16` 5.31 s, `2022/20` 5.11 s, `2026/03` 5.01 s.

Several examples are also slow, so fixing these helps both runs. The seven
`2020/15` examples take about 25.7–27.1 s each, while `2017/15` example 1 takes
32.6 s and `2016/14` example 1 takes 23.6 s. `2015/11` example 2 takes 25.9 s.

## Example compatibility

`aoc -e` ran 10 days with at least one failing example variant. Three of those are simply the missing modules (`2018/24`, `2021/23`, `2021/25`), leaving **7 implemented days with example failures**. All example parameters are now supplied by the parser. `2020/21` is separately flaky: it passed in this run but failed 4 of 12 isolated reruns. Examples keep a hard 60 s per-variant timeout; they should never need it, so an example timeout is a failure to fix.

Examples are account-independent, so this section is unchanged by the account split.

This section only covers implemented days.

### 2018

| Day | Failing examples | Observed | Likely adaptation |
| --- | --- | --- | --- |
| [2018/19](2018/19.py) | 1 | Solver returns no answers: the example program does not terminate, so it is short-circuited (`Skipping 2018/19 (entry-point returned non-answers)`) | Part B needs a closed-form reduction instead of the register loop |
| [2018/22](2018/22.py) | 1 | Part B `None` instead of `45` | Part B is not implemented |
| [2018/23](2018/23.py) | 2 | Part B `None` instead of `36` | Part B is not implemented |

### 2020

| Day | Failing examples | Observed | Likely adaptation |
| --- | --- | --- | --- |
| [2020/21](2020/21.py) | flaky | Passed in this run; 4 of 12 isolated reruns returned part B `None` | Fix the non-deterministic part B; the same flakiness affects the real input |

### 2022

| Day | Failing examples | Observed | Likely adaptation |
| --- | --- | --- | --- |
| [2022/22](2022/22.py) | 1 | Part B `None` instead of `5031`; part A passes | Cube edge mapping is hardcoded for the 50×50 input |

### 2023

| Day | Failing examples | Observed | Likely adaptation |
| --- | --- | --- | --- |
| [2023/21](2023/21.py) | 3–7 | Part B `1648` vs `1594`, `5978` vs `6536`, `185413` vs `167004`, `761540` vs `668697`; example 7 times out | TODO: example 3 uses a non-square map; part B's infinite-grid extrapolation assumes a square grid |

### 2024

| Day | Failing examples | Observed | Likely adaptation |
| --- | --- | --- | --- |
| [2024/24](2024/24.py) | 3 | Part B `not supported` instead of `z00,z01,z02,z05` | TODO: examples for part 2 still fail; part 2 is guarded to 45-bit inputs |

### 2025

| Day | Failing examples | Observed | Likely adaptation |
| --- | --- | --- | --- |
| [2025/12](2025/12.py) | 1 | Part A `0` instead of `2` | TODO: the fitting check only handles the simple 3×3-block case |
