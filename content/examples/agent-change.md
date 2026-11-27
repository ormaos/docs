---
title: agent-change
description: A billing tool in a git repository and a change a coding agent made to it, recorded before and after.
---

A small billing tool. Every day it reads the orders (`orders.json`) and the returned goods (`returns.json`) and writes `invoices.csv` (one row per order, with its total) and `refunds.csv` (one row per return, with the amount to give back). `tiers.json` has the loyalty tier of each customer. All amounts are in cents. `billing.py` has the prices; `run.py` reads and writes the files. `change.patch` is a change a coding agent made to it.

- Source: [`ormaos-examples/use-cases/agent-change`](https://github.com/ormaos/ormaos-examples/tree/25260df5cde8378f98db6735c25a3af53de398cc/use-cases/agent-change)
- Guide: [Agent checking a change](/python/guides/agent-change/)

## Run it

```bash
python run.py
```

{% output example="agent-change" cmd="python run.py" /%}

## Recorded

```bash
ormaos run -- python run.py
```

{% output example="agent-change" cmd="ormaos run -- python run.py" n="1" /%}

{% output example="agent-change" cmd="ormaos show" /%}

## After the change

```bash
git apply change.patch
ormaos run -- python run.py
ormaos diff r1 r2
```

{% output example="agent-change" cmd="ormaos diff r1 r2" /%}

On this site the folder is made a git repository with one commit before the first recording, so that the recordings say which code ran.
