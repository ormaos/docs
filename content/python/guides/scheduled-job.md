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

36 orders were checked, and 6 checks raised. The calls of the step after it:

{% output example="order-sync" cmd="ormaos tree r1:c130 --depth 1 --limit 4" /%}

## What did it write, and where?

{% output example="order-sync" cmd="ormaos io r1:e1" /%}

{% output example="order-sync" cmd="ormaos io r1 --kind file" /%}

## What did it log that the level never let out?

{% output example="order-sync" cmd="ormaos logs r1" /%}

The level of the job's logger dropped all eight records, `INFO` and `WARNING`: no handler saw them. Ormaos records them where your code asked for them, with the template and how many arguments, never the arguments.

## The next night

Recordings are numbered; `ormaos list` shows them, newest first, and `ormaos diff` compares two nights by place in the code:

{% output example="order-sync" cmd="ormaos diff r1 r3" /%}

## Notes for jobs

- `.ormaos/` grows with every run; Ormaos deletes nothing. `ormaos status` says how much space it uses.
- A job killed by the scheduler leaves an `incomplete` recording that can still be read; `ormaos show` says which signal ended it and who sent it.
- The version of the code is recorded when the job runs inside a git repository.
