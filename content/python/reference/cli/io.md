---
title: ormaos io
description: Shows the database, file, subprocess and HTTP events of a recording or a call, grouped by what was done and by the line of your code that caused it.
---

{% cli verb="io" /%}

{% output example="order-sync" cmd="ormaos io r1:e1" /%}

The I/O is grouped by what was done and by the line of your code that caused it, with a count. A statement, a path or a URL is text of your program, so it is between quotes when it is more than one plain word. The last lines say how the I/O splits among the calls directly below.

| Kind | Recorded | Never recorded |
|---|---|---|
| `sqlite` | the connection (the path of the database), each statement with every literal replaced by `?`, the table | parameters, literals, rows, the key of `PRAGMA key`, `rekey`, `hexkey`, `hexrekey` and of `ATTACH ... KEY`, also when it is written as a bare word |
| `file` | `open` with the path and the mode; `read` and `write` when Python code calls them on the file | contents, sizes |
| `subprocess` | a program started with `subprocess` or `os.exec*`/`os.posix_spawn`: its name and how many arguments; `os.system` as `system shell`, `os.fork` as `fork` | arguments, environment, output, the shell command |
| `http` | method, scheme, host, port, path, status and duration, for `http.client` (so also `urllib`, `requests`, `urllib3`) and `httpx` | query string, user and password of the URL, `;parameters`, fragment, headers, bodies |

## Arguments

### `address`

A recording, a call (its I/O and the I/O of the calls below it), an exception (the call that handled it), or one I/O event:

{% output example="order-sync" cmd="ormaos io r1:i3" /%}

### `--kind KIND`

Only `sqlite`, `file`, `subprocess` or `http`.

{% output example="order-sync" cmd="ormaos io r1 --kind file" /%}

### `--limit N`

At most N groups. Default 20.

### `--offset N`

Skips the first N groups.

### `--json`

Kinds `io` and `io_event`. Schemas: [/schemas/io.json](/schemas/io.json), [/schemas/io_event.json](/schemas/io_event.json).
