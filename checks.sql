SELECT
    (SELECT COUNT(*) FROM clean_events
     WHERE visitorid IS NULL) AS missing_visitors,
    (SELECT COUNT(*) FROM clean_events
     WHERE event IS NULL OR event NOT IN ('transaction', 'view', 'addtocart')) AS bad_events,
    (SELECT COUNT(*) FROM clean_events) - (SELECT COUNT(*) FROM (SELECT DISTINCT * FROM clean_events)) AS duplicate_rows;