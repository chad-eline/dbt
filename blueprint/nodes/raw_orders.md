---
stage: verified
layer: sources
system: shop application database
resource: source.dbt_fundamentals_on_demand.jaffle_shop.orders
---

# raw_orders

One row per order placed in the shop application.

## Delivery

A full copy of the application's orders table. In the mock build `mock/load_raw.py` loads it from a
pinned CSV with a fixed load time, so freshness is not evaluated here.

## Columns

| Column | Type | Tests | Meaning |
| --- | --- | --- | --- |
| id | integer | unique, not_null | Key |
| user_id | integer | not_null | The customer who placed the order (`raw_customers.id`) |
| order_date | date | | Date the order was placed |
| status | text | | placed, shipped, completed, return_pending, or returned |
| _etl_loaded_at | timestamp | | When the row was loaded |
