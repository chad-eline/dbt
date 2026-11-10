-- The total of fct_orders.amount must equal the total of successful payments.
-- Returns one row when the two totals differ by more than half a cent.
with orders as (
    select coalesce(sum(amount), 0) as total
    from {{ ref('fct_orders') }}
),
payments as (
    select coalesce(sum(payment_amount), 0) as total
    from {{ ref('stg_stripe__payments') }}
    where payment_status = 'success'
)
select
    orders.total as fct_orders_total,
    payments.total as payments_total
from orders
cross join payments
where abs(orders.total - payments.total) > 0.005
