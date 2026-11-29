---
title: CLI reference
nav: CLI overview
description: Every verb of the ormaos command line, with its arguments as the argument parser of the documented version defines them.
---

```text
ormaos [-h] [--version] <verb> ...
```

`ormaos run` records; every other verb reads what is in `.ormaos/` of the current directory and never runs the program. The tables on these pages are read from the argument parser of ormaos at the pinned commit; the text around them explains each argument.

{% verbs /%}

## Options of `ormaos` itself

### `--version`

Prints the version and exits with `0`.

{% output example="order-sync" cmd="ormaos --version" /%}

### `-h`, `--help`

`ormaos --help` lists the verbs; `ormaos <verb> --help` describes one verb and ends with an example.

{% output example="order-sync" cmd="ormaos --help" /%}

## Rules for every verb

- An option is written in full: `--lim` is not `--limit`. A shortened option exits with `2`.
- The address of a reading verb defaults to `last`, the newest recording. `diff` takes two and has no default.
- `--json` prints one JSON document on stdout, also for errors. See [JSON output](/python/reference/json-output/).
- On a terminal the first line is bold, the addresses are colored and the `next:` line is dim. There is no color when the output is not a terminal, when `NO_COLOR` is set, or when `TERM` is `dumb`.
- Exit codes: see [Exit codes](/python/reference/exit-codes/).
