---
title: web-backend
description: A FastAPI service over SQLite with one route, called once through its test client, and its recording.
---

A small FastAPI service over a SQLite database of customers, products and orders, with one route: `GET /customers/{customer_id}/orders`, the customer's orders each with its total (`?names=1` adds the product names). A gold customer gets 10 percent off, a silver one 5. `main.py` builds `orders.db` and asks for the orders of customer 3 through `fastapi.testclient`. Files: `store.py` (schema, seed data, `connect()`), `app.py` (the app and its route), `main.py` (one request).

- Source: [`ormaos-examples/use-cases/web-backend`](https://github.com/ormaos/ormaos-examples/tree/ecaccccae3d1196216f7c39a89c1bc0d93be9216/use-cases/web-backend)
- Guide: [Web backend](/python/guides/web-backend/)

## Run it

```bash
python main.py
```

{% output example="web-backend" cmd="python main.py" /%}

## Recorded

```bash
ormaos run -- python main.py
```

{% output example="web-backend" cmd="ormaos run -- python main.py"  /%}

{% output example="web-backend" cmd="ormaos show" /%}
