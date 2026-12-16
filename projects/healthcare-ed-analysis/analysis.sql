-- SQLite: compare annual figures reported directly by Socialstyrelsen.
-- No averaging medians. Match the same year, age group and scope.
WITH sweden AS (
  SELECT year, visits, median_wait_min, p90_wait_min, median_stay_min, p90_stay_min
  FROM ed WHERE period_type = 'annual' AND area = 'Sweden'
),
vgr AS (
  SELECT year, visits, median_wait_min, p90_wait_min, median_stay_min, p90_stay_min
  FROM ed WHERE period_type = 'annual' AND area = 'Västra Götaland'
)
SELECT vgr.year, vgr.visits AS vgr_visits, sweden.visits AS sweden_visits,
       vgr.median_wait_min AS vgr_median_wait,
       sweden.median_wait_min AS sweden_median_wait,
       vgr.median_wait_min - sweden.median_wait_min AS median_wait_gap,
       vgr.p90_wait_min - sweden.p90_wait_min AS p90_wait_gap,
       vgr.median_stay_min - sweden.median_stay_min AS median_stay_gap,
       vgr.p90_stay_min - sweden.p90_stay_min AS p90_stay_gap
FROM vgr JOIN sweden ON vgr.year = sweden.year
ORDER BY vgr.year;
