---
stage: verified
layer: marts
grain: one row per order
resource: model.dbt_fundamentals_on_demand.fct_orders
reads: [stg_jaffle_shop__orders, stg_stripe__payments]
---

# fct_orders

Every order with the amount actually paid for it. Failed payment attempts do not count.

## Columns

| Column | Type | Tests | Meaning |
| --- | --- | --- | --- |
| order_id | integer | unique, not_null | Key |
| customer_id | integer | not_null | The customer who placed the order |
| order_date | date | not_null | Date the order was placed |
| amount | number | not_null | Sum of the order's successful payments in dollars, 0 when it has none |

## Logic

Every staged order, left joined to its successful payments summed per order.

## Checks

| Check | Asserts |
| --- | --- |
| assert_fct_orders_amount_ties_to_payments | The total of `amount` equals the total of successful payments in `stg_stripe__payments` |
