-- Run after the notebook creates outputs/retail.sqlite.
-- SQLite: the fact table includes only eligible sales/cancellation records
-- for the 12 complete months.

-- 1. Monthly gross sales, cancellation value and net merchandise value.
SELECT month,
       ROUND(SUM(gross_gbp), 2) AS gross_gbp,
       ROUND(SUM(cancel_gbp), 2) AS cancellation_gbp,
       ROUND(SUM(gross_gbp) - SUM(cancel_gbp), 2) AS net_gbp,
       ROUND(100.0 * SUM(cancel_gbp) / NULLIF(SUM(gross_gbp), 0), 2)
           AS cancellation_value_pct
FROM transactions
GROUP BY month
ORDER BY month;

-- 2. Top 10 country markets by gross merchandise sales.
SELECT country,
       ROUND(SUM(gross_gbp), 2) AS gross_gbp,
       COUNT(DISTINCT CASE WHEN gross_gbp > 0 THEN invoice_no END) AS orders
FROM transactions
GROUP BY country
ORDER BY gross_gbp DESC
LIMIT 10;

-- 3. Repeat purchase behavior for identified customers.
WITH customer_orders AS (
    SELECT customer_id, COUNT(DISTINCT invoice_no) AS orders
    FROM transactions
    WHERE gross_gbp > 0 AND customer_id IS NOT NULL
    GROUP BY customer_id
)
SELECT COUNT(*) AS identified_customers,
       SUM(CASE WHEN orders > 1 THEN 1 ELSE 0 END) AS repeat_customers,
       ROUND(100.0 * SUM(CASE WHEN orders > 1 THEN 1 ELSE 0 END)
             / COUNT(*), 2) AS repeat_customer_pct
FROM customer_orders;
