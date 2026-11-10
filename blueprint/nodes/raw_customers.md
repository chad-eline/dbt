---
stage: verified
layer: sources
system: shop application database
resource: source.dbt_fundamentals_on_demand.jaffle_shop.customers
---

# raw_customers

One row per customer account in the shop application.

## Delivery

A full copy of the application's customers table. In the mock build `mock/load_raw.py` loads it
from a pinned CSV.

## Columns

| Column | Type | Tests | Meaning |
| --- | --- | --- | --- |
| id | integer | unique, not_null | Key |
| first_name | text | | Given name |
| last_name | text | | Family name, shortened to an initial |
