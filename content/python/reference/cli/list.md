---
title: ormaos list
description: Lists the recordings in .ormaos/, newest first, each with its state, how it ended, its counts and its command.
---

{% cli verb="list" /%}

{% output example="order-sync" cmd="ormaos list" n="2" /%}

Each recording has a state: `complete`, `incomplete` (a process ended without writing everything, or the run has no end record) or `in progress` (no end record yet, and its process is alive). A recording of a `with ormaos.record():` block says `record() block` where a run says its exit code:

{% output example="notebook" cmd="ormaos list" /%}

A recording that cannot be read is listed after the others, with the reason, and the others are still listed: `r1  cannot be read (in the header of run.jsonl, ...)` for a `run.jsonl` with a part that is not in the form this version writes, or the name of the error (`PermissionError`). In `--json` it is in `unreadable`, with `recording` and `reason`.

## Arguments

### `--limit N`

At most N recordings. Default 10.

### `--offset N`

Skips the N newest recordings.

### `--json`

Kind `list`. Schema: [/schemas/list.json](/schemas/list.json).
