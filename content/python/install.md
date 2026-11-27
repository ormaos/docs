---
title: Install
description: Install ormaos from GitHub into the Python environment that runs your program, then check what that Python can record.
---

## Requirements

- Python 3.12 or newer. Ormaos records with `sys.monitoring`, which Python 3.12 added. On an older Python, `ormaos guide` says that only the context of the command can be recorded.
- Linux. Windows and macOS are not tested (see [Not yet](/not-yet/)).
- No other package: the `ormaos` package uses only the Python standard library.

## Install it where your program runs

Ormaos must be installed in the environment of the Python that runs your program: that Python must be able to `import ormaos`.

```bash
pip install git+https://github.com/ormaos/ormaos-python
```

In a virtual environment of the project:

```bash
python3 -m venv .venv
.venv/bin/pip install git+https://github.com/ormaos/ormaos-python
```

With uv:

```bash
uv pip install git+https://github.com/ormaos/ormaos-python
```

There is no package on PyPI yet; install from GitHub.

## Check it

{% output example="order-sync" cmd="ormaos --version" /%}

`ormaos status` says whether this Python can record, whether the recorder starts by itself in the Python processes of `ormaos run`, and the limits of a recording:

{% output example="order-sync" cmd="ormaos status" /%}

`starts by itself under run: yes` means the package installed its `.pth` file, so every Python process that the command starts, in this environment, is recorded. A Python of another environment, or one started with `-S`, is not; the recording says how many such processes it missed. See [Subprocesses and child processes](/python/concepts/subprocesses/).

## Tell your coding agent

`ormaos guide --agents-md` prints one line for the `AGENTS.md` of your project. With `--write` it shows the change as a diff and adds the line:

{% output example="order-sync" cmd="ormaos guide --agents-md --write" /%}

Without `--write`, no file is touched. The `ormaos-python` repository also has the same guidance as a skill, in `skills/ormaos`: copy that folder into the skills folder of your agent.

## Next

- [Quickstart](/python/quickstart/): record a job and read the recording.
- [The verification loop](/python/agents/): how a coding agent uses it.
