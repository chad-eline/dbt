# Mock build

A local build of this project for trying out the blueprint skill. Nothing is deployed.

```bash
mock/run.sh
```

It rebuilds the raw data from `mock/raw/` into a local DuckDB file, runs `dbt build` (models and
tests), writes the data each mock screen shows, and keeps the run's artifacts in
`mock/.runs/<invocation id>/`: dbt's `manifest.json`, `run_results.json`, and `catalog.json`, plus
`inputs.json` (hashes of the code and raw data the build started from). `mock/.runs/latest` names
the most recent run.

It needs `uv`. The dbt and DuckDB versions are pinned in the script. `mock/browser.sh` renders a
page in a headless browser (Edge on Windows, reached from WSL, unless `MOCK_BROWSER` names
another).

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
