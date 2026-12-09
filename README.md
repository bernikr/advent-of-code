# Advent of Code — Progress Overview

Status snapshot for this repository, based on:

- `aoc -t 120` — full solver run with a 120 second timeout.
- `aoc -e` — example run with a 60 second timeout per example.

Run `uv sync` before both commands so the environment matches `uv.lock`. The
example results depend on the installed example parser; this snapshot uses
`aocd-example-parser` 2026.12.9.

Snapshot date: 2026-12-09.

## Benchmark environment

All timings in this snapshot were measured on the following machine, which is
the reference for future timing comparisons:

- CPU: 11th Gen Intel Core i5-1135G7 @ 2.40 GHz (4 vCPU KVM guest)
- Memory: 7.6 GiB
- OS: Debian 13, Linux 6.12.117
- Python: 3.14.10

The full run reported 1124.81 s of summed batch time for 271 day slots, including
362.58 s spent in the three runs that hit the 120 s timeout. Rerunning those
individually: `2026/09` finishes in 166.0 s, while `2018/19` and `2021/22` do not
finish within a 2 hour guard. The example run covered 608 variants across
253 days and reported 925.63 s, including 8 runs that hit the 60 s timeout.

A day counts as **solved** when it finishes and both parts are accepted and the solution is deterministic, or when the day is a one-part final day and part A is accepted. Runtime does not affect this: the 120 s timeout only bounds the batch run, and days that hit it are rerun individually. A day that does not finish stays open.

A year counts as **complete** only when every day is solved and no counted example fails. A fully solved year with at least one counted failing example is **nearly complete** instead.

## At a glance

| Area | Count |
| --- | ---: |
| Day slots in scope | 271 |
| Solved | 261 (96.3%) |
| Open | 10 |
| — Missing implementation | 5 |
| — Does not finish | 2 |
| — Part B unknown / unimplemented | 2 |
| — Part B flaky | 1 |
| Implemented days with a failing example (counted) | 17 |

The 271 day slots in this snapshot are 2015–2024 (250 days), 2025 (12 days), and the 9 released days of 2026.

## Per-year status

| Year | Day slots | Solved | Completion | Status | Open items |
| --- | ---: | ---: | ---: | --- | --- |
| 2015 | 25 | 25 | 100% | 🟡 Nearly complete | `19` example |
| 2016 | 25 | 25 | 100% | ✅ Complete | — |
| 2017 | 25 | 25 | 100% | ✅ Complete | — |
| 2018 | 25 | 20 | 80% | ❌ Incomplete | `19` (does not finish), `21`, `22b`, `23b`, `24`; 7 example failures |
| 2019 | 25 | 25 | 100% | 🟡 Nearly complete | 5 example failures |
| 2020 | 25 | 24 | 96% | 🟡 Nearly complete | `21b` flaky |
| 2021 | 25 | 21 | 84% | ❌ Incomplete | `22` (does not finish), `23`, `24`, `25` |
| 2022 | 25 | 25 | 100% | 🟡 Nearly complete | `22` example |
| 2023 | 25 | 25 | 100% | 🟡 Nearly complete | `21` example |
| 2024 | 25 | 25 | 100% | 🟡 Nearly complete | `24` example |
| 2025 | 12 | 12 | 100% | 🟡 Nearly complete | `12` example |
| 2026 | 9 | 9 | 100% of released | 🟢 In progress | Event ongoing |

### Complete years

- **2016** — 25/25
- **2017** — 25/25
- **2026** — 9/9 released days solved with no failing examples; the event is still running

### Years still open

- **2015** — day 19 has a failing example
- **2018** — day 19 does not finish, two days are missing, two part B answers are unverified, and seven days have failing examples
- **2019** — five days have failing examples
- **2020** — part B of day 21 is non-deterministic
- **2021** — day 22 does not finish and three days are missing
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
| [2018/19](2018/19.py) | Go With The Flow | both | ⏳ Does not finish | Part A finishes in 1.8 s; part B evaluates ~10,551,292² ≈ 1.1 × 10¹⁴ loop iterations, so it did not finish in 2 h; the example also times out |
| [2018/22](2018/22.py) | Mode Maze | b | ❔ Unknown | Part A passes; part B returns `None`, so the answer is unverified |
| [2018/23](2018/23.py) | Experimental Emergency Teleportation | b | ❔ Unknown | Part A passes; part B returns `None`, so the answer is unverified |
| [2020/21](2020/21.py) | Allergen Assessment | b | 🎲 Flaky | Part B passed in this run but failed 4 of 12 isolated runs with `KeyError`; the source has a TODO saying it is non-deterministic |
| [2021/22](2021/22.py) | Reactor Reboot | both | ⏳ Does not finish | Did not finish in 2 h without a timeout; examples pass |

## Optimization backlog

Times come from the last full run on the benchmark machine above. The 120 s timeout only bounds the batch run; days that hit it were rerun individually, so `2026/09` has a real time while `2018/19` and `2021/22` did not finish within a 2 h guard. Roughly 0.10 s is process startup overhead, so these times should be compared relatively.

### Critical: no result

| Day | Title | Time |
| --- | --- | ---: |
| [2018/19](2018/19.py) | Go With The Flow | > 2 h (no result) |
| [2021/22](2021/22.py) | Reactor Reboot | > 2 h (no result) |
| [2026/09](2026/09.py) | Peaceful Parlor | 166.01 s |

`2026/09` finishes in 166.0 s. `2018/19` and `2021/22` did not finish within a 2 h guard and need algorithmic work, not just a longer timeout.

### Heavy: 30–120 s

| Day | Title | Time |
| --- | --- | ---: |
| [2023/23](2023/23.py) | A Long Walk | 112.60 s |
| [2024/24](2024/24.py) | Crossed Wires | 45.48 s |
| [2019/20](2019/20.py) | Donut Maze | 42.18 s |

`2023/23` finishes 7.4 s before the 120 s timeout.

### Moderate: 10–30 s

| Day | Title | Time |
| --- | --- | ---: |
| [2018/15](2018/15.py) | Beverage Bandits | 28.45 s |
| [2020/15](2020/15.py) | Rambunctious Recitation | 24.04 s |
| [2022/18](2022/18.py) | Boiling Boulders | 22.84 s |
| [2024/06](2024/06.py) | Guard Gallivant | 22.64 s |
| [2022/16](2022/16.py) | Proboscidea Volcanium | 22.56 s |
| [2016/05](2016/05.py) | How About a Nice Game of Chess? | 22.55 s |
| [2022/15](2022/15.py) | Beacon Exclusion Zone | 22.34 s |
| [2017/15](2017/15.py) | Dueling Generators | 21.84 s |
| [2024/14](2024/14.py) | Restroom Redoubt | 20.34 s |
| [2016/14](2016/14.py) | One-Time Pad | 17.94 s |
| [2018/05](2018/05.py) | Alchemical Reduction | 17.53 s |
| [2024/20](2024/20.py) | Race Condition | 16.54 s |
| [2016/11](2016/11.py) | Radioisotope Thermoelectric Generators | 16.44 s |
| [2018/18](2018/18.py) | Settlers of The North Pole | 12.62 s |
| [2017/22](2017/22.py) | Sporifica Virus | 12.22 s |
| [2018/14](2018/14.py) | Chocolate Charts | 11.62 s |
| [2020/23](2020/23.py) | Crab Cups | 11.53 s |
| [2022/23](2022/23.py) | Unstable Diffusion | 11.23 s |
| [2016/12](2016/12.py) | Leonardo's Monorail | 10.92 s |
| [2015/20](2015/20.py) | Infinite Elves and Infinite Houses | 10.42 s |

### Borderline: 5–10 s

These are not yet a problem, but they are close enough to the 10 s line to watch:

`2016/18` 9.22 s, `2021/18` 8.92 s, `2021/20` 8.82 s, `2022/24` 8.82 s, `2015/22` 7.11 s, `2024/07` 6.42 s, `2017/17` 6.11 s, `2018/09` 5.31 s.

Several examples are also slow, so fixing these helps both runs. The seven
`2020/15` examples take about 23.8–24.4 s each, while `2017/15` takes 22.4 s and
`2016/14` takes 21.1 s. `2015/11` example 2 takes 19.8 s, and `2018/14`
example 6 finishes just under the limit at 57.9 s.

## Example compatibility

`aoc -e` ran 20 days with at least one failing example variant. Three of those are simply the missing modules (`2018/24`, `2021/23`, `2021/25`), leaving **17 implemented days with example failures**. All example parameters are now supplied by the parser. `2020/21` is separately flaky: it passed in this run but failed 4 of 12 isolated reruns. Examples keep a hard 60 s per-variant timeout; they should never need it, so an example timeout is a failure to fix.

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
