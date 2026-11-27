---
title: Not collected
description: Every recording lists what it could not record, with the reason, so that a missing event is never read as an event that did not happen.
---

A count in a recording is a count of what was recorded. Every recording also says what it could not record and why, in `not_collected`. The summary shows the first note; `ormaos show` shows all of this run's notes; `ormaos show --full` also lists every kind of thing that is never recorded, with the reason.

{% output example="order-sync" cmd="ormaos run -- python job.py" n="1" /%}

Here the job opened `data/orders.csv` and no `read` call by Python code was seen: the file was iterated, which happens inside C code. So the recording does not say how the file was read, and says so.

## Notes from the example programs

A web backend: directory operations, I/O that no line of your code was waiting for, and log records asked for by a library thread:

{% output example="web-backend" cmd="ormaos show" /%}

A notebook: the environment a block changes, and why calls are not linked to a cell number:

{% output example="notebook" cmd="ormaos show r1" /%}

A choice of capabilities:

{% output example="order-sync" cmd="ormaos show r5" /%}

## What can be missing

Each is said in `not_collected` when it happens, unless noted.

- A Python that the command starts without `ormaos` installed, without its site packages (`-S`), or without `ORMAOS_DIR` in its environment.
- The last events of a process that is killed: at most 256 records, or what arrived in its last 0.2 seconds.
- Calls and exceptions at the recursion limit.
- Reads and writes inside C code: a file that is iterated (`for line in f`, `csv.reader(f)`) or written by `print(..., file=f)`.
- Sockets, directory and file-system operations (`os.listdir`, `os.mkdir`, `os.remove`, ...), `os.read`/`os.write`: each line of your code that does one is listed, with a count.
- I/O that no line of your code is waiting for: counted in one line.
- What comes after a [limit](/python/reference/limits/).
- A logging record made without the functions of a logger (not listed); other databases, and anything a C library does by itself (not listed).

## The kinds never recorded

`ormaos show --full` ends with every kind of thing that is never recorded, each with its reason:

{% output example="order-sync" cmd="ormaos show r1 --full" /%}

{% note %}
Before an agent says that something did not happen, it reads `not collected`. "No I/O at that line" is a fact only if the recording could see that kind of I/O there.
{% /note %}
