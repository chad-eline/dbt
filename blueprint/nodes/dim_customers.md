---
stage: built
layer: marts
grain: one row per customer
resource: model.dbt_fundamentals_on_demand.dim_customers
reads: [stg_jaffle_shop__customers, stg_jaffle_shop__orders, stg_stripe__payments]
---

# dim_customers

Every customer with their order history summarized. Described here as it is built today; it is not
part of a slice yet, so it names no tests.

## Columns

| Column | Type | Tests | Meaning |
| --- | --- | --- | --- |
| customer_id | integer | | Key |
| first_name | text | | Given name |
| last_name | text | | Family name, shortened to an initial |
| first_order_date | date | | Date of the customer's first order, empty when they have none |
| most_recent_order_date | date | | Date of the customer's latest order, empty when they have none |
| number_of_orders | integer | | Count of the customer's orders, 0 when they have none |
| lifetime_value | number | | Meant to be the total the customer has paid. See Known issues |

## Known issues

- `lifetime_value` sums every payment attempt, including failed ones. Across all customers it totals
  1763.0, against 1672.0 of successful payments in `fct_orders`: 7 failed attempts worth 91.0, and 6
  customers differ.
