---
title: Data pipeline
description: Record a pandas pipeline and read how many rows and nulls went in and out of each step, and which files it read and wrote.
---

When your program has imported pandas, each call of your code that receives or returns a DataFrame or a Series has one more line per such value in `ormaos tree`: rows, columns, the dtype of each column and its nulls. The cells are never recorded. The example is [data-pipeline](/examples/data-pipeline/): a monthly report from two CSV exports.

## Record the pipeline

```bash
ormaos run -- python pipeline.py
```

{% output example="data-pipeline" cmd="ormaos run -- python pipeline.py" /%}

## How many rows and nulls went in and out of each step?

{% output example="data-pipeline" cmd="ormaos tree r1 --depth 3" /%}

Read the steps in order: `load_orders` returned 200 rows with 5 nulls in `amount`; `drop_unpriced` returned 195 rows and no nulls; `join_customers` received 195 orders and returned 178 rows. Whether 178 is the number the report should have is for you to decide; the tree says where the count changed.

One step at a time:

{% output example="data-pipeline" cmd="ormaos tree r1:c5" /%}

{% output example="data-pipeline" cmd="ormaos tree r1 --function join_customers" /%}

## Which files did it read and write?

{% output example="data-pipeline" cmd="ormaos io r1 --kind file" /%}

The first three are files under `/sys/fs/cgroup`, opened by library code while `load_orders` read the CSV, at the line of your code that called it; the three opens raised. pandas reads a CSV inside C code, so only the `open` is seen; `ormaos show` says so in `not collected`.

## After a change, where do the frames first differ?

Record before and after, then `ormaos diff r1 r2`. Its `data:` section names, for each function and argument, the first call where the rows, columns, dtypes or nulls are not the same.

## Notes for data code

- Ormaos never imports pandas. It looks at a value only when your program has imported the library, and only at objects of exactly `DataFrame` and `Series` (not a subclass, not a frame inside a list or a dict, not a local variable).
- Nulls are not counted in a frame of more than 1,000,000 cells, or after the counting has taken 2 seconds in one process; the shape and the dtypes are always there. See [Limits](/python/reference/limits/).
- A column label that is text is recorded as a name. In a frame whose labels come from the data (a pivot), those labels are in the recording.
