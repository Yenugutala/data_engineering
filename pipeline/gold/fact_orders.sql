-- Gold: Fact Orders
-- Denormalized order fact table joining orders + items + products + customers.

SELECT
    o.order_id,
    o.customer_id,
    c.first_name || ' ' || c.last_name  AS customer_name,
    c.country                            AS customer_country,
    o.order_date,
    o.status,
    oi.order_item_id,
    oi.product_id,
    p.product_name,
    p.category                           AS product_category,
    oi.quantity,
    oi.unit_price,
    oi.line_total
FROM silver_orders o
JOIN silver_order_items oi ON o.order_id = oi.order_id
JOIN silver_customers c    ON o.customer_id = c.customer_id
JOIN silver_products p     ON oi.product_id = p.product_id
