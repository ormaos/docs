---
title: ormaos show
description: Shows the overview of a recording, with the counts, the swallowed and uncaught exceptions, the repeated I/O and where to look next.
---

{% cli verb="show" /%}

{% output example="order-sync" cmd="ormaos show" /%}

The overview has, in order: the first line (state, exit code, duration, processes and counts), the command by name and shape, the version of the code (`code:`), the swallowed and uncaught exceptions grouped by type and place, the I/O repeated by line of code (largest groups first), the logs by level, where an array or tensor had NaN or inf, and the `not collected` notes. It is read line by line and keeps no call in memory.

## Arguments

### `address`

A recording: `r3`, or `last` (the default). An address inside a recording is refused, with the command for its recording.

### `--full`

Also the header, the context of every process, and every `not_collected` note with its reason, in full, including the kinds of things that are never recorded.

{% output example="order-sync" cmd="ormaos show r1 --full" /%}

### `--json`

Prints the overview as one JSON document. Its schema: [/schemas/show.json](/schemas/show.json).
