-- source: fct_orders
-- The extract behind the Order list screen. It names every column the screen binds to, so a
-- column that goes missing fails here, before the page is ever opened.
select
    order_id,
    customer_id,
    order_date,
    amount
from fct_orders
order by order_date desc, order_id desc
