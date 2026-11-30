---
title: Ormaos documentation
nav: Overview
description: Ormaos records and shows what happened inside your Python execution — the runtime context for your agent and for you.
---

You put `ormaos run --` in front of a command. The program runs unchanged, with its own output and its own exit code, and a recording of what it did is saved next to it in `.ormaos/`: the calls of your code, every exception (also the ones that were caught and never shown), the I/O, the logging records (also the ones the level dropped), what each DataFrame and tensor looked like, and what could not be recorded.

A small command line reads the recording. Every answer is short and ends with `next:`, the commands for the next question.

{% output example="order-sync" cmd="ormaos run -- python job.py" n="1" /%}

The job printed `sync finished: OK`. The four lines after it are Ormaos, on stderr: six exceptions were raised in `validate.py` and handled at `job.py:57` without being raised again, and one file was opened for reading with no `read` call by Python code seen on it. Ormaos shows what happened; you, or your coding agent, decide whether that is what should have happened.

{% onboard-button /%} copies a prompt to paste into Claude Code, Codex, Cursor or another coding agent; [the page](/python/agents/onboard/) shows it.

To read a recording without installing anything, [the demo](https://ormaos.com/demo/) is a terminal in the browser with two jobs already recorded; every command of a `next:` line is a button.

## Start here

{% cards %}
{% card href="/python/install/" title="Install" %}
Python 3.12 or newer, from GitHub, into the environment that runs your program.
{% /card %}
{% card href="/python/quickstart/" title="Quickstart" %}
Record a job, follow the `next:` line, change the code, compare two recordings.
{% /card %}
{% card href="/python/agents/" title="For coding agents" %}
The loop an agent runs: record, read, change, record again, `ormaos diff`.
{% /card %}
{% card href="/python/reference/cli/" title="CLI reference" %}
Every verb and flag, from the argument parser of the version these docs describe.
{% /card %}
{% /cards %}

## What a recording holds

| Part | What is recorded |
|---|---|
| `context` | the command (names only), the names of the environment variables, the exit code, duration, CPU, memory, every Python process |
| `calls` | the call tree of your code, with the shape of each argument and result |
| `exceptions` | every exception that passes through your code: where it was raised, where it was handled, and whether it was `swallowed` |
| `io` | sqlite3 statements, files, subprocesses and HTTP requests, each with the line of your code that caused it |
| `logs` | every `logging` record: level, logger, line, message template; also the ones the level dropped |
| `dataframes` | of a pandas DataFrame or Series at a call: rows, columns, dtypes, nulls |
| `tensors` | of a numpy array or torch tensor at a call: shape, dtype, device, how many NaN and inf |
| `path` | line by line, only inside a scope you ask for |
| `not_collected` | what this run could not record, with the reason |

It records shapes, never values: `orders: list[36 parse.Order]`, not the orders. Values are recorded only in a run where you ask for them with `--values`. Nothing leaves your machine: no AI, no network, no telemetry. See [Shapes, not values](/python/concepts/shapes-and-values/) and [Privacy](/python/concepts/privacy/).

## For agents reading this site

Every page is also plain Markdown: add `.md` to its path (this one is [/index.md](/index.md)), or send `Accept: text/markdown`. [/llms.txt](/llms.txt) lists every page with a one-line description, and [/llms-full.txt](/llms-full.txt) is the whole site in one file.

{% note title="Run ormaos guide first" %}
`ormaos guide` prints the guide for coding agents that matches the installed version, and what that Python can record. These docs describe ormaos at a pinned commit; the guide describes the one you have.
{% /note %}
