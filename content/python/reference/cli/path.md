---
title: ormaos path
description: Shows the lines a call ran, in order, with the calls it made and the exceptions it handled in between, for calls inside a --path scope.
---

{% cli verb="path" /%}

Lines exist only for calls inside the scope given to `ormaos run --path`. Without an address inside a call, `path` lists the functions that have lines:

{% output example="order-sync" cmd="ormaos path r2" /%}

With an exception, it shows the handler around the moment it caught it:

{% output example="order-sync" cmd="ormaos path r2:e1 --limit 12" /%}

Each step is a line of source (number, then the text after a `|`), a call it made (with its address and how it ended), or an exception entering a handler. The text of each line is read from your file when you ask; it is not in the recording. `path` has the lines of the functions inside the scope, not of the functions they call.

## Arguments

### `address`

A recording (the functions that have lines), a call, or an exception (the call that handled it). Default `last`.

### `--limit N`

At most N steps. Default 40.

### `--offset N`

Skips the first N steps. Without it, an exception address starts the window a little before the moment the exception entered the handler.

### `--json`

Kinds `paths` (the list of functions) and `path` (the steps of one call). Schemas: [/schemas/paths.json](/schemas/paths.json), [/schemas/path.json](/schemas/path.json).

## When there are no lines

{% output example="exit-codes" cmd="ormaos path r1" /%}
