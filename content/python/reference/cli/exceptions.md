---
title: ormaos exceptions
description: Lists the exceptions of a recording or a call, swallowed first, or tells one exception, from where it was raised to where it was handled.
---

{% cli verb="exceptions" /%}

For a recording or a call, a list, swallowed first:

{% output example="order-sync" cmd="ormaos exceptions r1" /%}

For one exception:

{% output example="order-sync" cmd="ormaos exceptions r1:e1" /%}

The status of an exception is `swallowed`, `uncaught`, `replaced`, `exit`, `ended at await` or `no handler seen`. See [Exceptions](/python/concepts/exceptions/).

## Arguments

### `address`

A recording, a call (the exceptions that passed through it and the calls below it), or an exception (that one). Default `last`.

### `--limit N`

At most N exceptions in a list. Default 20.

### `--offset N`

Skips the first N exceptions of a list.

### `--json`

A document of kind `exceptions` for a list, `exception` for one. Schemas: [/schemas/exceptions.json](/schemas/exceptions.json), [/schemas/exception.json](/schemas/exception.json).
