---
title: Privacy
description: What leaves your machine (nothing), what a recording holds, and what it never holds.
---

## Nothing leaves your machine

Ormaos has no AI, no network and no telemetry. Recordings stay in `.ormaos/` in the directory where the command ran, and `.ormaos/` has its own `.gitignore`, which ignores everything in it. The `ormaos` package uses only the Python standard library, and never imports `requests`, `httpx`, pandas, numpy or torch itself: it recognises their code when your program runs it.

## What a recording holds

Names and shapes: file paths, function, class and exception names, SQL statements with every literal replaced by `?`, host names and URL paths, program names, logger names and message templates, the labels of DataFrame columns, types, lengths and counts. See [Shapes, not values](/python/concepts/shapes-and-values/).

## What it never holds, by default

Arguments, results, exception messages, environment values, the values on the command line, SQL parameters and literals (also the key of `PRAGMA key`, `rekey`, `hexkey`, `hexrekey` and of `ATTACH ... KEY`, written as a bare word or not), file contents, request headers and bodies, URL query strings, the arguments and formatted message of a logging record, the cells of a DataFrame, the numbers of a tensor (except the smallest and largest of an array).

## With `--values`

The arguments, results and exception messages of simple types are recorded, cut at 200 characters, with likely secrets written as `***`. The recording says that it holds values. Environment values, SQL parameters, file contents, request bodies and the arguments of logging records are not recorded even then. Masking goes by names and forms and is a best effort.

## Things to know

- A name your program builds from data (a file named after a customer) is recorded as it is.
- A secret that is part of a URL path (`/reset/<token>`) is recorded with the path.
- In SQL, a double-quoted word in some places is kept as a name; SQLite reads such a word as a string when no column has that name, so a string written that way is recorded.
- The version of the code is kept as hashes and counts: no file name, no branch name, no content.
- The test suite of ormaos-python plants fake secrets and searches every file in `.ormaos/` for them.

## Sharing a recording

A recording holds the names of your code and the structure of your data. Read it before you send it to anyone, as you would read a log.
