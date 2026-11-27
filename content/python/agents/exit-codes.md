---
title: Exit codes for agents
nav: Exit codes
description: What the exit code of ormaos run and of a reading verb tells an agent, and where the reason is.
---

## `ormaos run` returns the command's code

`ormaos run -- <command>` exits with the exit code of the command, whatever was or was not recorded. An agent can put `ormaos run --` in front of a command without changing how it checks the result.

{% output example="exit-codes" cmd="ormaos run -- python three.py" /%}

A command ended by a signal gives 128 plus the signal number, as a shell reports it:

{% output example="exit-codes" cmd="ormaos run -- python term.py" /%}

The recording is then `(incomplete)`, and `not collected` says which process may miss its last events.

When the command cannot be started, `ormaos run` exits with `127` (not found) or `126` (not runnable), and nothing is recorded:

{% output example="exit-codes" cmd="ormaos run -- no-such-program" /%}

## A reading verb: 0, 1 or 2

| Code | Meaning |
|---|---|
| `0` | it answered |
| `1` | the question has no answer: no such recording or address, nothing recorded there, a recording that cannot be read |
| `2` | the command line was not understood |

The reason is on stderr, or in the JSON document with `--json`.

{% output example="exit-codes" cmd="ormaos path r1" /%}

An option is written in full: `--lim` is not `--limit`.

{% output example="exit-codes" cmd="ormaos tree --lim 5" /%}

The full table, with every case, is in [Exit codes](/python/reference/exit-codes/).
