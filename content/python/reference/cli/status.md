---
title: ormaos status
description: Shows what ormaos can do in this Python and what is in .ormaos/ now, with the limits of a recording and the space it uses.
---

{% cli verb="status" /%}

{% output example="order-sync" cmd="ormaos status" /%}

It says the version, whether this Python can record, whether the recorder starts by itself in the Python processes of `ormaos run`, whether the command itself runs inside a recording, the limits of a recording (per process, with the variable that changes each), the space `.ormaos/` uses and its largest recording, how many recordings there are, the last one, the ones in progress, the ones left incomplete and the ones that cannot be read, each with the reason (`unreadable` in `--json`, as in [`ormaos list`](/python/reference/cli/list/)). Ormaos sets no limit on the size of `.ormaos/` and deletes nothing from it.

## Arguments

### `--json`

Kind `status`. Schema: [/schemas/status.json](/schemas/status.json).
