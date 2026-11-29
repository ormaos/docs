---
title: RL environment
description: Record the episodes of a reinforcement-learning environment and read how many steps each episode took, what step returned, and the lines a step ran.
---

The example is [rl-env](/examples/rl-env/): a grid world in pure Python and a loop of 20 episodes with a seeded policy. An environment makes many small calls, so this guide also uses `--function` and `--path`.

## Record the episodes

```bash
ormaos run -- python run.py
```

{% output example="rl-env" cmd="ormaos run -- python run.py" /%}

## How many calls did each episode make?

{% output example="rl-env" cmd="ormaos tree r1 --function run_episode --limit 5" /%}

`returns: list[0]`, `list[1 float]`, ... is the list of returns as each episode received it. `calls below` counts the calls made directly by each episode, not the calls inside those.

## What happened inside one episode?

{% output example="rl-env" cmd="ormaos tree r1:c6 --depth 1 --limit 6" /%}

## What did `step` return, and how often did it run?

{% output example="rl-env" cmd="ormaos tree r1 --function GridEnv.step --limit 5" /%}

`step` ran 363 times. Its result is `tuple[3]`: observation, reward, done. With `--values`, the result itself is recorded, cut and masked.

## Which lines did `step` run?

Record again with a `--path` scope, then read the lines of one call:

```bash
ormaos run --path env.py:step -- python run.py
ormaos path r2:c9
```

{% output example="rl-env" cmd="ormaos path r2" /%}

{% output example="rl-env" cmd="ormaos path r2:c9 --limit 15" /%}

## Notes for environments

- Lines are recorded only inside the scope; `path` has the lines of `step`, and the calls it makes appear as calls.
- A long training run makes very many calls: record with `--only context,exceptions,io`, or record a few episodes with `with ormaos.record():` around them.
- Random generators are values of your program; `rng: random.Random` is their shape.
