---
title: ormaos logs
description: Shows the logging records of a recording or a call, grouped by level, logger, template and line, also the ones the level of the logger dropped.
---

{% cli verb="logs" /%}

{% output example="order-sync" cmd="ormaos logs r1" /%}

A record is seen where your code asks for it: `log.info(...)`, `logging.warning(...)`, `log.exception(...)`, `log.log(level, ...)`, a `LoggerAdapter`. `dropped by the level` means the level of the logger (or `logging.disable`) stopped the record before it was made, so no handler ever saw it. Records asked for in a row at the same line, with the same level and template, are one entry with a count.

The message template is recorded when it is a string written in the code of the caller (`"order %s skipped: %s"`). A message made at run time (an f-string, a concatenation) is a value: only its type and length are kept. The arguments and the formatted message are never recorded.

## Arguments

### `address`

A recording, a call (its records and those of the calls below it), an exception (the call that handled it), or one record:

{% output example="order-sync" cmd="ormaos logs r1:l2" /%}

### `--level NAME`

Only one level: `DEBUG`, `INFO`, `WARNING`, `ERROR`, `CRITICAL`.

### `--dropped`

Only the records the level of the logger dropped.

### `--limit N`

At most N entries. Default 20.

### `--offset N`

Skips the first N entries.

### `--json`

Kinds `logs` and `log_record`. Schemas: [/schemas/logs.json](/schemas/logs.json), [/schemas/log_record.json](/schemas/log_record.json).
