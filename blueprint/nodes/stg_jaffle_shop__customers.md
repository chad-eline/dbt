---
stage: verified
layer: staging
grain: one row per customer
resource: model.dbt_fundamentals_on_demand.stg_jaffle_shop__customers
reads: [raw_customers]
---

# stg_jaffle_shop__customers

Customers with the key renamed. No rows are filtered.

## Columns

| Column | Type | Tests | Meaning |
| --- | --- | --- | --- |
| customer_id | integer | unique, not_null | Key |
| first_name | text | | Given name |
| last_name | text | | Family name, shortened to an initial |
