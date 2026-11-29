---
title: ML training
description: Record a PyTorch training loop and read where NaN or inf first appeared, which tensors each step received, and which files were opened.
---

When your program has imported numpy or torch, each call of your code that receives or returns an array or a tensor has one more line per such value: shape, dtype, device, how many NaN, how many inf, the smallest and the largest number. The example is [ml-training](/examples/ml-training/): a small model trained on CPU, where a batch whose loss is not a finite number is left out.

## Record the loop

```bash
ormaos run -- python train.py
```

{% output example="ml-training" cmd="ormaos run -- python train.py" /%}

## Where was NaN or inf first seen, in which tensor?

`ormaos show` counts the arrays and tensors at the calls and names the first call where one had NaN or inf:

{% output example="ml-training" cmd="ormaos show" /%}

{% output example="ml-training" cmd="ormaos tree r1:c56" /%}

`standardize` received a batch with no NaN and returned one with 8 NaN. The program printed `trained 40 steps`; the tensors say what one of those steps was given.

## What did each step receive?

{% output example="ml-training" cmd="ormaos tree r1 --function train_step --limit 3" /%}

{% output example="ml-training" cmd="ormaos tree r1 --function standardize --limit 4" /%}

## Which files were opened?

{% output example="ml-training" cmd="ormaos io r1" /%}

These are source files of torch, opened and read by torch itself, at line 63 of `train.py`, the line of your code that called it.

## A loop with very many calls

The recording keeps at most 200,000 calls per process. For a long training run, record the context, the exceptions and the I/O only:

```bash
ormaos run --only context,exceptions,io -- python train.py
```

{% output example="ml-training" cmd="ormaos show r2" /%}

`ormaos diff` then says what it can compare and what it cannot:

{% output example="ml-training" cmd="ormaos diff r1 r2" /%}

## Notes for ML code

- Health (NaN, inf, smallest, largest) is computed on the CPU only: for a tensor on another device it is not computed, because counting NaN and inf there would make that device do work the program did not ask for, and wait for it. Shape, dtype and device are always there.
- Health is not computed for an array of more than 1,000,000 elements, while `torch.jit` traces, or after the counting has taken 2 seconds in one process. Each is said in `not_collected`.
- The smallest and the largest number are numbers of your data; they are the only ones written.
- Worker processes started with `multiprocessing` (a `DataLoader` with workers, for example) are processes of the same recording; `ormaos show --full` lists each one and how it ended.
