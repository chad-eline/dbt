---
stage: verified
layer: staging
grain: one row per payment attempt
resource: model.dbt_fundamentals_on_demand.stg_stripe__payments
reads: [raw_payments]
---

# stg_stripe__payments

Payment attempts with cleaned column names and the amount converted from cents to dollars. Failed
attempts are kept; consumers decide whether to count them.

## Columns

| Column | Type | Tests | Meaning |
| --- | --- | --- | --- |
| payment_id | integer | unique, not_null | Key |
| order_id | integer | not_null | The order paid for |
| payment_method | text | | credit_card, bank_transfer, coupon, or gift_card |
| payment_status | text | accepted_values | success or fail |
| payment_amount | number | not_null | Amount in dollars |
| payment_created | date | | Date of the payment attempt |
| _batched_at | timestamp | | When the row was loaded |

## Checks

| Check | Asserts |
| --- | --- |
| assert_positive_total_for_payments | No order has a negative payment total |
