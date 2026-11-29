---
title: Scheduled job
description: Record a job that runs on a schedule and read what it caught and skipped, what it wrote, and what it logged that the level never let out.
---

A job that runs at night prints `OK` and exits with `0`. Ormaos records what happened inside: which items went through each step, which exceptions were caught and skipped, what the job wrote and where, and which log records the level dropped. The example is [order-sync](/examples/order-sync/), the job of the [Quickstart](/python/quickstart/).

## Record it where it runs

Put `ormaos run --` in front of the command the scheduler runs. The exit code is the job's own, so the scheduler sees the same result.

```bash
ormaos run -- python job.py
```

{% output example="order-sync" cmd="ormaos run -- python job.py" n="1" /%}

## It printed OK: what was caught and skipped?

{% output example="order-sync" cmd="ormaos exceptions r1" /%}

## How many items went through each step?

{% output example="order-sync" cmd="ormaos tree r1 --function check_order --limit 5" /%}

36 orders were checked, and 6 checks raised. The calls of `sync_orders`, the step that calls it:

{% output example="order-sync" cmd="ormaos tree r1:c130 --depth 1 --limit 4" /%}

## What did it write, and where?

{% output example="order-sync" cmd="ormaos io r1:e1" /%}

{% output example="order-sync" cmd="ormaos io r1 --kind file" /%}

## What did it log that the level never let out?

{% output example="order-sync" cmd="ormaos logs r1" /%}

The level of the job's logger dropped all eight records, `INFO` and `WARNING`: no handler saw them. Ormaos records them where your code asked for them, with the template and how many arguments, never the arguments.

## The next night

Recordings are numbered; `ormaos list` shows them, newest first, and `ormaos diff` compares two nights by place in the code. Here `r3` is a night after a change in `parse.py` that cleans the SKU when a row is read (see the [Quickstart](/python/quickstart/)):

{% output example="order-sync" cmd="ormaos diff r1 r3" /%}

The recordings were made in a copy of `order-sync` that is not a git repository, so the answer has no `code:` line and its last line says that the versions of the code were not compared. In a clone of ormaos-examples, `code:` names the commit and the change in `parse.py`.

## Notes for jobs

- `.ormaos/` grows with every run; Ormaos deletes nothing. `ormaos status` says how much space it uses.
- A job killed by the scheduler leaves an `incomplete` recording that can still be read; `ormaos show` says which signal ended it. A signal from outside the program, such as the scheduler's, is said as one the program was not seen sending: Ormaos knows who sent a signal only when the program sent it through `multiprocessing`, `subprocess` or `os.kill`.
- The version of the code is recorded when the job runs inside a git repository.
