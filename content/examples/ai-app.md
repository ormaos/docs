---
title: ai-app
description: An app that sends support tickets to a model API over HTTP for one-sentence summaries, against a local stand-in, and its recording.
---

An app that sends each support ticket of `tickets.json` to a model API and keeps a one-sentence summary of it in `summaries.json`. The model API is `model_server.py`, a stand-in that runs on `127.0.0.1` on a free port and is started by the app, so nothing leaves the machine and no key is needed. It has two models, `small-1` and `large-1`, behind `POST /v1/models/<model>/generate`. Standard library only.

- Source: [`ormaos-examples/use-cases/ai-app`](https://github.com/ormaos/ormaos-examples/tree/25260df5cde8378f98db6735c25a3af53de398cc/use-cases/ai-app)
- Guide: [LLM app](/python/guides/llm-app/)

## Run it

```bash
python app.py
```

{% output example="ai-app" cmd="python app.py" /%}

## Recorded

```bash
ormaos run -- python app.py
```

{% output example="ai-app" cmd="ormaos run -- python app.py" n="1" /%}

{% output example="ai-app" cmd="ormaos show" /%}
