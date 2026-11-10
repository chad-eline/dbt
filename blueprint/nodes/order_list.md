---
stage: specified
layer: screens
resource: mock/screens/order_list.html
reads: [fct_orders]
---

# Order list

An operations analyst lists orders for a date range or one customer and sees how much was paid.

![Order list wireframe](../wireframes/order_list.svg)

## Elements

The numbers match the callouts on the wireframe.

| # | Element | Bound to |
| --- | --- | --- |
| 1 | Date range filter | order_date |
| 2 | Customer filter | customer_id |
| 3 | Orders tile: count of the orders in view | order_id |
| 4 | Amount paid tile: sum over the orders in view | amount |
| 5 | Orders table, newest first | order_id, customer_id, order_date, amount |
| 6 | Footer: source table, row count, and time of the extract | - |

## States

| State | Shows |
| --- | --- |
| empty | "No orders match these filters" and a way to clear the filters |
| loading | Placeholder rows; the tiles show a dash |
| error | The message and a retry action; the time of the last good extract stays visible |
| stale | A banner when the extract is more than a day old |
