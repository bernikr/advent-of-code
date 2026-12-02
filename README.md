# Advent of Code — Progress Overview

Status snapshot for this repository, based on:

- `aoc -t 120` — full solver run with a 120 second timeout.
- `aoc -e` — example run with a 60 second timeout per example.

Snapshot date: 2026-12-02. `2016/16` was re-checked after the original snapshot and is confirmed solved.

A day counts as **solved** when both parts are accepted, or when the day is a one-part final day and part A is accepted. The original full run predates commit `1474690` (`2016 16 fix`); a follow-up run after that commit passes both parts, and `aoc -e` passes both examples.

## At a glance

| Area | Count |
| --- | ---: |
| Day slots in scope | 264 |
| Solved | 251 (95.1%) |
| Open | 13 |
| — Missing implementation | 5 |
| — Timed out (≥ 120 s) | 4 |
| — Part B unknown / unimplemented | 2 |
| — Part B placeholder | 1 |
| — Part B flaky | 1 |
| Implemented days with a failing example | 47 |

The 264 day slots in this snapshot are 2015–2024 (250 days), 2025 (12 days), and the 2 released days of 2026.

## Per-year status

| Year | Day slots | Solved | Completion | Status | Open items |
| --- | ---: | ---: | ---: | --- | --- |
| 2015 | 25 | 25 | 100% | ✅ Complete | — |
| 2016 | 25 | 25 | 100% | ✅ Complete | — |
| 2017 | 25 | 25 | 100% | ✅ Complete | — |
| 2018 | 25 | 20 | 80% | ❌ Incomplete | `19`, `21`, `22b`, `23b`, `24` |
| 2019 | 25 | 24 | 96% | 🟡 Nearly complete | `22b` placeholder |
| 2020 | 25 | 24 | 96% | 🟡 Nearly complete | `21b` flaky |
| 2021 | 25 | 21 | 84% | ❌ Incomplete | `22`, `23`, `24`, `25` |
| 2022 | 25 | 24 | 96% | 🟡 Nearly complete | `16` |
| 2023 | 25 | 24 | 96% | 🟡 Nearly complete | `23` |
| 2024 | 25 | 25 | 100% | ✅ Complete | — |
| 2025 | 12 | 12 | 100% | ✅ Complete | — |
| 2026 | 2 | 2 | 100% of released | 🟢 In progress | Event ongoing |

### Complete years

- **2015** — 25/25
- **2016** — 25/25 (verified after the `2016/16` fix)
- **2017** — 25/25
- **2024** — 25/25
- **2025** — 12/12
- **2026** — 2/2 released days solved; the event is still running

### Years still open

- **2018** — one timeout, two missing days, two unverified part B answers
- **2019** — part B of day 22 is a placeholder
- **2020** — part B of day 21 is non-deterministic
- **2021** — one timeout and three missing days
- **2022** — one timeout
- **2023** — one timeout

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
| [2020/21](2020/21.py) | Allergen Assessment | b | 🎲 Flaky | Part A passes; part B returned `None` in this run. The source has a TODO saying it is non-deterministic |
| [2021/22](2021/22.py) | Reactor Reboot | both | ⏱️ Timeout | No result within 120 s; examples pass |
| [2022/16](2022/16.py) | Proboscidea Volcanium | both | ⏱️ Timeout | No result within 120 s; example passes in about 1.7 s |
| [2023/23](2023/23.py) | A Long Walk | both | ⏱️ Timeout | No result within 120 s; example passes in under 1 s |

## Optimization backlog

Times come from the full run. A day at 120 s or more did not finish before the runner timeout, so its real runtime is unknown. Roughly 0.10 s is process startup overhead, so these times should be compared relatively.

### Critical: did not finish

| Day | Title | Reported |
| --- | --- | ---: |
| [2022/16](2022/16.py) | Proboscidea Volcanium | 124.21 s |
| [2023/23](2023/23.py) | A Long Walk | 120.59 s |
| [2021/22](2021/22.py) | Reactor Reboot | 120.57 s |
| [2018/19](2018/19.py) | Go With The Flow | 120.56 s |

### Heavy: 30–120 s

| Day | Title | Time |
| --- | --- | ---: |
| [2024/24](2024/24.py) | Crossed Wires | 110.27 s |
| [2018/15](2018/15.py) | Beverage Bandits | 85.70 s |
| [2019/20](2019/20.py) | Donut Maze | 77.28 s |
| [2022/15](2022/15.py) | Beacon Exclusion Zone | 56.22 s |
| [2022/18](2022/18.py) | Boiling Boulders | 55.53 s |
| [2016/05](2016/05.py) | How About a Nice Game of Chess? | 50.82 s |
| [2024/14](2024/14.py) | Restroom Redoubt | 47.82 s |
| [2017/15](2017/15.py) | Dueling Generators | 44.71 s |
| [2024/06](2024/06.py) | Guard Gallivant | 43.31 s |
| [2016/14](2016/14.py) | One-Time Pad | 41.00 s |
| [2018/05](2018/05.py) | Alchemical Reduction | 38.79 s |
| [2016/11](2016/11.py) | Radioisotope Thermoelectric Generators | 35.68 s |
| [2020/15](2020/15.py) | Rambunctious Recitation | 34.88 s |
| [2018/18](2018/18.py) | Settlers of The North Pole | 32.07 s |

### Moderate: 10–30 s

| Day | Title | Time |
| --- | --- | ---: |
| [2017/22](2017/22.py) | Sporifica Virus | 28.26 s |
| [2018/14](2018/14.py) | Chocolate Charts | 26.66 s |
| [2016/12](2016/12.py) | Leonardo's Monorail | 25.06 s |
| [2022/23](2022/23.py) | Unstable Diffusion | 24.87 s |
| [2020/23](2020/23.py) | Crab Cups | 21.95 s |
| [2021/18](2021/18.py) | Snailfish | 21.75 s |
| [2016/18](2016/18.py) | Like a Rogue | 21.05 s |
| [2021/20](2021/20.py) | Trench Map | 19.95 s |
| [2022/24](2022/24.py) | Blizzard Basin | 16.85 s |
| [2015/22](2015/22.py) | Wizard Simulator 20XX | 16.54 s |
| [2024/20](2024/20.py) | Race Condition | 14.64 s |
| [2015/20](2015/20.py) | Infinite Elves and Infinite Houses | 14.33 s |
| [2024/07](2024/07.py) | Bridge Repair | 13.44 s |
| [2017/17](2017/17.py) | Spinlock | 12.14 s |
| [2018/09](2018/09.py) | Marble Mania | 10.73 s |
| [2022/08](2022/08.py) | Treetop Tree House | 10.63 s |
| [2018/06](2018/06.py) | Chronal Coordinates | 10.43 s |
| [2019/16](2019/16.py) | Flawed Frequency Transmission | 10.33 s |
| [2022/20](2022/20.py) | Grove Positioning System | 10.13 s |

### Borderline: 5–10 s

These are not yet a problem, but they are close enough to the 10 s line to watch:

`2019/25` 9.93 s, `2020/11` 9.42 s, `2017/14` 8.72 s, `2017/24` 8.02 s, `2017/25` 8.02 s, `2024/22` 7.92 s, `2022/14` 7.62 s, `2021/15` 7.22 s, `2017/05` 7.12 s, `2022/19` 6.44 s, `2021/19` 5.82 s, `2025/08` 5.82 s, `2019/18` 5.62 s, `2022/17` 5.22 s, `2015/04` 5.12 s, `2021/17` 5.11 s.

Several examples are also slow, so fixing these helps both runs. For example, `2017/15` takes about 51 s on its example and `2016/14` about 47 s.

## Example compatibility

`aoc -e` ran 50 days with at least one failing example variant. Three of those are simply the missing modules (`2018/24`, `2021/23`, `2021/25`), leaving **47 implemented days with example failures**.

This section only covers implemented days. Days with no example data are listed separately below.

### 2015

| Day | Failing examples | Observed | Likely adaptation |
| --- | --- | --- | --- |
| [2015/19](2015/19.py) | 1, 2, 4 | Timeout (60 s); example 3 passes | Optimize the example search path |

### 2016

| Day | Failing examples | Observed | Likely adaptation |
| --- | --- | --- | --- |
| [2016/09](2016/09.py) | 1, 2, 4, 6 | Timeout (60 s) | Optimize decompression for long example inputs |
| [2016/13](2016/13.py) | 1 | Timeout (60 s) | Avoid exploring the full space for small inputs |
| [2016/20](2016/20.py) | 1 | Timeout (60 s) | Review search bounds |
| [2016/22](2016/22.py) | 1 | Timeout (60 s) | Review search strategy |

### 2017

| Day | Failing examples | Observed | Likely adaptation |
| --- | --- | --- | --- |
| [2017/16](2017/16.py) | 1 | Part A and B wrong; fixed 16-letter alphabet, example uses 5 | Derive dance size from the input |
| [2017/18](2017/18.py) | 2 | `PicklingError` on a local lambda | Avoid the unpicklable closure |
| [2017/20](2017/20.py) | 1, 2 | Entry point returned no answers | Make example inputs return answers |
| [2017/21](2017/21.py) | 1 | Entry point returned no answers | Make example inputs return answers |
| [2017/22](2017/22.py) | 1, 2, 4 | Wrong part A for examples 1–2; wrong part B for example 4; example 3 passes | Iteration counts are fixed to 10,000 / 10,000,000 |

### 2018

| Day | Failing examples | Observed | Likely adaptation |
| --- | --- | --- | --- |
| [2018/01](2018/01.py) | 1–8 | Entry point returned no answers for every example | Make the solver handle example data and terminate |
| [2018/06](2018/06.py) | 1 | Part B `72` instead of `16` | The 10,000 distance threshold is fixed; the example uses 32 |
| [2018/07](2018/07.py) | 1 | Part B `253` instead of `15` | Worker count and 60 s step time are fixed |
| [2018/10](2018/10.py) | 1 | Part A `None` instead of `HI` | OCR/message output is not matched |
| [2018/13](2018/13.py) | 1, 2 | Timeout (60 s) | Optimize cart simulation / collision handling |
| [2018/14](2018/14.py) | 5–8 | Timeout (60 s); examples 1–4 pass | Optimize part B for large example sequences |
| [2018/16](2018/16.py) | 1 | Entry point returned no answers | Input split assumes the full puzzle file layout |
| [2018/19](2018/19.py) | 1 | Timeout (60 s) | Optimize the register machine |
| [2018/22](2018/22.py) | 1 | Part B `None` instead of `45` | Part B is not implemented |
| [2018/23](2018/23.py) | 2 | Part B `None` instead of `36` | Part B is not implemented |

### 2019

| Day | Failing examples | Observed | Likely adaptation |
| --- | --- | --- | --- |
| [2019/04](2019/04.py) | 1, 4, 5, 6 | Part A wrong; part B wrong for examples 4 and 6 | The range end is excluded, so equal start/end examples produce an empty range |
| [2019/08](2019/08.py) | 1, 2 | Part A `4` instead of `1`; part B `None` instead of the glyph | Image dimensions are fixed to 25×6; OCR output is not matched |
| [2019/09](2019/09.py) | 1 | Part A `109` instead of the full output sequence | Only the first output value is emitted |
| [2019/12](2019/12.py) | 1, 2 | Part A wrong; part B passes | 1,000 simulation steps are fixed; examples use 10 and 100 |
| [2019/16](2019/16.py) | 1–4 | Part A returns `23845678` for all four; examples 5–10 pass | Review pattern construction for short example inputs |
| [2019/18](2019/18.py) | 7–9 | Entry point returned no answers; examples 1–6 pass | Review part B on the smaller example maps |
| [2019/20](2019/20.py) | 2 | Timeout (60 s); examples 1 and 3 pass | Optimize the recursive maze search |
| [2019/24](2019/24.py) | 1 | Part B `1922` instead of `99` | 200 minutes is fixed; the example expects 10 |

### 2020

| Day | Failing examples | Observed | Likely adaptation |
| --- | --- | --- | --- |
| [2020/09](2020/09.py) | 1 | Entry point returned no answers | Target value `1639024365` and preamble size 25 are fixed |
| [2020/12](2020/12.py) | 1 | Part A `9` instead of `25`; part B passes | Review the direction/rotation logic |
| [2020/14](2020/14.py) | 1 | Timeout (60 s); example 2 passes | Review why example 1 does not finish |
| [2020/20](2020/20.py) | 1 | Part B `None` instead of `273` | Grid size is fixed to 12×12; the example is 3×3 |
| [2020/23](2020/23.py) | 1 | Part A `None` instead of `67384529`; part B passes | Make part A work on the short example arrangement |

### 2021

| Day | Failing examples | Observed | Likely adaptation |
| --- | --- | --- | --- |
| [2021/08](2021/08.py) | 1, 2 | Entry point returned no answers | Make the example inputs return answers |
| [2021/13](2021/13.py) | 1 | Part B `None` instead of the expected glyph; part A passes | OCR output is not matched |

### 2022

| Day | Failing examples | Observed | Likely adaptation |
| --- | --- | --- | --- |
| [2022/10](2022/10.py) | 1 | Part B `None` instead of `CRT`; part A passes | OCR output is not matched |
| [2022/15](2022/15.py) | 1 | Part A `None` instead of `26`; part B passes | Row 2,000,000 and the 4,000,000 search bound are fixed |
| [2022/19](2022/19.py) | 1 | Entry point returned no answers | Make the CP-SAT model return an example answer |
| [2022/22](2022/22.py) | 1 | Part B `None` instead of `5031`; part A passes | Cube edge mapping is hardcoded for the 50×50 input |

### 2023

| Day | Failing examples | Observed | Likely adaptation |
| --- | --- | --- | --- |
| [2023/04](2023/04.py) | 1 | Part A `12` instead of `13`; part B `26` instead of `30` | Card header parsing assumes the padded full-input format |
| [2023/10](2023/10.py) | 6 | Entry point returned no answers; examples 1–5 pass | Handle the layout used by example 6 |
| [2023/11](2023/11.py) | 1 | Part B `82000210` instead of `8410`; part A passes | Expansion factor is fixed to 1,000,000; the example uses 10 |
| [2023/21](2023/21.py) | 1–7 | Part A and B wrong; part B returns the real-input result for every example | Step count is fixed to 26,501,365 |
| [2023/24](2023/24.py) | 1 | Part A `0` instead of `2`; part B passes | Test area 200,000,000,000,000–400,000,000,000,000 is fixed |

### 2024

| Day | Failing examples | Observed | Likely adaptation |
| --- | --- | --- | --- |
| [2024/08](2024/08.py) | 2 | Part B `23` instead of `9`; example 1 passes | Review resonant-antinode geometry |
| [2024/24](2024/24.py) | 3 | Part B `None` instead of `z00,z01,z02,z05` | Input size is fixed to 45 bits; the example uses far fewer |

### 2025

| Day | Failing examples | Observed | Likely adaptation |
| --- | --- | --- | --- |
| [2025/12](2025/12.py) | 1 | Part A `0` instead of `2` | The fitting check only handles the simple 3×3-block case |

## Days with no example data

The following days have no `aoc -e` coverage, so their example compatibility is unknown:

- 2015/16, 2015/20, 2015/21, 2015/22
- 2016/25
- 2017/23
- 2019/02, 2019/11, 2019/13, 2019/15, 2019/17, 2019/19, 2019/21, 2019/22, 2019/23, 2019/25

`2018/21` and `2021/24` also have no example data, but both are missing implementations.

## Suggested order

1. Finish the five missing days: `2018/21`, `2018/24`, `2021/23`, `2021/24`, `2021/25`.
2. Complete the two unknown part B answers: `2018/22` and `2018/23`.
3. Replace the `2019/22` part B placeholder and make `2020/21` deterministic.
4. Attack the four timeouts: `2018/19`, `2021/22`, `2022/16`, `2023/23`.
5. Work down the 10 s+ optimization list, starting with `2024/24`, `2018/15`, `2019/20`, and `2022/15`.
6. Fix example assumptions, prioritizing days that also have real-solution problems (`2018/19`, `2018/22`, `2018/23`) and the low-effort hardcoded cases (`2019/04`, `2019/12`, `2019/24`, `2020/09`, `2020/20`, `2022/15`, `2023/11`, `2023/21`, `2024/24`).
