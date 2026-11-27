---
title: Exceptions
description: Every exception that passes through your code is recorded with where it was raised, the calls it left and where it was handled, and gets a status such as swallowed or uncaught.
---

An exception is recorded when it passes through your code: where it was raised, the calls it left, where it was handled. Its message is a value and is not recorded without `--values`; its type and the shape of its arguments are.

{% output example="order-sync" cmd="ormaos exceptions r1:e1" /%}

## Status

| Status | Meaning |
|---|---|
| `swallowed` | it entered an `except` and was not raised again; "handled at" is the line of that `except` |
| `uncaught` | it ended the program |
| `replaced` | another exception was raised from its handler |
| `exit` | a `SystemExit` that ended the program; one that your program catches is `swallowed` like any other |
| `ended at await` | the `StopIteration` that hands over the result of an awaited future (see below) |
| `no handler seen` | it left your code and no handler was seen |

`ormaos exceptions` lists swallowed exceptions first. `ormaos show` and the summary group them by type, place raised and place handled.

## Raised inside a library

When an exception is raised inside the standard library or an installed package, the recording gives the place where it was raised and the first line of your code where it was seen:

{% output example="ai-app" cmd="ormaos exceptions r1:e1" /%}

## Taken by the interpreter

Python raises some exceptions and takes them itself, without an `except` of your code. The `StopIteration` that ends a `for` over an iterator implemented in Python is one; Ormaos counts these apart:

{% output example="notebook" cmd="ormaos exceptions r1:e1" /%}

When a coroutine awaits a future and the future finishes (`await asyncio.gather(...)`), Python raises a `StopIteration` inside the coroutine and takes it itself. Ormaos records each one, counts them apart and groups them by the line of the `await` (`StopIteration ended at await`).

## Following an exception

An exception address given to `tree`, `io`, `logs` or `path` means the call that handled it:

{% output example="order-sync" cmd="ormaos logs r1:e1" /%}

## What can be imprecise

- For `except*` the handler line is the first clause of the `try`.
- An exception kept and raised again later (`raise saved`) is reported at the line where it was first raised.
- Two exceptions of the same type, the second created exactly where the first one just left, can be read as one.
