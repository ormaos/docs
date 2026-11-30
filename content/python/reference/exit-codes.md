---
title: Exit codes
description: The exit codes of ormaos run and of the reading verbs, each with a real run that produced it.
---

| Command | Code | When |
|---|---|---|
| `ormaos run -- <command>` | the command's own | always, whatever was or was not recorded (for example `0`, or `3` below) |
| | 128 plus the signal number | the command was ended by a signal, as a shell reports it (`143` for signal 15) |
| | `127` | the command was not found; a recording of its context is still written |
| | `126` | the command could not be started; a recording of its context is still written |
| | `2` | the options of `ormaos run` were not understood; the command did not run |
| a reading verb, `guide` | `0` | it answered |
| | `1` | the question has no answer: no such recording or address, no lines recorded for that call (`path`), a recording that cannot be read, a file that cannot be written (`guide --write`) |
| | `2` | the command line was not understood |
| | `141` | the reader closed the pipe before the output ended: it ends there and prints nothing more, with the code a shell reports for a closed pipe (128 plus `SIGPIPE`). With a reader that waits for input, like `head`, that happens only for an output larger than the pipe buffer; a short output piped into `head -3` exits `0` |

With `--json`, the reason of a `1` or a `2` is a JSON document of kind `error` on stdout; without it, the reason is on stderr.

## `ormaos run`

{% output example="exit-codes" cmd="ormaos run -- python ok.py" /%}

{% output example="exit-codes" cmd="ormaos run -- python three.py" /%}

{% output example="exit-codes" cmd="ormaos run -- python term.py" /%}

{% output example="exit-codes" cmd="ormaos run -- no-such-program" /%}

{% output example="exit-codes" cmd="ormaos run -- ./not-executable" /%}

Both were recorded: `r4` and `r5` hold the context of a command that did not start.

{% output example="exit-codes" cmd="ormaos list" /%}

{% output example="exit-codes" cmd="ormaos run" /%}

## Reading verbs

{% output example="exit-codes" cmd="ormaos show r1" /%}

{% output example="exit-codes" cmd="ormaos show r9" /%}

{% output example="exit-codes" cmd="ormaos tree r1:c999" /%}

{% output example="exit-codes" cmd="ormaos tree --limit 0" /%}

{% output example="exit-codes" cmd="ormaos tree --lim 5" /%}
