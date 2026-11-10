# Mock build

A local build of this project for developing the blueprint skills. Nothing is deployed.

```bash
mock/run.sh
```

It rebuilds the raw data from `mock/raw/` into a local DuckDB file, runs `dbt build` (models and
tests), writes the data each mock screen shows, and keeps the run's evidence in
`mock/.runs/<invocation id>/`: dbt's `manifest.json`, `run_results.json`, and `catalog.json`, plus
`inputs.json` (hashes of the code and raw data the build started from) and `checks.json` and
screenshots from the screen check. `mock/.runs/latest` names the most recent run.

It then brings the blueprint up to date from that evidence: it checks the screens, sets each node's
stage (`sync`), and regenerates the board and tracker (`render`). Those steps need the blueprint
script from the agent toolkit; set `BLUEPRINT_PY` if it is not at the default path in `run.sh`.

It needs `uv`. The dbt and DuckDB versions are pinned in the script. The screen check drives a
headless browser through `mock/browser.sh` (Edge on Windows, reached from WSL, unless
`MOCK_BROWSER` names another).

To move a node's stage: commit the change, run `mock/run.sh` on the clean tree, then commit what it
wrote under `blueprint/`. A run on a tree with uncommitted changes is recorded as such.

| Path | In git | What it is |
| --- | --- | --- |
| `run.sh` | Yes | The one command |
| `profiles.yml` | Yes | DuckDB profile; the raw data is attached read-only as `raw` |
| `load_raw.py` | Yes | Rebuilds the raw tables and checks the CSV hashes |
| `hash_inputs.py` | Yes | Hashes the code and raw data a build starts from |
| `extract_screens.py` | Yes | Runs each screen's query and writes the data its page shows |
| `screens/` | Yes | One mock page and one extract query per screen |
| `browser.sh` | Yes | Renders a page headless: prints it, or saves a screenshot |
| `raw/` | Yes | The three public tutorial CSVs and their pinned hashes |
| `.data/`, `.runs/` | No | Local DuckDB files and per-run artifacts |
