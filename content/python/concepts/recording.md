---
title: What a recording is
nav: Recording
description: A recording is a folder in .ormaos/ that holds what the Python processes of one command, or one block, did while they ran.
---

`ormaos run -- <command>` runs the command unchanged and records every Python process it creates into `.ormaos/r<N>/`, in the directory where you ran it. `with ormaos.record():` does the same for a block of a script or a notebook cell. A recording is read with the `ormaos` verbs; reading never runs the program.

## What it holds

| Capability | What |
|---|---|
| `context` | the command (names only), the names of the environment variables, the exit code, duration, CPU and memory, every Python process the command started |
| `calls` | the call tree of your code, with the shape of the arguments and of the result, the file and line, how long each call took |
| `exceptions` | every exception that passes through your code, where it was raised and where it was handled |
| `io` | sqlite3 statements, files opened, read and written, subprocesses started and HTTP requests, each with the line of your code that caused it |
| `logs` | every record your code asks of `logging`: level, logger, line, message template, how many arguments; also the ones the level dropped |
| `dataframes` | of each pandas DataFrame or Series that a call of your code receives or returns: rows, columns, dtypes, nulls per column |
| `tensors` | of each numpy array or torch tensor that a call of your code receives or returns: shape, dtype, device, how many NaN and inf, the smallest and largest number |
| `path` | line by line, only inside a scope you ask for with `--path` |
| `not_collected` | what this run could not record, with the reason |

Every call, exception, I/O event and logging record says which process, which thread and, inside asyncio, which task it ran in: small numbers that belong to one recording (`process 2`, `thread 3`, `task 5`).

## Your code

"Your code" is every file outside the standard library and outside `site-packages`. Code compiled from a string is yours when its file name is `<string>`, `<stdin>` or a notebook cell. Calls inside the standard library and installed packages are not recorded; an exception raised inside a library is recorded when it passes through your code, with the first line of your code it was seen at. Set `ORMAOS_ONLY` to a list of paths to narrow what counts as yours.

## Which code ran

Before the command starts, `ormaos run` asks git for the commit and whether there are uncommitted changes, and keeps a hash, a flag, the number of changed files and a hash of the changes: no file name, no branch name, no content. `ormaos show` prints it:

{% output example="agent-change" cmd="ormaos show r2" /%}

Outside a repository, or without `git`, the recording says that the commit was not read, and why. `ormaos diff` says when two recordings ran different versions of the code.

## How it is observed

Ormaos records with `sys.monitoring` (PEP 669) and Python's audit events. It replaces and wraps nothing: `open` is still `open`, a connection is still a `sqlite3.Connection`. The recorder starts in child processes through a `.pth` file, driven by environment variables. Two things touch the program: it takes one `sys.monitoring` tool id, and it sets the sqlite3 trace callback of each connection, because sqlite3 has no event for statements. See [Limits](/python/reference/limits/) and the [Limitations of ormaos-python](https://github.com/ormaos/ormaos-python#limitations).

## Fail open

If Ormaos fails, the program runs unchanged: every callback is guarded, and on an internal error recording stops and the reason goes to `not_collected`. A test of ormaos-python runs the demo with and without Ormaos and compares stdout, stderr and the exit code.

## A recording that is not complete

The recorder writes while the program runs, so a recording can be read while the program is still running, and after `kill -9`. Each recording has a state: `complete`, `incomplete` or `in progress`. For every process that a signal ended, the summary of the run and `ormaos show` say which signal, and who sent it when the program sent it (here the program ended itself with `os.kill`):

{% output example="exit-codes" cmd="ormaos run -- python term.py" /%}
