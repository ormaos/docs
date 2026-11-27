---
title: JSON output
description: The JSON documents that ormaos prints with --json, one JSON Schema per kind, inferred from the real documents of the example programs.
---

Every reading verb and `guide` print one JSON document on stdout with `--json`, also for errors. `ormaos run --json-out FILE` writes the overview to a file. Every document has `kind`, `version`, `next` and `next_commands`; every document about a recording has `program_data`. See [--json for agents](/python/agents/json/).

The schemas below are inferred from every `--json` document that [`scripts/generate.py`](https://github.com/ormaos/docs/blob/main/scripts/generate.py) printed on the example programs: a field is `always` present when every document of that kind had it. They describe the version these docs pin; the format is provisional.

| Kind | Printed by |
|---|---|
| `show` | `ormaos show`, `ormaos run --json-out` |
| `tree` | `ormaos tree` |
| `exceptions`, `exception` | `ormaos exceptions` (a list, one) |
| `io`, `io_event` | `ormaos io` (groups, one event) |
| `logs`, `log_record` | `ormaos logs` (groups, one record) |
| `paths`, `path` | `ormaos path` (the functions with lines, the steps of one call) |
| `diff` | `ormaos diff` |
| `list` | `ormaos list` |
| `status` | `ormaos status` |
| `guide`, `agents_md` | `ormaos guide`, `ormaos guide --agents-md` |
| `error` | any verb, when it exits with `1` or `2` |

## show

{% schema kind="show" /%}

## tree

{% schema kind="tree" /%}

## exceptions

{% schema kind="exceptions" /%}

## exception

{% schema kind="exception" /%}

## io

{% schema kind="io" /%}

## io_event

{% schema kind="io_event" /%}

## logs

{% schema kind="logs" /%}

## log_record

{% schema kind="log_record" /%}

## paths

{% schema kind="paths" /%}

## path

{% schema kind="path" /%}

## diff

{% schema kind="diff" /%}

## list

{% schema kind="list" /%}

{% output example="order-sync" cmd="ormaos list --json" /%}

## status

{% schema kind="status" /%}

## guide

{% schema kind="guide" /%}

## agents_md

{% schema kind="agents_md" /%}

## error

{% schema kind="error" /%}
