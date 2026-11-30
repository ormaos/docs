---
title: ormaos run
description: Runs a command unchanged, records the Python processes it starts into .ormaos/, prints a summary on stderr and exits with the command's exit code.
---

{% cli verb="run" /%}

Everything after `--` is the command, as you would type it. The command runs with its own stdin, stdout and stderr. The summary, at most five lines, goes to stderr after the command ends, each line starting with `ormaos:`.

{% output example="order-sync" cmd="ormaos run -- python job.py" n="1" /%}

## Arguments

### `--only CAPABILITIES`

Records only these capabilities, separated by commas: `context`, `calls`, `exceptions`, `path`, `io`, `logs`, `dataframes`, `tensors`. `context` is always recorded. `path` also needs `calls` and a scope (`--path`); `dataframes` and `tensors` need `calls`. A name that is not a capability is rejected before anything runs, with exit code `2`:

{% output example="exit-codes" cmd="ormaos run --only calls,nothing -- python ok.py" /%}

With `--only context`, nothing is watched inside the program. With any other choice, the calls and exceptions that were not asked for are still followed while the program runs and are left out when the recording is written: the recording is smaller, the program is not much faster. What was left out is in `not_collected`.

{% output example="order-sync" cmd="ormaos run --only context,exceptions,io --json-out overview.json -- python job.py" /%}

### `--values`

Also records values: the arguments and results of calls and the messages of exceptions, when they are of simple types, cut at a size limit, with likely secrets written as `***`. Never recorded without this option. See [Shapes, not values](/python/concepts/shapes-and-values/).

{% output example="order-sync" cmd="ormaos exceptions r4:e1" /%}

### `--path SCOPE`

Also records line by line inside a scope: `file.py`, `file.py:function` or `function`. Can be given more than once. Read the lines with [`ormaos path`](/python/reference/cli/path/).

{% output example="order-sync" cmd="ormaos run --path job.py:sync_orders -- python job.py" /%}

### `--no-io`

Does not record I/O (database, files, subprocesses, HTTP).

### `--json-out FILE`

Also writes the overview of the recording to `FILE`, as the JSON document of `ormaos show --json`. The JSON is never mixed with the output of the program.

## Exit code

The command's own, always. 128 plus the signal number when a signal ended it; `127` when the command was not found; `126` when it could not be started; `2` when the options of `ormaos run` were not understood (the command did not run). See [Exit codes](/python/reference/exit-codes/).

## Before and after the command

- Before: up to four read-only git commands in the working directory (`rev-parse` twice, `status`, and `diff` only when there are uncommitted changes; three in a clean repository), to know which code ran. See [Recording](/python/concepts/recording/).
- After: it waits up to one second for Python processes of the recording that are still alive, then reads the recording to print the summary.
