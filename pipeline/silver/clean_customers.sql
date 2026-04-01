-- Silver: Clean Customers
-- Deduplicates by customer_id (keep latest by signup_date),
-- trims whitespace, casts types, filters null emails.

SELECT
    CAST(customer_id AS INT)            AS customer_id,
    TRIM(first_name)                    AS first_name,
    TRIM(last_name)                     AS last_name,
    LOWER(TRIM(email))                  AS email,
    CAST(signup_date AS DATE)           AS signup_date,
    UPPER(TRIM(country))               AS country
FROM (
    SELECT *,
        ROW_NUMBER() OVER (
            PARTITION BY customer_id
            ORDER BY signup_date DESC
        ) AS rn
    FROM bronze_customers
)
WHERE rn = 1
  AND email IS NOT NULL
  AND TRIM(email) != ''
