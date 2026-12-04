
-- PRDA-01: Startup Profit Analysis
-- Database: profit_analysis
-- Table: startup

USE profit_analysis;

-- 1. Check available tables
SHOW TABLES;

-- 2. Count total startup records
SELECT COUNT(*) AS total_records
FROM startup;

-- 3. Check table structure
DESCRIBE startup;

-- 4. View first 10 records
SELECT *
FROM startup
LIMIT 10;

-- 5. Check available states
SELECT DISTINCT state
FROM startup
ORDER BY state;

-- 6. State-wise profit analysis
SELECT
    state,
    COUNT(*) AS total_startups,
    ROUND(AVG(profit), 2) AS average_profit,
    ROUND(SUM(profit), 2) AS total_profit
FROM startup
GROUP BY state
ORDER BY average_profit DESC;

-- 7. Calculate total expenditure
SELECT
    ROUND(SUM(rd_spend), 2) AS total_rd_spend,
    ROUND(SUM(administration), 2) AS total_administration,
    ROUND(SUM(marketing_spend), 2) AS total_marketing_spend
FROM startup;

-- 8. Overall profit analysis
SELECT
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND(AVG(profit), 2) AS average_profit,
    ROUND(MAX(profit), 2) AS highest_profit,
    ROUND(MIN(profit), 2) AS lowest_profit
FROM startup;

-- 9. Top 5 most profitable startups
SELECT
    state,
    rd_spend,
    administration,
    marketing_spend,
    profit
FROM startup
ORDER BY profit DESC
LIMIT 5;

-- 10. Check missing values
SELECT
    COUNT(*) AS total_records,
    SUM(rd_spend IS NULL) AS missing_rd_spend,
    SUM(administration IS NULL) AS missing_administration,
    SUM(marketing_spend IS NULL) AS missing_marketing_spend,
    SUM(state IS NULL) AS missing_state,
    SUM(profit IS NULL) AS missing_profit
FROM startup;

-- 11. Check exact duplicate records
SELECT
    rd_spend,
    administration,
    marketing_spend,
    state,
    profit,
    COUNT(*) AS duplicate_count
FROM startup
GROUP BY
    rd_spend,
    administration,
    marketing_spend,
    state,
    profit
HAVING COUNT(*) > 1;

-- 12. Total profit by state
SELECT
    state,
    ROUND(SUM(profit), 2) AS total_profit
FROM startup
GROUP BY state
ORDER BY total_profit DESC;

-- 13. Compare average spending by state
SELECT
    state,
    ROUND(AVG(rd_spend), 2) AS avg_rd_spend,
    ROUND(AVG(administration), 2) AS avg_administration,
    ROUND(AVG(marketing_spend), 2) AS avg_marketing_spend,
    ROUND(AVG(profit), 2) AS avg_profit
FROM startup
GROUP BY state
ORDER BY state;

-- 14. Find startups earning above-average profit
SELECT
    state,
    rd_spend,
    administration,
    marketing_spend,
    profit
FROM startup
WHERE profit > (
    SELECT AVG(profit)
    FROM startup
)
ORDER BY profit DESC;
