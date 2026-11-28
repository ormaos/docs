---
title: Benchmarks
description: The agent benchmark of ormaos-examples, in which an agent answers questions about an execution with nothing, with a raw trace, or with an ormaos recording.
---

The benchmark `agent-bench/knows2` of ormaos-examples asks: does an agent know what happened in an execution, with nothing but the folder it left, with a raw trace of it, with an Ormaos recording of it, or with an Ormaos recording that also has values? The numbers below are from its README at the pinned commit. The full report, with its limits, is in the repository, and the benchmarks page of ormaos.com is at [ormaos.com/benchmarks](https://ormaos.com/benchmarks/).

## The run

{% measured source="../ormaos-examples/agent-bench/knows2/README.md" %}The run of 2026-11-28, in the controlled environment of{% /measured %} `agent-bench/harness` (container, network limited to the model host): a new container per run, on a network whose only way out is a proxy that allows the model's host. {% measured source="../ormaos-examples/agent-bench/knows2/README.md" %}N = 108 runs (9 tasks x 4 arms x 3 runs), Claude Code 2.1.322, model claude-opus-5-5{% /measured %}. Each situation, run 1 of each arm, and the earlier run of 2026-11-27, kept apart from this one, are on the [knows2 page of ormaos.com](https://ormaos.com/benchmarks/knows2/).

| Arm | Added to the folder | Mean score ({% measured source="../ormaos-examples/agent-bench/knows2/README.md" %}95% bootstrap interval{% /measured %}) | Right, null, wrong |
|---|---|---|---|
| `none` | nothing | {% measured source="../ormaos-examples/agent-bench/knows2/README.md" %}none 0.68 (0.54 to 0.82){% /measured %} | {% measured source="../ormaos-examples/agent-bench/knows2/README.md" %}none 147, 66, 0{% /measured %} |
| `raw` | a VizTracer trace, default settings | {% measured source="../ormaos-examples/agent-bench/knows2/README.md" %}raw 0.87 (0.79 to 0.95){% /measured %} | {% measured source="../ormaos-examples/agent-bench/knows2/README.md" %}raw 186, 27, 0{% /measured %} |
| `ormaos` | the recording of `ormaos run`, default settings | {% measured source="../ormaos-examples/agent-bench/knows2/README.md" %}ormaos 0.95 (0.90 to 0.99){% /measured %} | {% measured source="../ormaos-examples/agent-bench/knows2/README.md" %}ormaos 202, 10, 1{% /measured %} |
| `ormaos-values` | the recording of `ormaos run --values` | {% measured source="../ormaos-examples/agent-bench/knows2/README.md" %}ormaos-values 0.95 (0.90 to 0.99){% /measured %} | {% measured source="../ormaos-examples/agent-bench/knows2/README.md" %}ormaos-values 202, 11, 0{% /measured %} |

The right, null and wrong counts are of the {% measured source="../ormaos-examples/agent-bench/knows2/README.md" %}213 answers of each arm{% /measured %}. The score of a run is the share of the task's kept questions that are right.

## How it was made

- **The tasks**: the executions of the seven [use-case programs](/examples/) and of the jobs `order-sync` and `freight-quote`.
- **The questions**: for each task, a model wrote factual questions about what happened inside the execution, from a folder with only the source files, the README and what the execution printed. Nothing in that folder or in its prompt named Ormaos or said that the execution was recorded. No question was edited.
- **The answers**: from one more execution of the same program under `sys.settrace`, independent of the arms. The oracle never reads an Ormaos recording or a VizTracer trace. A question is dropped only when the oracle cannot give one unambiguous answer to it.
- **The arms**: the same task text; three arms add one thing to the folder and one sentence to the text. The `ormaos` arms are told to run `.venv/bin/ormaos guide` first.

## Its limits

The README lists them; among them:

- The questions were written by a model from the source, the README and the printed output, one writer per task, one attempt. The programs and executions were written by the makers of Ormaos.
- The agents and the question writer are the same model.
- The oracle and the rule of each question were written by the makers of Ormaos, after reading the questions and before any agent ran.
- One model, one prompt per arm, one tracer with its default settings.

Read the [README of knows2](https://github.com/ormaos/ormaos-examples/blob/71805f2fcb9843ff6d703bf66f6734270ea2ddbe/agent-bench/knows2/README.md) for the full method, the dropped question, the grading rules and every limit.
