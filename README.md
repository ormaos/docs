# ormaos/docs

The documentation site of [Ormaos](https://ormaos.com), served at https://docs.ormaos.com.

Ormaos records and shows what happened inside your Python execution — the runtime context for your agent and for you. These docs describe [ormaos-python](https://github.com/ormaos/ormaos-python) and [ormaos-examples](https://github.com/ormaos/ormaos-examples) at the commits pinned in [`sources.json`](sources.json). Every command output on the site comes from running the real command line at those commits.

## Build

```bash
npm ci
npm run build      # writes dist/
npm run serve      # serves dist/ at http://localhost:8788
```

For every page the build writes `/<path>/` (HTML) and `/<path>.md` (Markdown), and also `/llms.txt`, `/llms-full.txt`, `/<section>/llms.txt`, `/schemas/*.json` and `/onboard.txt`.

## The outputs

```bash
python3 scripts/generate.py           # runs the CLI at the pinned commits, writes generated/
python3 scripts/generate.py --check   # exit 1 when generated/ is not what a fresh run writes
```

Needs Linux, git and [uv](https://docs.astral.sh/uv/). `generated/` is committed; the site build only reads it.

## Layout

| Path | What |
|---|---|
| `content/` | the pages, in [Markdoc](https://markdoc.dev); folders follow the repositories |
| `content/onboard.txt` | the prompt a user pastes into their coding agent: served as `/onboard.txt` (readable from https://ormaos.com), shown on `/python/agents/onboard/`, copied by the button "Onboard your agent"; the build fails when an `ormaos` command in it is not in the parser. ormaos.com and the demo page embed a copy, so a change to the prompt needs both rebuilt: the demo page's copy is checked against https://docs.ormaos.com/onboard.txt by ormaos-examples `site/demo/build.py --check`. The home page of ormaos.com is built from a private repository that predates the event and is not part of this project; the only part of it written for the project is the Worker in ormaos-examples `deploy/ormaos-demo-proxy` |
| `nav.json` | the navigation, by task |
| `build.mjs` | the build |
| `assets/`, `static/` | CSS, the client script, icons |
| `scripts/generate.py` | writes `generated/` |
| `functions/_middleware.js` | answers `Accept: text/markdown` with the Markdown of a page (Cloudflare Pages) |

See [AGENTS.md](AGENTS.md) for the rules every page follows.

## License

Apache 2.0. See [LICENSE](LICENSE).
