---
title: LLM app
description: Record an app that calls a model API over HTTP and read how many requests it made, which ones failed and were retried, and which model answered.
---

An app that calls a model makes HTTP requests and handles their errors. Ormaos records each request (method, host, port, path, status, duration) with the line of your code that made it, and every exception your code caught. Prompts and answers are values: recorded only with `--values`. The example is [ai-app](/examples/ai-app/): ticket summaries from a local stand-in of a model API with two models, `small-1` and `large-1`.

## Record the app

```bash
ormaos run -- python app.py
```

{% output example="ai-app" cmd="ormaos run -- python app.py" /%}

## How many requests went to the model API?

{% output example="ai-app" cmd="ormaos io r1 --kind http" /%}

Eleven requests for eight tickets: three to `small-1` answered `503`, and three went to `large-1`. One of the `503`s:

{% output example="ai-app" cmd="ormaos io r1:i5" /%}

## Was a call retried after a caught error?

{% output example="ai-app" cmd="ormaos exceptions r1:e1" /%}

The `HTTPError` was raised inside `urllib`, first seen at `app.py:20` in `ask`, and handled at `app.py:28` in `summarize`, which then called `ask` again:

{% output example="ai-app" cmd="ormaos tree r1:c19" /%}

The first `ask` asked `model: str[7]` and raised; the second returned `str[55]`. The prompt is `str[665]`: its length, not its text.

## With values

To see which model each call asked for and what came back, record with `--values`. Use it on test data: the recording then holds data of the program.

```bash
ormaos run --values -- python app.py
```

{% output example="ai-app" cmd="ormaos tree r2:c19" /%}

Values are cut at 200 characters, and what looks like a secret is written `***`. Prompts longer than the limit are shown cut, with their full length. See [Shapes, not values](/python/concepts/shapes-and-values/).

## Notes for LLM apps

- HTTP is seen for `http.client` (so also `urllib`, `requests`, `urllib3`) and `httpx`. A client that uses its own sockets, or gRPC, is not seen; sockets are listed in `not collected`.
- Headers and bodies are never recorded, not even with `--values`; neither is the query string of a URL. An API key in a header stays out of the recording.
- Which tool functions an agent ran, and in what order: `ormaos tree r1`, or `ormaos tree r1 --function <name>`.
