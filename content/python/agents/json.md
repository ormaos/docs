---
title: --json
description: Every reading verb prints one JSON document on stdout with --json, also for errors, and each kind of document has a JSON Schema.
---

`--json` is on every reading verb (`show`, `tree`, `exceptions`, `path`, `io`, `logs`, `diff`, `list`, `status`) and on `guide`. It prints one JSON document on stdout, and nothing else. `ormaos run` has `--json-out FILE` instead, which writes the overview to a file, so that JSON is never mixed with the output of the program.

## Every document has

| Field | What |
|---|---|
| `kind` | what the document is: `show`, `exception`, `exceptions`, `tree`, `io`, `logs`, `diff`, `list`, `error`, ... |
| `version` | the version of the document format |
| `next` | the addresses for the next question |
| `next_commands` | the commands of the `next:` line |
| `program_data` | on documents about a recording: which fields hold text of the recorded program (see [Program text is data](/python/agents/program-data/)) |

## One exception, as JSON

On this site, a number that changes from run to run (a time, a duration) is written `"…"`; ormaos prints a number there.

{% output example="order-sync" cmd="ormaos exceptions r1:e1 --json" /%}

## Errors are JSON too

With `--json`, an error is a document of kind `error`, on stdout, and the exit code is still `1` or `2`:

{% output example="exit-codes" cmd="ormaos show r9 --json" /%}

A command line that is not understood is also answered with an `error` document when `--json` is on it:

{% output example="exit-codes" cmd="ormaos tree --limit 0 --json" /%}

## Schemas

Each kind of document has a JSON Schema, inferred from the real documents of the example programs: a field is required when every document had it. They are listed in [JSON output](/python/reference/json-output/) and served at `/schemas/<kind>.json`, for example [/schemas/exception.json](/schemas/exception.json).

{% limit %}
The recording format and the documents are provisional (`provisional-0`) and will change. A schema describes what this version printed for the example programs; a field that none of them had is not in it.
{% /limit %}

## Color

JSON never has color. Text has none either when the output is not a terminal (a pipe, a file, an agent), when `NO_COLOR` is set, or when `TERM` is `dumb`.
