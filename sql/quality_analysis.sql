-- Manufacturing & PCB Quality Analytics
-- SQLite. Import data/pcb_test_results.csv as table pcb_test_results.

-- 1. Overall quality KPIs
SELECT COUNT(*) AS boards_tested,
       SUM(CASE WHEN result = 'Pass' THEN 1 ELSE 0 END) AS passed,
       SUM(CASE WHEN result = 'Fail' THEN 1 ELSE 0 END) AS failed,
       ROUND(100.0 * SUM(CASE WHEN result = 'Pass' THEN 1 ELSE 0 END) / COUNT(*), 2)
         AS first_pass_yield_percent,
       ROUND(100.0 * SUM(CASE WHEN result = 'Fail' THEN 1 ELSE 0 END) / COUNT(*), 2)
         AS defect_rate_percent
FROM pcb_test_results;

-- 2. Defect Pareto table
SELECT defect_type, COUNT(*) AS defect_count,
       ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 2) AS defect_share_percent
FROM pcb_test_results
WHERE result = 'Fail'
GROUP BY defect_type
ORDER BY defect_count DESC;

-- 3. Failure rate by production line
SELECT production_line, COUNT(*) AS boards_tested,
       SUM(CASE WHEN result = 'Fail' THEN 1 ELSE 0 END) AS failures,
       ROUND(100.0 * SUM(CASE WHEN result = 'Fail' THEN 1 ELSE 0 END) / COUNT(*), 2)
         AS failure_rate_percent
FROM pcb_test_results
GROUP BY production_line
ORDER BY failure_rate_percent DESC;

-- 4. Failure rate by shift
SELECT shift, COUNT(*) AS boards_tested,
       ROUND(100.0 * SUM(CASE WHEN result = 'Fail' THEN 1 ELSE 0 END) / COUNT(*), 2)
         AS failure_rate_percent
FROM pcb_test_results
GROUP BY shift
ORDER BY failure_rate_percent DESC;

-- 5. Rework rate by defect type
SELECT defect_type, COUNT(*) AS failed_boards,
       SUM(rework_required) AS reworked_boards,
       ROUND(100.0 * SUM(rework_required) / COUNT(*), 2) AS rework_percent
FROM pcb_test_results
WHERE result = 'Fail'
GROUP BY defect_type
ORDER BY rework_percent DESC;

-- 6. Test cycle time by board model
SELECT board_model, ROUND(AVG(cycle_time_seconds), 2) AS avg_cycle_seconds,
       MIN(cycle_time_seconds) AS min_cycle_seconds,
       MAX(cycle_time_seconds) AS max_cycle_seconds
FROM pcb_test_results
GROUP BY board_model
ORDER BY avg_cycle_seconds DESC;

-- 7. Monthly yield trend
SELECT strftime('%Y-%m', test_date) AS test_month,
       COUNT(*) AS boards_tested,
       ROUND(100.0 * SUM(CASE WHEN result = 'Pass' THEN 1 ELSE 0 END) / COUNT(*), 2)
         AS first_pass_yield_percent
FROM pcb_test_results
GROUP BY test_month
ORDER BY test_month;

-- 8. Rank production lines by failure rate using a CTE and window function
WITH line_kpis AS (
  SELECT production_line,
         1.0 * SUM(CASE WHEN result = 'Fail' THEN 1 ELSE 0 END) / COUNT(*) AS failure_rate
  FROM pcb_test_results GROUP BY production_line
)
SELECT production_line, ROUND(100 * failure_rate, 2) AS failure_rate_percent,
       DENSE_RANK() OVER (ORDER BY failure_rate DESC) AS failure_rank
FROM line_kpis ORDER BY failure_rank;
