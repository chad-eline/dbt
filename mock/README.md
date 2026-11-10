# Mock build

A local build of this project for developing the blueprint skills. Nothing is deployed.

```bash
mock/run.sh
```

It rebuilds the raw data from `mock/raw/` into a local DuckDB file, runs `dbt build` (models and
tests), and copies the run's `manifest.json`, `run_results.json`, and `catalog.json` to
`mock/.runs/<invocation id>/`. `mock/.runs/latest` names the most recent run. It needs `uv`; the
dbt versions are pinned in the script.

| Path | In git | What it is |
| --- | --- | --- |
| `run.sh` | Yes | The one command |
| `profiles.yml` | Yes | DuckDB profile; the raw data is attached read-only as `raw` |
| `load_raw.py` | Yes | Rebuilds the raw tables and checks the CSV hashes |
| `raw/` | Yes | The three public tutorial CSVs and their pinned hashes |
| `.data/`, `.runs/` | No | Local DuckDB files and per-run artifacts |
