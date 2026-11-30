---
title: Not yet
description: What ormaos does not do at the version these docs describe.
---

At the version these docs describe, ormaos does not have:

- **A package on PyPI.** Install from GitHub: `pip install git+https://github.com/ormaos/ormaos-python`.
- **A stable file format.** Today's is `provisional-0`, and it will be replaced. Read recordings through the verbs and `--json`.
- **Windows.** Not tested; it is tested on Linux and macOS, in CI.
- **Reading commands for a folder other than `./.ormaos`.** `with ormaos.record(root=...)` can write elsewhere; the verbs read only `./.ormaos`.
- **Line-by-line reading** for `tree`, `exceptions`, `io`, `path` and `diff`: they load the whole recording.
- **A way to know which signal ended a process that nothing waited for.**
- **Web servers that start worker processes** (uvicorn, gunicorn) in the compatibility matrix.

## Outputs on other Python versions

The outputs on this site are from Python 3.14. On 3.12 and 3.13 the number of calls and the addresses are not the same: each version builds a dataclass with its own number of calls (code that Python generates from a string, and on 3.14 an `__annotate__` function).

## Other languages

Ormaos records Python. The header of every recording has a `core` part that a recorder of any language would write, and a `python` part that only this recorder knows.
