SELECT
    CAST(epoch_ms(timestamp) AS DATE) AS day,
    event,
    COUNT(*) AS event_count
FROM raw_events
GROUP BY day, event
ORDER BY day, event;