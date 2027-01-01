SELECT 
    timestamp, 
    visitorid,
    event,
    itemid, 
    transactionid,
    COUNT(*) AS duplicate_count
FROM raw_events
GROUP BY timestamp, visitorid, event, itemid, transactionid
HAVING COUNT(*) > 1;
