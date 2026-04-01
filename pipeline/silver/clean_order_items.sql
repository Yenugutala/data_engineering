-- Silver: Clean Order Items
-- Validates foreign keys against silver_orders and silver_products,
-- computes line_total = quantity * unit_price.

SELECT
    CAST(oi.order_item_id AS INT)       AS order_item_id,
    CAST(oi.order_id AS INT)            AS order_id,
    CAST(oi.product_id AS INT)          AS product_id,
    CAST(oi.quantity AS INT)            AS quantity,
    CAST(oi.unit_price AS DECIMAL(10,2)) AS unit_price,
    CAST(oi.quantity AS INT) * CAST(oi.unit_price AS DECIMAL(10,2)) AS line_total
FROM bronze_order_items oi
INNER JOIN silver_orders o
    ON CAST(oi.order_id AS INT) = o.order_id
INNER JOIN silver_products p
    ON CAST(oi.product_id AS INT) = p.product_id
WHERE CAST(oi.quantity AS INT) > 0
