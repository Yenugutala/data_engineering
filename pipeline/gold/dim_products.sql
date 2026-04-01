-- Gold: Product Dimension
-- Product master with sales metrics.

SELECT
    p.product_id,
    p.product_name,
    p.category,
    p.price                              AS current_price,
    p.stock_quantity,
    COALESCE(SUM(oi.quantity), 0)        AS total_units_sold,
    COALESCE(SUM(oi.line_total), 0)      AS total_revenue
FROM silver_products p
LEFT JOIN silver_order_items oi
    ON p.product_id = oi.product_id
GROUP BY
    p.product_id, p.product_name, p.category,
    p.price, p.stock_quantity
