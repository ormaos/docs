---
title: Shapes, not values
description: Ormaos records the type, length and structure of what a program handled, and records values only in a run where you ask for them with --values.
---

By default Ormaos never records the value of an argument, a result, an environment variable or an exception message. It records its shape: type, length and structure.

{% output example="order-sync" cmd="ormaos tree r1:c130 --depth 1 --limit 4" /%}

`orders: list[36 parse.Order]` is a list of 36 `parse.Order` objects; `str[3]` is a string of three characters; `dict[2]` a dict of two items; `DataFrame[200x4]` a frame of 200 rows and 4 columns; `Tensor[8x4 float32 cpu]` a tensor.

## What is never recorded by default

Arguments, results, exception messages, the values of environment variables, the values on the command line, SQL parameters and literals, file contents, request headers and bodies, URL query strings, the arguments and the formatted message of a logging record, the cells of a DataFrame, the numbers of an array or a tensor.

Two things come close and are said where they appear: the smallest and the largest number of an array are numbers of your data, and the names of the columns of a DataFrame are recorded as names.

## The command line

The command is recorded by name: the executable, a Python interpreter further along the command, the script path or the module after `-m`, and the names of options. Every other word is a value and is kept as its shape, `<str[N]>`. Here on `send.py`, a program that takes the options `--token` and `--mode`:

{% output example="command-line" cmd="ormaos run -- python send.py --token abc --mode=fast" /%}

{% output example="command-line" cmd="ormaos show" /%}

## Names are recorded

File paths, the names of functions, classes and exception types, table names, host names, the names of programs and loggers, the labels of DataFrame columns that are text. A message template is text written in your code, like a SQL statement, and is recorded. A name that your program builds from data (a class made with `type(name, ...)`, a file named after a customer) is recorded as it is.

## Values, only when you ask: `--values`

```bash
ormaos run --values -- python app.py
```

Without this option no value is recorded, and nothing turns it on by itself. With it, this one recording also holds the arguments and results of the calls and the messages of the exceptions:

- when they are `None`, `bool`, `int`, `float`, `str`, or a `list`, `tuple`, `set`, `frozenset` or `dict` of those (two levels, the first 10 items); an object of any other type keeps its shape only, because writing it would run code of your program;
- each cut at 200 characters (`ORMAOS_MAX_VALUE`), with the full length said;
- with what is likely a secret written as `***`: a value whose name says so (`token`, `key`, `password`, `secret`, `auth`, `cookie`, `session`, `credential`), the user and password of a URL, `name=value` pairs with such a name, `Bearer ...`, keys with a known prefix, and long random strings.

The same call, without and with `--values`:

{% output example="ai-app" cmd="ormaos tree r1:c19" /%}

{% output example="ai-app" cmd="ormaos tree r2:c19" /%}

The recording says that it holds values, in the header of every process file, in `ormaos show` and in `not_collected`:

{% output example="ai-app" cmd="ormaos show r2" /%}

{% limit title="Masking is a best effort" %}
Masking goes by names and forms. A secret with a plain name and a plain form is written; a harmless long identifier can be hidden. Environment values, SQL parameters, file contents, request bodies and the arguments of logging records are not recorded with `--values` either. `ormaos diff` does not compare values.
{% /limit %}
