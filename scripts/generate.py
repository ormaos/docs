#!/usr/bin/env python3
"""Write generated/: what the docs show of the real ormaos command line.

It takes ormaos-python and ormaos-examples at the commits pinned in
sources.json, installs ormaos into a new virtual environment, runs the real
CLI on the example programs and writes:

  generated/outputs/<example>.json   every command, its exit code, stdout, stderr
  generated/cli.json                 the argument parser: every verb and flag
  generated/schemas/<kind>.json      a JSON Schema per kind of --json document
  generated/versions.json            what produced all of the above
  generated/sources/                 the files that measured numbers cite

  python3 scripts/generate.py           write generated/
  python3 scripts/generate.py --check   exit 1 when generated/ differs from a fresh run

Runs on Linux, with git and uv. Not run by the site build.
"""

from __future__ import annotations

import argparse
import difflib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any

DOCS = Path(__file__).resolve().parent.parent
SCRIPTS = DOCS / "scripts"
# A fixed place, so that the paths the recordings hold are the same on every
# machine.
WORK = Path("/tmp/ormaos-docs-generate")
CACHE = DOCS / ".work"
TORCH_INDEX = "https://download.pytorch.org/whl/cpu"
# A Python that uv manages, in a fixed place: the paths of the standard
# library appear in the outputs, and must be the same on every machine.
PYTHONS = Path("/tmp/ormaos-docs-python")


def sh(cmd: list[str], **kw: Any) -> subprocess.CompletedProcess[str]:
    kw.setdefault("check", True)
    kw.setdefault("text", True)
    return subprocess.run(cmd, **kw)


# ---------------------------------------------------------------- sources


def has_commit(repo: Path, commit: str) -> bool:
    if not (repo / ".git").exists():
        return False
    found = sh(
        ["git", "-C", str(repo), "cat-file", "-e", f"{commit}^{{commit}}"],
        check=False,
        capture_output=True,
    )
    return found.returncode == 0


def fetch(name: str, source: dict[str, str], dest: Path) -> None:
    """Put the tree of the pinned commit in dest, from a sibling checkout when
    it has the commit, else from a clone in .work/."""
    commit = source["commit"]
    repo = DOCS.parent / name
    if not has_commit(repo, commit):
        repo = CACHE / name
        if not repo.exists():
            CACHE.mkdir(exist_ok=True)
            sh(["git", "clone", "--quiet", "--filter=blob:none", "--no-checkout",
                source["repository"], str(repo)])
        if not has_commit(repo, commit):
            sh(["git", "-C", str(repo), "fetch", "--quiet", "origin"])
    dest.mkdir(parents=True)
    archive = subprocess.Popen(
        ["git", "-C", str(repo), "archive", "--format=tar", commit],
        stdout=subprocess.PIPE,
    )
    sh(["tar", "-x", "-C", str(dest)], stdin=archive.stdout)
    assert archive.wait() == 0


def make_venv(python: str, package: Path) -> Path:
    venv = WORK / "venv"
    env = {**os.environ, "UV_PYTHON_INSTALL_DIR": str(PYTHONS)}
    sh(["uv", "python", "install", "--quiet", python], env=env)
    sh(["uv", "venv", "--quiet", "--managed-python", "--python", python, str(venv)], env=env)
    sh(["uv", "pip", "install", "--quiet", "--python", str(venv / "bin" / "python"),
        "--extra-index-url", TORCH_INDEX, "--index-strategy", "unsafe-best-match",
        "-r", str(SCRIPTS / "requirements.txt"), str(package)])
    return venv


# ---------------------------------------------------------------- running


class Session:
    """Commands run in one copy of an example program."""

    def __init__(self, name: str, folder: Path, env: dict[str, str]) -> None:
        self.name = name
        self.folder = folder
        self.env = env
        self.entries: list[dict[str, Any]] = []
        self.json_docs: list[tuple[str, Any]] = []

    def run(self, cmd: str, keep: bool = True, shell_only: bool = False) -> dict[str, Any]:
        done = subprocess.run(
            ["bash", "-c", cmd], cwd=self.folder, env=self.env, text=True,
            capture_output=True, stdin=subprocess.DEVNULL, timeout=900,
        )
        stdout = done.stdout
        if " --json" in cmd and stdout.strip().startswith("{"):
            stdout = json.dumps(normalize_json(json.loads(stdout)), indent=2, ensure_ascii=False) + "\n"
        entry = {
            "cmd": cmd,
            "exit": done.returncode,
            "stdout": normalize(stdout),
            "stderr": normalize(done.stderr),
        }
        if shell_only:
            if done.returncode != 0:
                raise SystemExit(f"{self.name}: `{cmd}` failed:\n{done.stderr}")
            return entry
        if keep:
            self.entries.append(entry)
        if " --json" in cmd and done.stdout.strip().startswith("{"):
            self.json_docs.append((cmd, json.loads(done.stdout)))
        return entry

    def read(self, cmd: str) -> None:
        """A reading command, as text (kept) and as JSON (for the schemas)."""
        self.run(cmd)
        self.run(cmd + " --json", keep=False)


# Durations, times and sizes change from one run to the next, and so does
# their unit. Each is written `…`, as the README of ormaos-python does.
NUMBER = r"\d+(?:[.,]\d+)*"
VOLATILE = [
    # 2026-11-27 14:38:30 and ISO times
    (re.compile(r"\d{4}-\d{2}-\d{2}[ T]\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:[+-]\d{2}:?\d{2}|Z)?"),
     "2026-11-27 12:00:00"),
    # durations: 12.3ms, 4us, 1.2s, 340ns, 1m02s
    (re.compile(rf"(?<![\w.]){NUMBER}\s?(ms|us|µs|ns|s|min)\b"), "…"),
    # sizes
    (re.compile(rf"(?<![\w.]){NUMBER}\s?(B|KB|kB|MB|GB|KiB|MiB|GiB)\b"), "…"),
    # cpu and memory
    (re.compile(rf"(cpu|CPU|memory|rss|max rss|peak)( [a-z ]*?)?:? {NUMBER}"), r"\1\2 …"),
    # a port the system picked
    (re.compile(r"127\.0\.0\.1:\d+"), "127.0.0.1:…"),
    # process ids
    (re.compile(r"\bpid \d+"), "pid …"),
    (re.compile(r"\bprocess \d{4,}"), "process …"),
    (re.compile(r"ipykernel_\d+"), "ipykernel_…"),
]


def normalize(text: str) -> str:
    for pattern, repl in VOLATILE:
        text = pattern.sub(repl, text)
    return text


# In a JSON answer that is shown, the fields that hold times, durations,
# sizes and process ids.
VOLATILE_KEY = re.compile(
    r"^(t|t_.*|.*_(s|ms|us|ns)|started.*|ended.*|unix|duration.*|cpu.*|rss.*|memory.*|pid|ppid|bytes|size)$"
)


def normalize_json(doc: Any) -> Any:
    """The JSON answer as shown: volatile numbers written "…"."""
    if isinstance(doc, dict):
        return {
            k: "…" if VOLATILE_KEY.match(k) and isinstance(v, (int, float)) and not isinstance(v, bool)
            else normalize_json(v)
            for k, v in doc.items()
        }
    if isinstance(doc, list):
        return [normalize_json(v) for v in doc]
    return doc


# ---------------------------------------------------------------- examples


def copy_example(src: Path, dest: Path) -> None:
    ignore = shutil.ignore_patterns(
        "scenario.py", "questions.json", "demo.txt", "__pycache__", ".ormaos", ".venv"
    )
    shutil.copytree(src, dest, ignore=ignore)


def order_sync(examples: Path, env: dict[str, str]) -> Session:
    folder = WORK / "run" / "order-sync"
    copy_example(examples / "order-sync", folder)
    s = Session("order-sync", folder, env)
    s.run("./reset.sh", shell_only=True)
    s.run("python job.py")
    s.run("./reset.sh", shell_only=True)
    s.run("ormaos run -- python job.py")
    for cmd in [
        "ormaos show",
        "ormaos show r1 --full",
        "ormaos exceptions r1",
        "ormaos exceptions r1:e1",
        "ormaos logs r1:e1",
        "ormaos logs r1",
        "ormaos tree r1 --depth 2",
        "ormaos tree r1:c130 --depth 1 --limit 4",
        "ormaos tree r1 --function check_order --limit 5",
        "ormaos io r1:e1",
        "ormaos io r1 --kind file",
        "ormaos io r1:i3",
        "ormaos logs r1:l2",
        "ormaos list",
        "ormaos status",
    ]:
        s.read(cmd)
    # One answer kept as JSON, to show what --json prints. (A document with
    # times in it, such as `list --json`, would differ from run to run.)
    s.run("ormaos exceptions r1:e1 --json")
    s.run("./reset.sh", shell_only=True)
    s.run("ormaos run --path job.py:sync_orders -- python job.py")
    s.read("ormaos path r2")
    s.read("ormaos path r2:e1 --limit 12")
    # The change of parse.py that the README of ormaos-python describes,
    # then a third run.
    parse = folder / "parse.py"
    text = parse.read_text()
    assert 'sku=row["sku"],' in text, "parse.py no longer has the line to change"
    parse.write_text(text.replace('sku=row["sku"],', 'sku=row["sku"].strip().upper(),'))
    s.run("./reset.sh", shell_only=True)
    s.run("ormaos run -- python job.py")
    s.read("ormaos diff r1 r3")
    s.read("ormaos list")
    parse.write_text(text)
    s.run("./reset.sh", shell_only=True)
    s.run("ormaos run --values -- python job.py")
    s.read("ormaos exceptions r4:e1")
    s.run("./reset.sh", shell_only=True)
    s.run("ormaos run --only context,exceptions,io --json-out overview.json -- python job.py")
    s.json_docs.append(("ormaos run --json-out", json.loads((folder / "overview.json").read_text())))
    s.read("ormaos show r5")
    s.run("ormaos guide")
    s.json_docs.append(("ormaos guide --json", json.loads(s.run("ormaos guide --json", keep=False)["stdout"])))
    s.run("ormaos guide --agents-md")
    s.run("ormaos guide --agents-md --json", keep=False)
    s.run("ormaos guide --agents-md --write")
    s.run("ormaos --help")
    for verb in ["run", "show", "tree", "exceptions", "path", "io", "logs", "diff",
                 "list", "status", "guide"]:
        s.run(f"ormaos {verb} --help")
    s.run("ormaos --version")
    return s


# Each use case: the command its README gives, and what is read after it.
USE_CASES: dict[str, dict[str, Any]] = {
    "web-backend": {"run": "python main.py"},
    "data-pipeline": {"run": "python pipeline.py"},
    "ml-training": {"run": "python train.py"},
    "rl-env": {"run": "python run.py"},
    "ai-app": {"run": "python app.py"},
    "notebook": {"run": None},  # its cells record themselves
    "agent-change": {"run": "python run.py"},
}

# More questions per use case, read after the first ones (the addresses come
# from the answers of the first ones).
MORE: dict[str, list[str]] = {
    "web-backend": [
        "ormaos exceptions r1:e1",
        "ormaos tree r1:c10 --depth 1",
        "ormaos io r1:c10",
        "ormaos io r1 --kind http",
        "ormaos logs r1:l1",
    ],
    "data-pipeline": [
        "ormaos tree r1:c5",
        "ormaos tree r1 --function join_customers",
        "ormaos io r1 --kind file",
    ],
    "notebook": [
        "ormaos show r1",
        "ormaos tree r2",
        "ormaos tree r3",
        "ormaos tree r4",
        "ormaos exceptions r1:e1",
    ],
    "ml-training": [
        "ormaos tree r1:c56",
        "ormaos tree r1 --function standardize --limit 4",
        "ormaos tree r1 --function train_step --limit 3",
        "ormaos run --only context,exceptions,io -- python train.py",
        "ormaos show r2",
        "ormaos diff r1 r2",
    ],
    "rl-env": [
        "ormaos tree r1 --function run_episode --limit 5",
        "ormaos tree r1 --function GridEnv.step --limit 5",
        "ormaos tree r1:c6 --depth 1 --limit 6",
        "ormaos run --path env.py:step -- python run.py",
        "ormaos path r2",
        "ormaos path r2:c9 --limit 15",
    ],
    "ai-app": [
        "ormaos exceptions r1:e1",
        "ormaos io r1 --kind http",
        "ormaos io r1:i5",
        "ormaos tree r1:c19",
        "ormaos run --values -- python app.py",
        "ormaos show r2",
        "ormaos tree r2:c19",
        "ormaos exceptions r2:e1",
    ],
    "agent-change": [
        "ormaos tree r2:c9",
        "ormaos tree r2 --function discount_percent --limit 3",
        "ormaos io r2:i5",
        "ormaos show r2",
    ],
}


def use_case(name: str, examples: Path, env: dict[str, str]) -> Session:
    folder = WORK / "run" / name
    copy_example(examples / "use-cases" / name, folder)
    s = Session(name, folder, env)
    spec = USE_CASES[name]
    if spec["run"]:
        s.run(spec["run"])
        if name == "agent-change":
            # A repository with one commit, so that the recordings say which
            # code ran. Fixed dates give the same commit every time.
            for cmd in ["git init --quiet -b main", "git add -A",
                        "GIT_AUTHOR_DATE=2026-11-27T12:00:00Z "
                        "GIT_COMMITTER_DATE=2026-11-27T12:00:00Z "
                        "git -c user.name=docs -c user.email=docs@example.invalid "
                        "commit --quiet -m 'billing tool'"]:
                s.run(cmd, shell_only=True)
        s.run(f"ormaos run -- {spec['run']}")
    else:
        s.run("python run_notebook.py")
    for cmd in ["ormaos list", "ormaos show", "ormaos exceptions r1",
                "ormaos tree r1 --depth 3", "ormaos io r1", "ormaos logs r1"]:
        s.read(cmd)
    if name == "agent-change":
        s.run("git apply change.patch", shell_only=True)
        s.run("git diff --stat")
        s.run(f"ormaos run -- {spec['run']}")
        s.read("ormaos diff r1 r2")
    for cmd in MORE.get(name, []):
        if cmd.startswith("ormaos run"):
            s.run(cmd)
        else:
            s.read(cmd)
    return s


def exit_codes(env: dict[str, str]) -> Session:
    folder = WORK / "run" / "exit-codes"
    folder.mkdir(parents=True)
    (folder / "ok.py").write_text('print("done")\n')
    (folder / "three.py").write_text("raise SystemExit(3)\n")
    (folder / "term.py").write_text("import os, signal\nos.kill(os.getpid(), signal.SIGTERM)\n")
    (folder / "not-executable").write_text("#!/bin/sh\n")
    s = Session("exit-codes", folder, env)
    for cmd in [
        "ormaos run -- python ok.py",
        "ormaos run -- python three.py",
        "ormaos run -- python term.py",
        "ormaos run -- no-such-program",
        "ormaos run -- ./not-executable",
        "ormaos run --only calls,nothing -- python ok.py",
        "ormaos run",
        "ormaos list",
        "ormaos show r1",
        "ormaos show r9",
        "ormaos tree r1:c999",
        "ormaos tree --limit 0",
        "ormaos tree --lim 5",
        "ormaos path r1",
        "ormaos guide --write",
    ]:
        s.run(cmd)
    s.run("ormaos show r9 --json")
    s.run("ormaos tree --limit 0 --json")
    return s


def command_line(env: dict[str, str]) -> Session:
    """A program that takes options, to show how the command line is kept."""
    folder = WORK / "run" / "command-line"
    folder.mkdir(parents=True)
    (folder / "send.py").write_text(
        "import argparse\n"
        "parser = argparse.ArgumentParser()\n"
        "parser.add_argument('--token')\n"
        "parser.add_argument('--mode')\n"
        "args = parser.parse_args()\n"
        "print('sent')\n"
    )
    s = Session("command-line", folder, env)
    s.run("ormaos run -- python send.py --token abc --mode=fast")
    s.read("ormaos show")
    return s


# ---------------------------------------------------------------- the parser

DUMP_PARSER = r'''
import argparse, json, sys
from ormaos import __version__
from ormaos.cli import build_parser, EXAMPLES

def action_doc(a):
    if a.help == argparse.SUPPRESS:
        return None
    kind = "positional" if not a.option_strings else "option"
    nargs = a.nargs
    if isinstance(a, (argparse._StoreTrueAction, argparse._StoreFalseAction)):
        takes = None
    elif isinstance(a, (argparse._HelpAction, argparse._VersionAction)):
        takes = None
    else:
        takes = a.metavar or (a.dest.upper() if a.option_strings else a.dest)
    default = a.default
    if default == argparse.SUPPRESS or isinstance(a, (argparse._HelpAction, argparse._VersionAction)):
        default = None
    return {
        "kind": kind,
        "flags": list(a.option_strings),
        "name": a.dest,
        "value": takes,
        "nargs": nargs if isinstance(nargs, (int, str)) else None,
        "default": default if isinstance(default, (str, int, float, bool, list, type(None))) else str(default),
        "choices": list(a.choices) if a.choices else None,
        "repeatable": isinstance(a, argparse._AppendAction),
        "help": a.help,
    }

def parser_doc(p):
    return {
        "usage": p.format_usage().strip(),
        "description": p.description,
        "epilog": p.epilog,
        "arguments": [d for d in (action_doc(a) for a in p._actions if not isinstance(a, argparse._SubParsersAction)) if d],
        "help_text": p.format_help(),
    }

parser = build_parser()
sub = next(a for a in parser._actions if isinstance(a, argparse._SubParsersAction))
helps = {c.dest: c.help for c in sub._choices_actions}
verbs = []
for name, p in sub.choices.items():
    d = parser_doc(p)
    d["name"] = name
    d["summary"] = helps.get(name)
    d["examples"] = list(EXAMPLES.get(name, ()))
    verbs.append(d)
top = parser_doc(parser)
top["prog"] = parser.prog
top["version"] = __version__
top["verbs"] = verbs
json.dump(top, sys.stdout, indent=2)
'''


# ---------------------------------------------------------------- schemas


def type_of(value: Any) -> str:
    if value is None:
        return "null"
    if isinstance(value, bool):
        return "boolean"
    if isinstance(value, int):
        return "integer"
    if isinstance(value, float):
        return "number"
    if isinstance(value, str):
        return "string"
    if isinstance(value, list):
        return "array"
    return "object"


IDENT = re.compile(r"^[a-z_][a-z0-9_]*$")


def infer(values: list[Any], fields: bool = False) -> dict[str, Any]:
    """A JSON Schema that every one of the values satisfies. With `fields`,
    an object is a set of named fields, never a mapping keyed by data: the
    top level of a document is."""
    types = sorted({type_of(v) for v in values})
    if "integer" in types and "number" in types:
        types.remove("integer")
    schema: dict[str, Any] = {}
    branches = []
    for t in types:
        of_type = [v for v in values if type_of(v) == t or (t == "number" and type_of(v) == "integer")]
        branch: dict[str, Any] = {"type": t}
        if t == "object":
            keys: dict[str, list[Any]] = {}
            for v in of_type:
                for k, item in v.items():
                    keys.setdefault(k, []).append(item)
            data_keys = not fields and (any(not IDENT.match(k) for k in keys) or (
                len(keys) > 16 and len({frozenset(v) for v in of_type}) > 1
            ))
            if data_keys and keys:
                branch["additionalProperties"] = infer([x for xs in keys.values() for x in xs])
            elif keys:
                branch["properties"] = {k: infer(keys[k]) for k in sorted(keys)}
                required = [k for k in sorted(keys) if all(k in v for v in of_type)]
                if required:
                    branch["required"] = required
        elif t == "array":
            items = [x for v in of_type for x in v]
            if items:
                branch["items"] = infer(items)
        branches.append(branch)
    if len(branches) == 1:
        schema.update(branches[0])
    elif all(set(b) == {"type"} for b in branches):
        schema["type"] = [b["type"] for b in branches]
    else:
        schema["anyOf"] = branches
    return schema


def schemas(docs: list[tuple[str, Any]], version: str) -> dict[str, dict[str, Any]]:
    by_kind: dict[str, list[Any]] = {}
    commands: dict[str, set[str]] = {}
    for cmd, doc in docs:
        kind = doc.get("kind", "unknown") if isinstance(doc, dict) else "unknown"
        if cmd.startswith("ormaos run"):
            kind = "run_overview" if kind == "overview" else kind
        by_kind.setdefault(kind, []).append(doc)
        verb = cmd.split()[1] if cmd.startswith("ormaos ") else cmd
        if cmd.startswith("ormaos run"):
            verb = "run --json-out"
        commands.setdefault(kind, set()).add(verb)
    out = {}
    for kind, values in sorted(by_kind.items()):
        schema = {
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "$id": f"https://docs.ormaos.com/schemas/{kind}.json",
            "title": f"ormaos {kind} document",
            "description": (
                f"The JSON document of kind `{kind}` that ormaos {version} prints with "
                f"--json ({', '.join(sorted(commands[kind]))}). Inferred from "
                f"{len(values)} real documents: a field is required when every one had it."
            ),
        }
        schema.update(infer(values, fields=True))
        out[kind] = schema
    return out


# ---------------------------------------------------------------- main


def build(out: Path) -> None:
    sources = json.loads((DOCS / "sources.json").read_text())
    if WORK.exists():
        shutil.rmtree(WORK)
    WORK.mkdir(parents=True)
    fetch("ormaos-python", sources["ormaos-python"], WORK / "src" / "ormaos-python")
    fetch("ormaos-examples", sources["ormaos-examples"], WORK / "src" / "ormaos-examples")
    venv = make_venv(sources["python"], WORK / "src" / "ormaos-python")
    home = WORK / "home"
    home.mkdir()
    env = {
        "PATH": f"{venv / 'bin'}:/usr/local/bin:/usr/bin:/bin",
        "HOME": str(home),
        "LANG": "C.UTF-8",
        "TZ": "UTC",
        "NO_COLOR": "1",
        "TERM": "dumb",
        "PYTHONHASHSEED": "0",
        "PYTHONDONTWRITEBYTECODE": "1",
        "VIRTUAL_ENV": str(venv),
    }
    examples = WORK / "src" / "ormaos-examples"
    sessions = [order_sync(examples, env)]
    for name in USE_CASES:
        sessions.append(use_case(name, examples, env))
    sessions.append(exit_codes(env))
    sessions.append(command_line(env))

    cli = json.loads(sh([str(venv / "bin" / "python"), "-c", DUMP_PARSER],
                        capture_output=True, env=env).stdout)
    packages = sh(["uv", "pip", "freeze", "--python", str(venv / "bin" / "python")],
                  capture_output=True).stdout.split()

    if out.exists():
        shutil.rmtree(out)
    (out / "outputs").mkdir(parents=True)
    (out / "schemas").mkdir()
    for s in sessions:
        write_json(out / "outputs" / f"{s.name}.json", s.entries)
    write_json(out / "cli.json", cli)
    all_docs = [d for s in sessions for d in s.json_docs]
    for kind, schema in schemas(all_docs, cli["version"]).items():
        write_json(out / "schemas" / f"{kind}.json", schema)
    for name in MEASURED:
        target = out / "sources" / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(WORK / "src" / name, target)
    python = sh([str(venv / "bin" / "python"), "-c",
                 "import platform; print(platform.python_version())"],
                capture_output=True).stdout.strip()
    write_json(out / "versions.json", {
        "ormaos": cli["version"],
        "python": python,
        "platform": "linux",
        "ormaos-python": sources["ormaos-python"]["commit"],
        "ormaos-examples": sources["ormaos-examples"]["commit"],
        "packages": [p for p in packages if not p.startswith("ormaos")],
    })


# The files that {% measured source="..." %} may cite, copied at the pinned
# commits so that the build can check every number against them.
MEASURED = [
    "ormaos-python/bench/RESULTS.md",
    "ormaos-examples/agent-bench/knows2/README.md",
    "ormaos-examples/docs/benchmarks.md",
]


def write_json(path: Path, data: Any) -> None:
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")


def compare(a: Path, b: Path) -> list[str]:
    problems = []
    names = {p.relative_to(a) for p in a.rglob("*") if p.is_file()}
    names |= {p.relative_to(b) for p in b.rglob("*") if p.is_file()}
    for name in sorted(names):
        x, y = a / name, b / name
        if not x.exists() or not y.exists():
            problems.append(f"generated/{name}: {'missing' if not x.exists() else 'not made by a fresh run'}")
            continue
        if x.read_bytes() != y.read_bytes():
            diff = difflib.unified_diff(
                x.read_text().splitlines(), y.read_text().splitlines(),
                f"generated/{name}", f"fresh/{name}", lineterm="", n=1,
            )
            problems.append("\n".join(list(diff)[:40]))
    return problems


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--check", action="store_true",
                        help="compare generated/ with a fresh run; change nothing")
    args = parser.parse_args()
    if not args.check:
        build(DOCS / "generated")
        print("generated/ written", file=sys.stderr)
        return 0
    with tempfile.TemporaryDirectory() as tmp:
        fresh = Path(tmp) / "generated"
        build(fresh)
        problems = compare(DOCS / "generated", fresh)
    for p in problems:
        print(p, file=sys.stderr)
    if problems:
        print(f"generated/ differs from a fresh run in {len(problems)} files: "
              "run python3 scripts/generate.py and commit generated/", file=sys.stderr)
        return 1
    print("generated/ is what the pinned commits produce", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
