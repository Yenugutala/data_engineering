-- Silver: Clean Orders
-- Deduplicates by order_id (keep first occurrence),
-- validates customer_id exists in silver_customers,
-- casts dates and normalizes status.

SELECT
    CAST(o.order_id AS INT)             AS order_id,
    CAST(o.customer_id AS INT)          AS customer_id,
    CAST(o.order_date AS DATE)          AS order_date,
    LOWER(TRIM(o.status))              AS status,
    TRIM(o.shipping_address)           AS shipping_address
FROM (
    SELECT *,
        ROW_NUMBER() OVER (
            PARTITION BY order_id
            ORDER BY order_date DESC
        ) AS rn
    FROM bronze_orders
) o
INNER JOIN silver_customers c
    ON CAST(o.customer_id AS INT) = c.customer_id
WHERE o.rn = 1
