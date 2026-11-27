---
title: Web backend
description: Record one request to a FastAPI service over SQLite, and read which queries it made, from which lines, and what its handlers caught.
---

Record one request, not a server that waits for requests: a test, a script that calls the app through its test client, or one client call. The example is [web-backend](/examples/web-backend/): a FastAPI service over SQLite with one route, asked for the orders of customer 3 through `fastapi.testclient`.

## Record a request

```bash
ormaos run -- python main.py
```

{% output example="web-backend" cmd="ormaos run -- python main.py" /%}

The warning comes from the program (Starlette, through FastAPI's test client), before the summary. Then the summary: one Python process, one swallowed `KeyError`, and the first of three `not collected` notes.

## Which queries did this request make, from which lines?

The route's call is `r1:c10`, `list_orders`, in thread 2 (the test client runs the app in a thread of its own):

{% output example="web-backend" cmd="ormaos io r1:c10" /%}

Each statement is grouped with the line of your code that ran it. The last line splits the I/O among the calls directly below `list_orders`: twelve `order_total` calls made 36 of the 38 queries.

The request itself is an HTTP event, made through `httpx`:

{% output example="web-backend" cmd="ormaos io r1 --kind http" /%}

## What did the view call, in order?

{% output example="web-backend" cmd="ormaos tree r1:c10 --depth 1" /%}

## Did a handler catch an exception and answer anyway?

{% output example="web-backend" cmd="ormaos exceptions r1:e1" /%}

`discount_for` raised a `KeyError` at line 29, caught it at line 30 and returned an `int`. The message (the key) is a value and is not recorded; `args: tuple[1 str]` says the key was one string. To see the lines around it, record again with `--path app.py:discount_for` and read `ormaos path r2:e1`.

## What was logged?

{% output example="web-backend" cmd="ormaos logs r1:l1" /%}

`httpx` logged the request at `INFO`, and the level of its logger dropped the record. The template is recorded; its five arguments are not.

## Notes for web backends

- A server that starts worker processes (uvicorn, gunicorn) is not in the compatibility matrix yet. Record a request through a test or the test client.
- Sockets are not recorded; HTTP made through `http.client`, `urllib`, `requests`, `urllib3` and `httpx` is.
- To compare a request before and after a change: record both, then `ormaos diff r1 r2`. Queries are matched by statement and line.
