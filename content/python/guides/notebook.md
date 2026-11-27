---
title: Notebook
description: Record the steps of a Jupyter notebook with ormaos.record() in its cells, and read each step as a recording of its own.
---

In a notebook, put the step of a cell inside `with ormaos.record():`. Each block becomes a recording in `.ormaos/` next to the notebook, read with the same verbs. The example is [notebook](/examples/notebook/): weekly sales with tax, four cells that record their step, run from top to bottom in a new kernel by `run_notebook.py`.

```python
import ormaos

with ormaos.record():
    rows = load("sales.csv")
```

## Run the notebook

```bash
python run_notebook.py
```

{% output example="notebook" cmd="python run_notebook.py" /%}

The warning is the kernel's own. Nothing is printed by the blocks: `summary=True` would print the short summary of each block when it ends.

## One recording per block

{% output example="notebook" cmd="ormaos list" /%}

## What did each step receive and return?

{% output example="notebook" cmd="ormaos tree r2" /%}

{% output example="notebook" cmd="ormaos tree r3" /%}

{% output example="notebook" cmd="ormaos tree r4" /%}

`drop_key_accounts` received 40 rows and returned 34; `add_tax` received and returned 34; `total` returned a `float`. The rows are dicts, so their shape is `list[34 dict]`; with pandas the tree would show rows, columns and nulls.

## What the first block saw

{% output example="notebook" cmd="ormaos show r1" /%}

The `StopIteration` is the end of the `csv.DictReader` loop, taken by the interpreter:

{% output example="notebook" cmd="ormaos exceptions r1:e1" /%}

## Notes for notebooks

- The kernel gives every cell a temporary file name (`/tmp/ipykernel_…/<number>.py`); calls are recorded under that name, not under the cell's number, and the file is gone when the kernel stops. The recording says so.
- A block sets a few variables in `os.environ` while it runs and puts them back when it ends; every recording of a block says so.
- A block records only what runs inside it, in this process and in the Python processes started inside it. Under `ormaos run`, a block is part of that recording.
- `ormaos.record(values=True)` records values for that block, like `--values`. See [ormaos.record()](/python/reference/record/).
