---
stage: built
layer: marts
grain: one row per order
resource: model.dbt_fundamentals_on_demand.customer_orders_legacy
reads: [raw_customers, raw_orders, raw_payments]
---

# customer_orders_legacy

The original query that `fct_customer_orders` was refactored from. It returns the same 99 rows. It
is kept only as the baseline to compare the refactored table against, and can be retired once that
comparison is a passing test.

## Columns

| Column | Type | Tests | Meaning |
| --- | --- | --- | --- |
| order_id | integer | | Key |
| customer_id | integer | | Same as in `fct_customer_orders` |
| order_placed_at | date | | Same as in `fct_customer_orders` |
| order_status | text | | Same as in `fct_customer_orders` |
| total_amount_paid | number | | Same as in `fct_customer_orders` |
| payment_finalized_date | date | | Same as in `fct_customer_orders` |
| customer_first_name | text | | Same as in `fct_customer_orders` |
| customer_last_name | text | | Same as in `fct_customer_orders` |
| transaction_seq | integer | | Same as in `fct_customer_orders` |
| customer_sales_seq | integer | | Same as in `fct_customer_orders` |
| nvsr | text | | Same as in `fct_customer_orders` |
| customer_lifetime_value | number | | Same as in `fct_customer_orders` |
| fdos | date | | Same as in `fct_customer_orders` |
