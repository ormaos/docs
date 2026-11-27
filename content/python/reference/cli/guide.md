---
title: ormaos guide
description: Prints the guide for a coding agent in one call, or the one line to add to the AGENTS.md of a project.
---

{% cli verb="guide" /%}

The guide starts with what Ormaos answers, then how to ask, how to compare two executions, one short part per kind of program with the questions about the execution that each one asks and the verb that answers each, what is never recorded, and it ends with what this Python can record. That last part is made when the guide is asked for.

{% output example="order-sync" cmd="ormaos guide" /%}

## Arguments

### `--agents-md`

Prints one line to add to the `AGENTS.md` of a project, and nothing else.

{% output example="order-sync" cmd="ormaos guide --agents-md" /%}

### `--write [FILE]`

With `--agents-md`: shows the change as a diff, then adds the line to `FILE` (default `AGENTS.md`). A file that already mentions `ormaos guide` is not changed. Without this flag no file is touched. Without `--agents-md` it is refused:

{% output example="exit-codes" cmd="ormaos guide --write" /%}

### `--json`

Kinds `guide` and `agents_md`. The `guide` document has `text` and `this_python` (what this Python can record). Schemas: [/schemas/guide.json](/schemas/guide.json), [/schemas/agents_md.json](/schemas/agents_md.json).
