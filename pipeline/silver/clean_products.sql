-- Silver: Clean Products
-- Validates price > 0, fills null categories with 'Uncategorized',
-- casts numeric fields.

SELECT
    CAST(product_id AS INT)             AS product_id,
    TRIM(product_name)                  AS product_name,
    COALESCE(TRIM(category), 'Uncategorized') AS category,
    CAST(price AS DECIMAL(10,2))        AS price,
    CAST(stock_quantity AS INT)         AS stock_quantity
FROM bronze_products
WHERE CAST(price AS DECIMAL(10,2)) > 0
