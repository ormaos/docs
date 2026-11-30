---
title: rl-env
description: A grid world in pure Python and a loop of 20 episodes with a seeded policy, and its recording.
---

A reinforcement-learning environment in pure Python, and a loop that runs episodes of it. `env.py` has `GridEnv`, a 6 by 6 grid with walls: a courier starts at the depot `(0, 0)` and walks to a customer at `(5, 5)`. `reset()` gives the first observation; `step(action)` gives `(observation, reward, done)`. The reward is 10 at the customer, and otherwise a cost of 0.1 for every cell still to walk. An episode ends at the customer or after 30 steps. `run.py` runs 20 episodes with a seeded policy that walks towards the customer and sometimes explores.

- Source: [`ormaos-examples/use-cases/rl-env`](https://github.com/ormaos/ormaos-examples/tree/ecaccccae3d1196216f7c39a89c1bc0d93be9216/use-cases/rl-env)
- Guide: [RL environment](/python/guides/rl-environment/)

## Run it

```bash
python run.py
```

{% output example="rl-env" cmd="python run.py" /%}

## Recorded

```bash
ormaos run -- python run.py
```

{% output example="rl-env" cmd="ormaos run -- python run.py"  /%}

{% output example="rl-env" cmd="ormaos show" /%}
