---
title: An agent checking its own change
nav: Agent checking a change
description: A coding agent records the program before and after its change and reads ormaos diff to see what the change did in the execution.
---

A coding agent that changes code can see whether the tests pass and what the program printed. With Ormaos it can also see what the change did in the execution: which calls now run, which no longer do, which exceptions, I/O and log records appeared or went away. The example is [agent-change](/examples/agent-change/): a billing tool, and a change that an agent made to it (`change.patch`).

The paths in `change.patch` are relative to the folder, and the outputs below were made in a copy of the folder that is its own git repository, with one commit. To do the same from a clone of ormaos-examples:

```bash
cp -r ormaos-examples/use-cases/agent-change /tmp/agent-change && cd /tmp/agent-change
git init --quiet && git add -A && git commit --quiet -m "billing tool"
```

Inside the clone itself, `git apply change.patch` applies from the root of the repository and changes nothing.

## Before the change

```bash
ormaos run -- python run.py
```

{% output example="agent-change" cmd="ormaos run -- python run.py" n="1" /%}

## The change

```bash
git apply change.patch
git diff --stat
```

{% output example="agent-change" cmd="git diff --stat" /%}

## After the change, the same command

The program prints the same line as before; the summary has more calls and more I/O:

{% output example="agent-change" cmd="ormaos run -- python run.py" n="2" /%}

## What does the execution do differently?

{% output example="agent-change" cmd="ormaos diff r1 r2" /%}

- `code:` the two recordings ran different versions of the code: the same commit, and different uncommitted changes.
- `calls:` `discount_percent` did not run in `r1` and ran 38 times in `r2`.
- `io:` each of those calls opened and read `tiers.json`: 38 opens and 38 reads in `r2`.

Whether reading the file 38 times is what the change should do is for the agent, or the developer, to decide. The diff gives the places and the counts.

## Did the new function run at all? How often?

{% output example="agent-change" cmd="ormaos tree r2 --function discount_percent --limit 3" /%}

{% output example="agent-change" cmd="ormaos tree r2:c9" /%}

{% output example="agent-change" cmd="ormaos io r2:i5" /%}

## Does the program catch exceptions that are never shown?

{% output example="agent-change" cmd="ormaos exceptions r1" /%}

None in `r1`, and the diff says the exceptions are the same in both.

## The loop

1. `ormaos guide` once, to read the guide of the installed version.
2. `ormaos run -- <command>` before the change.
3. Change the code.
4. `ormaos run -- <command>` again, same command, same input.
5. `ormaos diff r1 r2`, then follow `next:` for each difference.

See [The verification loop](/python/agents/).
