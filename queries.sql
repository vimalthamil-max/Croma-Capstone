
-- Query 1: Channel performance
-- Total revenue, orders, discount rate and revenue per order/week.

WITH source_summary AS (
    SELECT
        source,
        COUNT(*) AS kept_rows,
        SUM(net_inr) AS net_revenue_inr,
        SUM(gross_inr) AS gross_revenue_inr,
        SUM(discount_inr) AS total_discount_inr,
        COUNT(DISTINCT order_id) AS distinct_orders,
        COUNT(DISTINCT week) AS active_weeks
    FROM clean_sales
    GROUP BY source
)
SELECT
    source,
    kept_rows,
    net_revenue_inr,
    distinct_orders,
    ROUND(
        100.0 * total_discount_inr / NULLIF(gross_revenue_inr, 0), 1
    ) AS discount_rate_pct,
    ROUND(1.0 * net_revenue_inr / NULLIF(distinct_orders, 0)) AS net_per_order_inr,
    active_weeks,
    ROUND(1.0 * net_revenue_inr / NULLIF(active_weeks, 0)) AS net_per_active_week_inr
FROM source_summary
ORDER BY net_revenue_inr DESC;


-- Query 2: Weekly revenue by source
-- Useful for examining the Marketplace trend.

SELECT
    source,
    week,
    COUNT(*) AS kept_rows,
    SUM(net_inr) AS net_revenue_inr
FROM clean_sales
GROUP BY source, week
HAVING SUM(net_inr) > 0
ORDER BY source, week;


-- Query 3: Product category revenue
-- Only active products should be included.

SELECT
    p.category,
    SUM(s.net_inr) AS net_revenue_inr,
    COUNT(*) AS joined_sales_rows
FROM clean_sales AS s
JOIN products AS p
    ON s.sku = p.sku
WHERE p.active = 1
GROUP BY p.category
HAVING SUM(s.net_inr) > 0
ORDER BY net_revenue_inr DESC;


-- Query 4: Product join validation
-- Compare row counts before and after joining products.

SELECT
    (SELECT COUNT(*) FROM clean_sales) AS kept_rows,
    (
        SELECT COUNT(*)
        FROM clean_sales AS s
        JOIN products AS p
            ON s.sku = p.sku
        WHERE p.active = 1
    ) AS joined_active_only,
    (
        SELECT COUNT(*)
        FROM clean_sales AS s
        JOIN products AS p
            ON s.sku = p.sku
    ) AS joined_all_product_rows;
