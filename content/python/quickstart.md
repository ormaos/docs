---
title: Quickstart
description: Record a small job with ormaos run, follow the next line of each answer, change the code and compare the two recordings with ormaos diff.
---

[`order-sync`](/examples/order-sync/) is a job that applies orders to an inventory in SQLite. It prints `sync finished: OK`. Every output on this page was printed by the real command line, on Python 3.14.

## Get the job

```bash
git clone https://github.com/ormaos/ormaos-examples
cd ormaos-examples/order-sync
python3 -m venv .venv && .venv/bin/pip install git+https://github.com/ormaos/ormaos-python
source .venv/bin/activate
```

If your `python3` is older than 3.12, use [uv](https://docs.astral.sh/uv/) for the third line; it downloads that Python: `uv venv -p 3.13 .venv && uv pip install --python .venv/bin/python git+https://github.com/ormaos/ormaos-python`

`./reset.sh` puts the data back as it was, so that every run starts from the same inventory.

## Record a run

```bash
./reset.sh
ormaos run -- python job.py
```

{% output example="order-sync" cmd="ormaos run -- python job.py" n="1" /%}

The first line is the job's own output, unchanged. The others are the summary, on stderr, at most five lines, each starting with `ormaos:`. Durations change from run to run; on this site they are written `…`.

The recording is the folder `.ormaos/r1`. `r1:e1` is an address: the first exception of recording `r1`. The last line gives the next commands.

## Follow the next line

The first suggested command:

{% output example="order-sync" cmd="ormaos exceptions r1:e1" /%}

`swallowed` means the exception entered an `except` and was not raised again. The handler at `job.py:57` is the call `r1:c130`. The exception message is not recorded: only its shape, `args: tuple[1 str]`.

The handler also logged each skipped order, and the level of the logger dropped all six records:

{% output example="order-sync" cmd="ormaos logs r1:e1" /%}

What the handler's call did, one level down:

{% output example="order-sync" cmd="ormaos tree r1:c130 --depth 1 --limit 4" /%}

And the I/O of that call and the calls below it, grouped by statement and by line of code:

{% output example="order-sync" cmd="ormaos io r1:e1" /%}

## Record lines, inside one function

`--path` records, in a scope you name, every line that ran. This is `r2`:

```bash
./reset.sh
ormaos run --path job.py:sync_orders -- python job.py
ormaos path r2:e1 --limit 12
```

{% output example="order-sync" cmd="ormaos path r2:e1 --limit 12" /%}

## Change the code, record again, compare

Change `parse.py` as in the README of ormaos-python, so that the SKU is cleaned when a row is read, then record the job again. This is `r3`:

```bash
sed -i 's/sku=row\["sku"\],/sku=row["sku"].strip().upper(),/' parse.py
./reset.sh
ormaos run -- python job.py
ormaos diff r1 r3
```

{% output example="order-sync" cmd="ormaos diff r1 r3" /%}

This output was made in a copy of `order-sync` that is not a git repository, so it has no `code:` line, and the last line says that the versions of the code were not compared. In your clone of ormaos-examples, `diff` also prints `code:`, with the commit you cloned and the change in `parse.py`.

`diff` matches calls, exceptions, I/O and logging records by place in the code and by order, never by address. It says what each recording has, with the counts; it does not say which one is right.

## What you have now

{% output example="order-sync" cmd="ormaos list" n="2" /%}

## Next

- [The verification loop](/python/agents/), the same steps for a coding agent.
- [What a recording is](/python/concepts/recording/).
- A guide for your kind of program: [web backend](/python/guides/web-backend/), [data pipeline](/python/guides/data-pipeline/), [notebook](/python/guides/notebook/), [ML training](/python/guides/ml-training/), [LLM app](/python/guides/llm-app/).
