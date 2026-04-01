-- Gold: Customer Dimension (SCD Type 1 - overwrite)
-- Enriched customer profile with order summary stats.

SELECT
    c.customer_id,
    c.first_name,
    c.last_name,
    c.email,
    c.signup_date,
    c.country,
    COUNT(DISTINCT o.order_id)           AS total_orders,
    MIN(o.order_date)                    AS first_order_date,
    MAX(o.order_date)                    AS last_order_date
FROM silver_customers c
LEFT JOIN silver_orders o
    ON c.customer_id = o.customer_id
GROUP BY
    c.customer_id, c.first_name, c.last_name,
    c.email, c.signup_date, c.country
