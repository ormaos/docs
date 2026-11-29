---
title: ml-training
description: A small PyTorch model trained on CPU to predict delivery minutes, and its recording.
---

A PyTorch model, trained on CPU, that predicts the minutes a delivery takes from four features: distance, number of parcels, hour of the day and a weekend flag. The data is made by the script, the same every time. Each batch of 8 rows is standardized, the model takes one Adam step per batch, and a batch whose loss is not a finite number is left out. The weights are saved to `model.pt`. The loss can differ in the last digits from one build of torch to another.

- Source: [`ormaos-examples/use-cases/ml-training`](https://github.com/ormaos/ormaos-examples/tree/748761463c461d34e20037c7586b46092cefbd32/use-cases/ml-training)
- Guide: [ML training](/python/guides/ml-training/)

## Run it

```bash
python train.py
```

{% output example="ml-training" cmd="python train.py" /%}

## Recorded

```bash
ormaos run -- python train.py
```

{% output example="ml-training" cmd="ormaos run -- python train.py"  /%}

{% output example="ml-training" cmd="ormaos show" /%}
