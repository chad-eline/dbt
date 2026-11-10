---
environment: mock
vault_root: ..
project_root: ..
---

# Jaffle shop

The jaffle shop training project, built and tested on a local DuckDB by `mock/run.sh`. Nothing here
is deployed.

- Each file under `nodes/` describes one component and is the only place its facts are written.
- `board.canvas` and `TRACKER.md` are generated from those files. Do not edit them.
- A node's `stage` is set by the sync step from the last build's evidence, never typed by hand.

## Layers

Upstream first. The board draws them bottom to top.

| Layer | Kind | Purpose |
| --- | --- | --- |
| sources | source | Raw tables loaded from the shop application and the payment processor |
| staging | dataset | One cleaned view per raw table |
| marts | dataset | Tables shaped for the people and screens that use them |
| screens | screen | What an operations analyst looks at |

## Slices

In delivery order. A slice is its roots plus everything they depend on.

| Slice | Roots | Goal |
| --- | --- | --- |
| orders | order_list | An analyst can list orders and see the amount paid for each |
