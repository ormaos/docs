---
title: Reading order
description: Which ormaos verb to ask first, which next, and when to stop reading a recording.
---

A recording can hold hundreds of thousands of calls. Every answer is bounded and names the next commands, so the order below reads the smallest useful part first.

## 1. The guide

`ormaos guide` is written for a coding agent and is read in one call. It ends with what this Python can record.

{% output example="order-sync" cmd="ormaos guide" /%}

## 2. The summary, then `show`

The summary of `ormaos run` is at most five lines. `ormaos show` is the overview: the counts, the swallowed and uncaught exceptions, the I/O repeated by line of code, the logs by level, where NaN or inf was seen, and what was not collected.

{% output example="order-sync" cmd="ormaos show" /%}

`ormaos show r1 --full` adds the header, every process and every `not_collected` note in full.

## 3. Exceptions, swallowed first

`ormaos exceptions r1` lists the exceptions of the recording, swallowed first; `ormaos exceptions r1:e1` tells one: where it was raised, the calls it left, where it was handled.

{% output example="order-sync" cmd="ormaos exceptions r1" /%}

## 4. The calls around the place

`ormaos tree` on the handler call, one or two levels deep. An exception address given to `tree`, `io`, `logs` or `path` means the call that handled it.

{% output example="order-sync" cmd="ormaos tree r1:c130 --depth 1 --limit 4" /%}

To find every call of one function: `ormaos tree r1 --function check_order`.

## 5. I/O and logs of that call

{% output example="order-sync" cmd="ormaos io r1:e1" /%}

{% output example="order-sync" cmd="ormaos logs r1:e1" /%}

## 6. Lines, only when the calls are not enough

Lines are recorded only inside a scope given when recording, so this needs a second run:

```bash
ormaos run --path job.py:sync_orders -- python job.py
ormaos path r2:e1 --limit 12
```

{% output example="order-sync" cmd="ormaos path r2:e1 --limit 12" /%}

## 7. After the change: `diff`

`ormaos diff r1 r2`. See [the verification loop](/python/agents/).

## When to stop

The question is answered when the answer names the place in the code and the count. Before saying that something did not happen, read `not collected` in `ormaos show`: an I/O that Ormaos could not see is listed there, not counted as zero.
