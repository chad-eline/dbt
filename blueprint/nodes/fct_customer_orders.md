---
stage: built
layer: marts
grain: one row per order
resource: model.dbt_fundamentals_on_demand.fct_customer_orders
reads: [raw_customers, raw_orders, raw_payments]
---

# fct_customer_orders

Every order with its customer's name, what was paid, and where the order falls in that customer's
history. Described here as it is built today; it is not part of a slice yet, so it names no tests.

## Columns

| Column | Type | Tests | Meaning |
| --- | --- | --- | --- |
| order_id | integer | | Key |
| customer_id | integer | | The customer who placed the order |
| order_placed_at | date | | Date the order was placed |
| order_status | text | | placed, shipped, completed, return_pending, or returned |
| total_amount_paid | number | | Sum of the order's payments that did not fail, in dollars |
| payment_finalized_date | date | | Date of the order's latest payment that did not fail |
| customer_first_name | text | | Given name |
| customer_last_name | text | | Family name, shortened to an initial |
| transaction_seq | integer | | Position of the order among all orders |
| customer_sales_seq | integer | | Position of the order among that customer's orders |
| nvsr | text | | new when this is the customer's first order date, otherwise return |
| customer_lifetime_value | number | | Running total the customer has paid up to and including this order |
| fdos | date | | Date of the customer's first order |

## Known issues

- It reads the three raw tables directly and repeats cleaning that the staging views already do.
- `nvsr` and `fdos` are not names a reader can guess.
