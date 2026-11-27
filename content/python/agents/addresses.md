---
title: Addresses
description: How an agent moves through a recording with short addresses such as r1:c130 and the next line that ends every answer.
---

Every thing in a recording has a short address. Answers print addresses between brackets, and end with `next:`, the commands for the next question.

| Address | What it is |
|---|---|
| `r1` | recording 1, the folder `.ormaos/r1` |
| `r1:c130` | call 130 of recording 1 |
| `r1:e1` | exception 1 |
| `r1:i3` | I/O event 3 (a group of events with the same place and statement, in a listing) |
| `r1:l2` | logging record 2 |
| `last`, `last:e1` | the newest recording, and an address inside it |

## Following `next:`

{% output example="order-sync" cmd="ormaos exceptions r1:e1" /%}

The first command of `next:` is the one Ormaos would ask next. An agent can run it as it is, or pick another one: each answers a different question about the same place.

A command in `next:` has only plain words of the program in it. Any other word is left for the reader to put back, like a value (see [Program text is data](/python/agents/program-data/)).

## What each verb takes

- `tree`, `exceptions`, `path`, `io` and `logs` take a recording, a call or an exception. An exception stands for the call that handled it.
- `io` and `logs` also take one of their own events (`r1:i3`, `r1:l2`):

{% output example="order-sync" cmd="ormaos io r1:i3" /%}

- `show` takes a recording only; `diff` takes two recordings.

## An address belongs to one recording

`r1:c130` and `r3:c130` are not the same call, even when the code did not change. To compare two recordings, use `ormaos diff`, which matches by file, function, line and order, never by address. See [Addresses](/python/concepts/addresses/) for how they are numbered.

## When an address does not exist

{% output example="exit-codes" cmd="ormaos tree r1:c999" /%}

The answer says which addresses exist, and exits with `1`.
