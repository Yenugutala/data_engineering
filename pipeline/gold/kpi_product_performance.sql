-- Gold KPI: Product Performance
-- Sales ranking by category and product.

SELECT
    p.category,
    p.product_id,
    p.product_name,
    p.price                              AS unit_price,
    SUM(oi.quantity)                     AS total_units_sold,
    SUM(oi.line_total)                   AS total_revenue,
    RANK() OVER (
        PARTITION BY p.category
        ORDER BY SUM(oi.line_total) DESC
    )                                    AS category_rank
FROM silver_products p
JOIN silver_order_items oi ON p.product_id = oi.product_id
JOIN silver_orders o       ON oi.order_id = o.order_id
WHERE o.status = 'completed'
GROUP BY
    p.category, p.product_id, p.product_name, p.price
ORDER BY p.category, category_rank
