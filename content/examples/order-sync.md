---
title: order-sync
description: A job that applies orders to an inventory in SQLite and prints sync finished OK, the demo of the ormaos-python README.
---

A job that reads orders from a CSV file, checks each one, and applies it to an inventory in SQLite. It prints `sync finished: OK`. It is the demo of the README of ormaos-python, and the program of the [Quickstart](/python/quickstart/).

- Source: [`ormaos-examples/order-sync`](https://github.com/ormaos/ormaos-examples/tree/ecaccccae3d1196216f7c39a89c1bc0d93be9216/order-sync)
- Guide: [Scheduled job](/python/guides/scheduled-job/)

## Run it

`./reset.sh` puts the data back as it was, so that every run starts from the same inventory.

```bash
./reset.sh
python job.py
```

{% output example="order-sync" cmd="python job.py" /%}

## Recorded

```bash
./reset.sh
ormaos run -- python job.py
```

{% output example="order-sync" cmd="ormaos run -- python job.py" n="1" /%}

{% output example="order-sync" cmd="ormaos show" /%}

## The recordings on this site

| Recording | Command | What changed |
|---|---|---|
| `r1` | `ormaos run -- python job.py` | nothing: the job as it is |
| `r2` | `ormaos run --path job.py:sync_orders -- python job.py` | lines recorded inside `sync_orders` |
| `r3` | `ormaos run -- python job.py` | `parse.py` cleans the SKU when a row is read (`sku=row["sku"].strip().upper(),`) |
| `r4` | `ormaos run --values -- python job.py` | `parse.py` as it was; values recorded |
| `r5` | `ormaos run --only context,exceptions,io --json-out overview.json -- python job.py` | only context, exceptions and I/O |

`./reset.sh` runs before each of them.

{% output example="order-sync" cmd="ormaos diff r1 r3" /%}

The recordings were made in a copy of `order-sync` that is not a git repository, so the answer has no `code:` line and its last line says that the versions of the code were not compared. In a clone of ormaos-examples, `code:` names the commit and the change in `parse.py`.
