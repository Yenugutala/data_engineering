-- Gold KPI: Customer Lifetime Value
-- Total spend per customer, ordered by value.

SELECT
    c.customer_id,
    c.first_name || ' ' || c.last_name  AS customer_name,
    c.country,
    c.signup_date,
    COUNT(DISTINCT o.order_id)           AS total_orders,
    SUM(oi.line_total)                   AS lifetime_value,
    AVG(oi.line_total)                   AS avg_order_value,
    DATEDIFF(MAX(o.order_date), c.signup_date) AS days_as_customer
FROM silver_customers c
JOIN silver_orders o       ON c.customer_id = o.customer_id
JOIN silver_order_items oi ON o.order_id = oi.order_id
WHERE o.status = 'completed'
GROUP BY
    c.customer_id, c.first_name, c.last_name,
    c.country, c.signup_date
ORDER BY lifetime_value DESC
