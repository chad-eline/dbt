---
stage: verified
layer: staging
grain: one row per order
resource: model.dbt_fundamentals_on_demand.stg_jaffle_shop__orders
reads: [raw_orders]
---

# stg_jaffle_shop__orders

Orders with cleaned column names. No rows are filtered.

## Columns

| Column | Type | Tests | Meaning |
| --- | --- | --- | --- |
| order_id | integer | unique, not_null | Key |
| customer_id | integer | relationships | The customer who placed the order |
| order_date | date | | Date the order was placed |
| order_status | text | accepted_values | placed, shipped, completed, return_pending, or returned |
| _etl_loaded_at | timestamp | | When the row was loaded |
