---
stage: verified
layer: sources
system: payment processor
resource: source.dbt_fundamentals_on_demand.stripe.payment
---

# raw_payments

One row per payment attempt against an order. An order can have several, and some fail.

## Delivery

A full copy of the processor's payment table. In the mock build `mock/load_raw.py` loads it from a
pinned CSV with a fixed load time, so freshness is not evaluated here.

## Columns

| Column | Type | Tests | Meaning |
| --- | --- | --- | --- |
| id | integer | unique, not_null | Key |
| orderid | integer | not_null | The order paid for (`raw_orders.id`) |
| paymentmethod | text | | credit_card, bank_transfer, coupon, or gift_card |
| status | text | | success or fail |
| amount | integer | | Amount in cents |
| created | date | | Date of the payment attempt |
| _batched_at | timestamp | | When the row was loaded |
