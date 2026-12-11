
-- ============================================================
-- PESAPAP GROWTH ANALYTICS
-- SQL ANALYSIS QUERIES
-- Database: database/pesapap.db
-- Track: B - Fintech and Mobile Money
-- ============================================================

-- QUERY 1: Overall transaction performance
-- Purpose: Calculate total transaction volume, value and average.
SELECT
    COUNT(*) AS total_transactions,
    ROUND(SUM(amount), 2) AS total_transaction_value,
    ROUND(AVG(amount), 2) AS average_transaction_value
FROM transactions;


-- QUERY 2: Product performance using GROUP BY and HAVING
-- Purpose: Identify products with at least 100 transactions.
SELECT
    product,
    COUNT(*) AS transaction_count,
    ROUND(SUM(amount), 2) AS total_value,
    ROUND(AVG(amount), 2) AS average_value
FROM transactions
GROUP BY product
HAVING COUNT(*) >= 100
ORDER BY total_value DESC;


-- QUERY 3: County performance using INNER JOIN
-- Purpose: Compare transaction activity across counties.
SELECT
    u.county,
    COUNT(t.txn_id) AS transaction_count,
    ROUND(SUM(t.amount), 2) AS total_transaction_value,
    COUNT(DISTINCT u.user_id) AS active_customers
FROM users AS u
INNER JOIN transactions AS t
    ON u.user_id = t.user_id
GROUP BY u.county
ORDER BY total_transaction_value DESC;


-- QUERY 4: Customer transaction frequency
-- Purpose: Identify customers with the highest transaction activity.
SELECT
    u.user_id,
    u.county,
    u.acquisition_channel,
    COUNT(t.txn_id) AS transaction_count,
    ROUND(SUM(t.amount), 2) AS total_spend
FROM users AS u
INNER JOIN transactions AS t
    ON u.user_id = t.user_id
GROUP BY
    u.user_id,
    u.county,
    u.acquisition_channel
ORDER BY transaction_count DESC
LIMIT 20;


-- QUERY 5: Monthly transaction trends
-- Purpose: Examine monthly transaction volume and value.
SELECT
    strftime('%Y-%m', txn_date) AS transaction_month,
    COUNT(*) AS transaction_count,
    ROUND(SUM(amount), 2) AS monthly_transaction_value,
    ROUND(AVG(amount), 2) AS average_transaction_value
FROM transactions
GROUP BY strftime('%Y-%m', txn_date)
ORDER BY transaction_month;


-- QUERY 6: Customer ranking using a window function
-- Purpose: Rank customers by total transaction value.
WITH customer_spending AS (
    SELECT
        user_id,
        COUNT(*) AS transaction_count,
        SUM(amount) AS total_spend
    FROM transactions
    GROUP BY user_id
)
SELECT
    user_id,
    transaction_count,
    ROUND(total_spend, 2) AS total_spend,
    RANK() OVER (
        ORDER BY total_spend DESC
    ) AS customer_rank
FROM customer_spending
ORDER BY customer_rank
LIMIT 20;


-- QUERY 7: Monthly cohort retention
-- Purpose: Calculate customer retention by first transaction month.
WITH first_transactions AS (
    SELECT
        user_id,
        MIN(date(txn_date, 'start of month')) AS cohort_month
    FROM transactions
    GROUP BY user_id
),
customer_activity AS (
    SELECT DISTINCT
        t.user_id,
        f.cohort_month,
        date(t.txn_date, 'start of month') AS activity_month,
        (
            (CAST(strftime('%Y', t.txn_date) AS INTEGER)
             - CAST(strftime('%Y', f.cohort_month) AS INTEGER)) * 12
            +
            (CAST(strftime('%m', t.txn_date) AS INTEGER)
             - CAST(strftime('%m', f.cohort_month) AS INTEGER))
        ) AS cohort_index
    FROM transactions AS t
    INNER JOIN first_transactions AS f
        ON t.user_id = f.user_id
)
SELECT
    cohort_month,
    cohort_index,
    COUNT(DISTINCT user_id) AS retained_customers
FROM customer_activity
GROUP BY cohort_month, cohort_index
ORDER BY cohort_month, cohort_index;

-- QUERY 8: Month-over-month transaction growth using LAG()
-- Purpose: Compare monthly transaction value with the previous month.

WITH monthly_performance AS (
    SELECT
        strftime('%Y-%m', txn_date) AS transaction_month,
        SUM(amount) AS monthly_value
    FROM transactions
    GROUP BY strftime('%Y-%m', txn_date)
),
monthly_comparison AS (
    SELECT
        transaction_month,
        monthly_value,
        LAG(monthly_value) OVER (
            ORDER BY transaction_month
        ) AS previous_month_value
    FROM monthly_performance
)
SELECT
    transaction_month,
    ROUND(monthly_value, 2) AS monthly_value,
    ROUND(previous_month_value, 2) AS previous_month_value,
    ROUND(
        monthly_value - previous_month_value, 2
    ) AS value_change,
    CASE
        WHEN previous_month_value IS NULL THEN 'First Month'
        WHEN monthly_value > previous_month_value THEN 'Growth'
        WHEN monthly_value < previous_month_value THEN 'Decline'
        ELSE 'No Change'
    END AS growth_status
FROM monthly_comparison
ORDER BY transaction_month;


-- ============================================================
-- END OF SQL ANALYSIS QUERIES
-- ============================================================
