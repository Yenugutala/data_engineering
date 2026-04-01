-- Gold KPI: Daily Revenue
-- Aggregated revenue by date for completed orders.

SELECT
    o.order_date,
    o.status,
    COUNT(DISTINCT o.order_id)           AS order_count,
    SUM(oi.line_total)                   AS daily_revenue,
    AVG(oi.line_total)                   AS avg_item_value
FROM silver_orders o
JOIN silver_order_items oi ON o.order_id = oi.order_id
WHERE o.status = 'completed'
GROUP BY o.order_date, o.status
ORDER BY o.order_date
