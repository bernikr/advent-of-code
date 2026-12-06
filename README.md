# Advent of Code — Progress Overview

Status snapshot for this repository, based on:

- `aoc -t 120` — full solver run with a 120 second timeout.
- `aoc -e` — example run with a 60 second timeout per example.

Run `uv sync` before both commands so the environment matches `uv.lock`. The
example results depend on the installed example parser: with the stale
`aocd-example-parser` 2026.12.4, the `2026/06` example failed spuriously; with
`2026.12.6` from the lockfile it passes.

Snapshot date: 2026-12-06.

## Benchmark environment

All timings in this snapshot were measured on the following machine, which is
the reference for future timing comparisons:

- CPU: 11th Gen Intel Core i5-1135G7 @ 2.40 GHz (4 vCPU KVM guest)
- Memory: 7.6 GiB
- OS: Debian 13, Linux 6.12.117
- Python: 3.14.10

The full run reported 954.81 s of summed solver time for 268 day slots,
including 241 s spent in the two runs that hit the 120 s timeout. `2020/15` was
OOM-killed in that run because the guest had little free memory at the time;
rerunning it once memory was freed solves in 23.25 s, which brings the corrected
total to 963.10 s. The example run covered 602 variants across 250 days and
reported 982.33 s, including 9 runs that hit the 60 s timeout.

`2020/15` is the only day that was rerun outside the full run.

A day counts as **solved** when both parts are accepted and the solution is deterministic, or when the day is a one-part final day and part A is accepted.

A year counts as **complete** only when every day is solved and no counted example fails. Examples blocked only on missing metadata are tracked separately under [Example parameter TODOs](#example-parameter-todos). A fully solved year with at least one counted failing example is **nearly complete** instead.

## At a glance

| Area | Count |
| --- | ---: |
| Day slots in scope | 268 |
| Solved | 257 (95.9%) |
| Open | 11 |
| — Missing implementation | 5 |
| — Timed out (≥ 120 s) | 2 |
| — Part B unknown / unimplemented | 2 |
| — Part B placeholder | 1 |
| — Part B flaky | 1 |
| Implemented days with a failing example (counted) | 17 |
| Examples blocked on missing parameters | 4 |

The 268 day slots in this snapshot are 2015–2024 (250 days), 2025 (12 days), and the 6 released days of 2026.

## Per-year status

| Year | Day slots | Solved | Completion | Status | Open items |
| --- | ---: | ---: | ---: | --- | --- |
| 2015 | 25 | 25 | 100% | 🟡 Nearly complete | `19` example |
| 2016 | 25 | 25 | 100% | ✅ Complete | — |
| 2017 | 25 | 25 | 100% | ✅ Complete | — |
| 2018 | 25 | 20 | 80% | ❌ Incomplete | `19`, `21`, `22b`, `23b`, `24`; 7 example failures |
| 2019 | 25 | 24 | 96% | 🟡 Nearly complete | `22b` placeholder; 5 example failures |
| 2020 | 25 | 24 | 96% | 🟡 Nearly complete | `21b` flaky |
| 2021 | 25 | 21 | 84% | ❌ Incomplete | `22`, `23`, `24`, `25` |
| 2022 | 25 | 25 | 100% | 🟡 Nearly complete | `22` example |
| 2023 | 25 | 25 | 100% | 🟡 Nearly complete | `21` example |
| 2024 | 25 | 25 | 100% | 🟡 Nearly complete | `24` example |
| 2025 | 12 | 12 | 100% | 🟡 Nearly complete | `12` example |
| 2026 | 6 | 6 | 100% of released | 🟢 In progress | Event ongoing |

### Complete years

- **2016** — 25/25
- **2017** — 25/25
- **2026** — 6/6 released days solved with no failing examples; the event is still running

### Years still open

- **2015** — day 19 has a failing example
- **2018** — one timeout, two missing days, two unverified part B answers, and seven days with failing examples
- **2019** — part B of day 22 is a placeholder and five days have failing examples
- **2020** — part B of day 21 is non-deterministic
- **2021** — one timeout and three missing days
- **2022** — day 22 has a failing example
- **2023** — day 21 has a failing example
- **2024** — day 24 has a failing example
- **2025** — day 12 has a failing example

## Missing implementations

| Day | Title | Evidence |
| --- | --- | --- |
| 2018/21 | Chronal Conversion | No `2018/21.py`; run reports `ModuleNotFoundError` |
| 2018/24 | Immune System Simulator 20XX | No `2018/24.py`; run reports `ModuleNotFoundError` |
| 2021/23 | Amphipod | No `2021/23.py`; run reports `ModuleNotFoundError` |
| 2021/24 | Arithmetic Logic Unit | No `2021/24.py`; run reports `ModuleNotFoundError` and has no example entry |
| 2021/25 | Sea Cucumber | No `2021/25.py`; run reports `ModuleNotFoundError` |

## Open or failing solutions

| Day | Title | Part | State | Notes |
| --- | --- | --- | --- | --- |
| [2018/19](2018/19.py) | Go With The Flow | both | ⏱️ Timeout | No result within 120 s; the example also times out |
| [2018/22](2018/22.py) | Mode Maze | b | ❔ Unknown | Part A passes; part B returns `None`, so the answer is unverified |
| [2018/23](2018/23.py) | Experimental Emergency Teleportation | b | ❔ Unknown | Part A passes; part B returns `None`, so the answer is unverified |
| [2019/22](2019/22.py) | Slam Shuffle | b | 🚧 Placeholder | Part A passes; part B prints a “Wolfram Alpha this” equation instead of an answer |
| [2020/21](2020/21.py) | Allergen Assessment | b | 🎲 Flaky | Part B passed in this run but failed 7 of 15 isolated runs with `KeyError`; the source has a TODO saying it is non-deterministic |
| [2021/22](2021/22.py) | Reactor Reboot | both | ⏱️ Timeout | No result within 120 s; examples pass |

## Optimization backlog

Times come from the last full run on the benchmark machine above; `2020/15` was rerun individually after its OOM kill. A day at 120 s or more did not finish before the runner timeout, so its real runtime is unknown. Roughly 0.10 s is process startup overhead, so these times should be compared relatively.

### Critical: did not finish

| Day | Title | Reported |
| --- | --- | ---: |
| [2018/19](2018/19.py) | Go With The Flow | 120.57 s |
| [2021/22](2021/22.py) | Reactor Reboot | 120.53 s |

### Heavy: 30–120 s

| Day | Title | Time |
| --- | --- | ---: |
| [2023/23](2023/23.py) | A Long Walk | 106.90 s |
| [2019/20](2019/20.py) | Donut Maze | 39.88 s |
| [2024/24](2024/24.py) | Crossed Wires | 31.86 s |

`2023/23` finishes 13.1 s before the 120 s timeout.

### Moderate: 10–30 s

| Day | Title | Time |
| --- | --- | ---: |
| [2018/15](2018/15.py) | Beverage Bandits | 28.15 s |
| [2020/15](2020/15.py) | Rambunctious Recitation | 23.25 s |
| [2022/18](2022/18.py) | Boiling Boulders | 22.96 s |
| [2016/05](2016/05.py) | How About a Nice Game of Chess? | 22.65 s |
| [2022/15](2022/15.py) | Beacon Exclusion Zone | 22.04 s |
| [2017/15](2017/15.py) | Dueling Generators | 21.54 s |
| [2022/16](2022/16.py) | Proboscidea Volcanium | 20.55 s |
| [2024/14](2024/14.py) | Restroom Redoubt | 20.24 s |
| [2024/06](2024/06.py) | Guard Gallivant | 19.43 s |
| [2016/14](2016/14.py) | One-Time Pad | 17.93 s |
| [2018/05](2018/05.py) | Alchemical Reduction | 17.73 s |
| [2024/20](2024/20.py) | Race Condition | 15.63 s |
| [2018/18](2018/18.py) | Settlers of The North Pole | 12.62 s |
| [2017/22](2017/22.py) | Sporifica Virus | 12.32 s |
| [2018/14](2018/14.py) | Chocolate Charts | 11.52 s |
| [2016/11](2016/11.py) | Radioisotope Thermoelectric Generators | 11.12 s |
| [2016/12](2016/12.py) | Leonardo's Monorail | 11.12 s |
| [2020/23](2020/23.py) | Crab Cups | 11.12 s |
| [2022/23](2022/23.py) | Unstable Diffusion | 10.72 s |

### Borderline: 5–10 s

These are not yet a problem, but they are close enough to the 10 s line to watch:

`2015/20` 9.42 s, `2016/18` 8.92 s, `2021/20` 8.82 s, `2021/18` 8.72 s, `2022/24` 8.42 s, `2015/22` 7.21 s, `2024/07` 6.31 s, `2017/17` 6.11 s, `2018/09` 5.21 s, `2018/06` 5.11 s.

Several examples are also slow, so fixing these helps both runs. The seven
`2020/15` examples take about 24 s each, while `2017/15` takes 21.9 s and
`2016/14` takes 20.1 s. `2018/14` example 6 finishes just under the limit at
56.1 s. `2016/13` example 1 instead times out at 60 s, because the fallback goal
is never reached without the missing example parameters.

## Example compatibility

`aoc -e` ran 24 days with at least one failing example variant. Three of those are simply the missing modules (`2018/24`, `2021/23`, `2021/25`), leaving **17 implemented days with example failures**. Four more only need missing example parameters (listed under [Example parameter TODOs](#example-parameter-todos)) and are counted as done here.

This section only covers implemented days.

### 2015

| Day | Failing examples | Observed | Likely adaptation |
| --- | --- | --- | --- |
| [2015/19](2015/19.py) | 4 | Part B `-1` instead of `6`; examples 1–3 pass | TODO: the greedy reduction gets stuck on example 4; needs a search-based part B |

### 2018

| Day | Failing examples | Observed | Likely adaptation |
| --- | --- | --- | --- |
| [2018/01](2018/01.py) | 1–8 | Entry point returned no answers for every example | Make the solver handle example data and terminate |
| [2018/13](2018/13.py) | 1, 2 | Timeout (60 s) | Optimize cart simulation / collision handling |
| [2018/14](2018/14.py) | 5, 7, 8 | Timeout (60 s); examples 1–4 and 6 pass | Optimize part B for large example sequences |
| [2018/16](2018/16.py) | 1 | Entry point returned no answers | Input split assumes the full puzzle file layout |
| [2018/19](2018/19.py) | 1 | Timeout (60 s) | Optimize the register machine |
| [2018/22](2018/22.py) | 1 | Part B `None` instead of `45` | Part B is not implemented |
| [2018/23](2018/23.py) | 2 | Part B `None` instead of `36` | Part B is not implemented |

### 2019

| Day | Failing examples | Observed | Likely adaptation |
| --- | --- | --- | --- |
| [2019/04](2019/04.py) | 1, 4, 5, 6 | Part A wrong; part B wrong for examples 4 and 6 | The range end is excluded, so equal start/end examples produce an empty range |
| [2019/09](2019/09.py) | 1 | Part A `109` instead of the full output sequence | Only the first output value is emitted |
| [2019/16](2019/16.py) | 1–4 | Part A returns `23845678` for all four; examples 5–10 pass | Review pattern construction for short example inputs |
| [2019/18](2019/18.py) | 7–9 | Entry point returned no answers; examples 1–6 pass | Review part B on the smaller example maps |
| [2019/20](2019/20.py) | 2 | Timeout (60 s); examples 1 and 3 pass | Optimize the recursive maze search |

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

## Example parameter TODOs

These examples fail only because the AoC example metadata does not provide an
extra parameter that the solver already supports. They are counted as done for
status purposes until the examples supply the missing values.

| Day | Required extra | Fallback | Example gap |
| --- | --- | --- | --- |
| [2016/13](2016/13.py) | `goal_x`, `goal_y` | (31, 39) | Example does not provide the goal coordinates |
| [2018/06](2018/06.py) | `max_distance` | 10,000 | Example does not provide the max distance |
| [2020/09](2020/09.py) | `preamble` | 25 | Example does not provide the preamble length |
| [2020/20](2020/20.py) | `grid_size` | 12 | Example does not provide the grid size |
