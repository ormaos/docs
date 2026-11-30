---
title: Overhead
description: What recording costs, as measured by the benchmark of ormaos-python on two workloads on one machine.
---

Recording adds work to every call of your code. A program that makes very many small calls runs many times slower while it is recorded, and its recording is large. A program that spends its time in I/O or inside libraries is affected much less.

## The measurement

The numbers below are from `bench/RESULTS.md` of ormaos-python at the pinned commit, written by `bench/run.py` on {% measured source="../ormaos-python/bench/RESULTS.md" %}2026-11-28{% /measured %}, with ormaos-python at commit {% measured source="../ormaos-python/bench/RESULTS.md" %}0881a3df9b5a1dfc16dbc220704274dcf04e8e66{% /measured %} and no uncommitted changes: {% measured source="../ormaos-python/bench/RESULTS.md" %}N: 20 runs of each row, after 1 discarded, on CPython 3.13.17{% /measured %}. Each time is the whole command, from start to exit, in milliseconds of wall-clock time; with Ormaos it includes starting the CLI and reading the recording back for the summary.

| Workload | Without Ormaos | With `ormaos run -- python` | Ratio |
|---|---|---|---|
| CPU: 150,000 calls of small pure-Python functions | {% measured source="../ormaos-python/bench/RESULTS.md" %}85.4 ms{% /measured %} | {% measured source="../ormaos-python/bench/RESULTS.md" %}2711.0 ms{% /measured %} | {% measured source="../ormaos-python/bench/RESULTS.md" %}x31.76{% /measured %} |
| I/O: a SQLite file and 200 small files | {% measured source="../ormaos-python/bench/RESULTS.md" %}36.3 ms{% /measured %} | {% measured source="../ormaos-python/bench/RESULTS.md" %}274.9 ms{% /measured %} | {% measured source="../ormaos-python/bench/RESULTS.md" %}x7.57{% /measured %} |

The medians. The CPU workload is the worst case: the cost grows with the number of calls.

## By capability set

| Capability set | CPU workload | I/O workload |
|---|---|---|
| context only (`ormaos run` around a Python that starts without the recorder) | {% measured source="../ormaos-python/bench/RESULTS.md" %}143.4 ms (x1.68){% /measured %} | {% measured source="../ormaos-python/bench/RESULTS.md" %}95.2 ms (x2.62){% /measured %} |
| calls and exceptions (`--no-io`) | {% measured source="../ormaos-python/bench/RESULTS.md" %}2573.7 ms (x30.15){% /measured %} | {% measured source="../ormaos-python/bench/RESULTS.md" %}149.1 ms (x4.10){% /measured %} |
| calls, exceptions and path | {% measured source="../ormaos-python/bench/RESULTS.md" %}2768.6 ms (x32.44){% /measured %} | {% measured source="../ormaos-python/bench/RESULTS.md" %}152.2 ms (x4.19){% /measured %} |
| calls, exceptions and io (the default) | {% measured source="../ormaos-python/bench/RESULTS.md" %}2711.0 ms (x31.76){% /measured %} | {% measured source="../ormaos-python/bench/RESULTS.md" %}274.9 ms (x7.57){% /measured %} |

The machine, the spread of the runs (p25 to p75, min to max) and what each recording held are in [bench/RESULTS.md](https://github.com/ormaos/ormaos-python/blob/656605aef388b90544e7ad7e9bbb237659e8f51e/bench/RESULTS.md). These are two workloads on one machine; another program has another number of calls per second, and another cost.

## Recording less

- `ormaos run --only context,exceptions,io -- <command>` leaves out the call tree. With any choice other than `context`, calls are still followed while the program runs and left out when the recording is written: the recording is smaller, the program is not much faster.
- `ormaos run --only context` watches nothing inside the program.
- `ormaos run --no-io` records without I/O.
- `with ormaos.record():` records only one block.

## Other costs

- Describing data reads the whole of a DataFrame or array at every call that receives or returns it, bounded by size and by time per process (see [Limits](/python/reference/limits/)).
- `tree`, `exceptions`, `io`, `logs`, `path` and `diff` load the whole recording to answer.
- `ormaos run` runs up to four read-only git commands before the command (`rev-parse` twice, `status`, and `diff` only when there are uncommitted changes; three in a clean repository), and waits up to one second at the end for Python processes that are still alive.
