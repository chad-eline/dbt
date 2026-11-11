#!/usr/bin/env bash
# One command for the mock build: load raw data, build and test with dbt on a local DuckDB,
# write the data each mock screen shows, and keep this run's artifacts. Nothing is deployed.
#
#   mock/run.sh            build and test everything
#   mock/run.sh <args>     pass extra arguments to `dbt build`, for example --select fct_orders
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

export MOCK_DATA_DIR="$ROOT/mock/.data"
export DBT_PROFILES_DIR="$ROOT/mock"
export DBT_SEND_ANONYMOUS_USAGE_STATS=false
# Recorded in run_results.json so a result can be traced to the code it tested.
export DBT_ENV_CUSTOM_ENV_GIT_SHA="$(git rev-parse HEAD)"
if [ -n "$(git status --porcelain)" ]; then
  export DBT_ENV_CUSTOM_ENV_GIT_DIRTY=true
else
  export DBT_ENV_CUSTOM_ENV_GIT_DIRTY=false
fi

PY=(uv run --quiet --no-project --python 3.12 --with dbt-core==1.12.6 --with dbt-duckdb==1.11.1 --with duckdb==2.0.0)

mkdir -p "$MOCK_DATA_DIR" mock/.runs
rm -f "$MOCK_DATA_DIR/dev.duckdb"
# Hash what this build is built from before anything runs, so evidence can be told from stale.
python3 mock/hash_inputs.py mock/.runs/.inputs.json
"${PY[@]}" python mock/load_raw.py "$MOCK_DATA_DIR/raw.duckdb" mock/raw

[ -d dbt_packages ] || "${PY[@]}" dbt deps

status=0
"${PY[@]}" dbt build --no-partial-parse "$@" || status=$?

# Every dbt command overwrites target/, so copy this run's artifacts before anything else runs.
run_id="$("${PY[@]}" python -c "import json; print(json.load(open('target/run_results.json'))['metadata']['invocation_id'])")"
run_dir="mock/.runs/$run_id"
mkdir -p "$run_dir"
cp target/manifest.json target/run_results.json "$run_dir/"
mv mock/.runs/.inputs.json "$run_dir/inputs.json"

# The catalog holds each relation's actual columns. Analyses are excluded because one of them
# only compiles on the original warehouse.
"${PY[@]}" dbt docs generate --no-partial-parse --exclude resource_type:analysis >/dev/null
cp target/catalog.json "$run_dir/"
echo "$run_id" > mock/.runs/latest

# The data each mock screen shows. A failed extract does not stop the build.
"${PY[@]}" python mock/extract_screens.py "$MOCK_DATA_DIR" mock/screens || true

echo "artifacts: $run_dir (git ${DBT_ENV_CUSTOM_ENV_GIT_SHA:0:7}, dirty=$DBT_ENV_CUSTOM_ENV_GIT_DIRTY)"
exit "$status"
