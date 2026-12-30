-- Example: available corporate outcomes only, anchored to simulated blackout.
SELECT c.quarter,c.members_m,c.revenue_usd_m,c.available_date,c.source
FROM corporate c
JOIN (SELECT DISTINCT cutoff,anchor_quarter FROM forecasts WHERE quarter='2024Q4' AND h=2 AND alt_lag_days=7) r
ON c.available_date < r.cutoff AND c.quarter<=r.anchor_quarter
ORDER BY c.quarter;

-- Final matched MAE with publication lag sensitivity.
SELECT h,lag_days,model,n,ROUND(MAE_m,2) AS mae_m,ROUND(coverage*100,1) AS coverage_pct
FROM final_metrics ORDER BY h,lag_days,MAE_m;
