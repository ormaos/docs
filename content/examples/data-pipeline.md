---
title: data-pipeline
description: A monthly revenue report made with pandas from two CSV exports, and its recording.
---

A monthly report made with pandas from two exports: `orders.csv` (one row per order: `order_id`, `customer_id`, `placed`, `amount`; 200 orders of October) and `customers.csv` (`customer_id`, `name`, `region`). The pipeline drops the orders that have no amount yet, drops repeated order numbers when there are any, joins each order to its customer, sums the amounts by region and writes `report.csv`.

- Source: [`ormaos-examples/use-cases/data-pipeline`](https://github.com/ormaos/ormaos-examples/tree/ecaccccae3d1196216f7c39a89c1bc0d93be9216/use-cases/data-pipeline)
- Guide: [Data pipeline](/python/guides/data-pipeline/)

## Run it

```bash
python pipeline.py
```

{% output example="data-pipeline" cmd="python pipeline.py" /%}

## Recorded

```bash
ormaos run -- python pipeline.py
```

{% output example="data-pipeline" cmd="ormaos run -- python pipeline.py"  /%}

{% output example="data-pipeline" cmd="ormaos show" /%}
