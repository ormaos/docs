---
title: ormaos diff
description: Compares two recordings by place in the code and by order, and says what each one has, without saying which one is right.
---

{% cli verb="diff" /%}

{% output example="order-sync" cmd="ormaos diff r1 r3" /%}

The recordings were made in a copy of `order-sync` that is not a git repository, so the answer has no `code:` line and its last line says that the versions of the code were not compared. In a clone of ormaos-examples, `code:` names the commit and the change in `parse.py`.

`diff` matches a call, an exception, an I/O event or a logging record by where it is in the code (file, function, line), and events at the same place by order. It never matches by address. For each kind it says how many places or groups differ, then each difference with the counts and the addresses on both sides.

- `code:` says whether the two recordings ran the same version of the code, when git knows it. When no commit was read in either, there is no `code:` line, and `not compared:` ends with `the versions of the code`. [agent-change](/python/guides/agent-change/) shows a `code:` line.
- `data:` compares the DataFrames, arrays and tensors at the calls: for each place it names the first call where what was recorded is not the same. The smallest and the largest number are not compared.
- `capabilities:` appears when the two recorded different capabilities; what one of them did not record is not compared.
- `not compared:` lists what `diff` never compares: values, shapes of arguments and results, durations, CPU and memory, the lines of `path`, processes and threads.

Two recordings of the same code and the same input give `the same in both` for every kind.

## Arguments

### `a`, `b`

Two recordings: `r3`, `3` or `last`. An address inside a recording is refused.

### `--limit N`

At most N differences of each kind. Default 20.

### `--json`

Kind `diff`. Schema: [/schemas/diff.json](/schemas/diff.json).

## Recordings with different capabilities

{% output example="ml-training" cmd="ormaos diff r1 r2" /%}
