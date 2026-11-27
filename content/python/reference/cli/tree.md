---
title: ormaos tree
description: Shows the calls below a recording or a call, with the shape of each argument and result, where each call is and how long it took.
---

{% cli verb="tree" /%}

{% output example="order-sync" cmd="ormaos tree r1 --depth 2" /%}

Each line is one call: its address, the qualified name, the shape of each argument and of the result (`-> raised` when it ended with an exception), the file and line, the duration, then what it holds: `io N`, `logs N`, the exceptions it swallowed, and `calls below: N`. Under a call that received or returned a DataFrame, an array or a tensor, one more line per such value says its rows, columns, dtypes and nulls, or its shape, dtype, device, NaN and inf.

When a list, tuple, set or dict has more than 50 items, its length is exact and the types are those of its first 50 items: `list[1000 int in the first 50]`.

## Arguments

### `address`

A recording (the top of its calls), a call, or an exception (the call that handled it). Default `last`.

### `--depth N`

How many levels below the address. Default 2.

### `--limit N`

At most N calls. Default 30. The answer says how many were not shown and gives the `--offset` to see them.

### `--offset N`

Skips the first N calls.

{% output example="order-sync" cmd="ormaos tree r1:c130 --depth 1 --limit 4" /%}

### `--function NAME`

A flat list of every call of one function below the address, in the order they ran. The name is the qualified name (`Order.total`), its last part (`total`) or a glob (`check_*`).

{% output example="order-sync" cmd="ormaos tree r1 --function check_order --limit 5" /%}

### `--file GLOB`

A flat list of the calls of the files that match: `'inventory.py'`, `'app/*.py'`. The glob is matched against the path as shown and against the file name.

### `--json`

One JSON document of kind `tree`. Schema: [/schemas/tree.json](/schemas/tree.json).
