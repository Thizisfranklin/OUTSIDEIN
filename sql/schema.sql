CREATE UNIQUE INDEX IF NOT EXISTS ix_corporate ON corporate(company,quarter);
CREATE UNIQUE INDEX IF NOT EXISTS ix_pageviews ON pageviews(article,month);
CREATE UNIQUE INDEX IF NOT EXISTS ix_replay ON forecasts(quarter,h,alt_lag_days,model);
CREATE INDEX IF NOT EXISTS ix_avail ON corporate(available_date);
CREATE VIEW IF NOT EXISTS final_metrics AS SELECT * FROM metrics WHERE phase='final';
CREATE VIEW IF NOT EXISTS primary_replay AS SELECT quarter,cutoff,anchor_quarter,anchor_m,model,pred_m,lo_m,hi_m,phase FROM forecasts WHERE h=1 AND alt_lag_days=7;
