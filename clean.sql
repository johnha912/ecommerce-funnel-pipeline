-- Exact duplicate rows are removed.
-- transactionid is NULL for view/addtocart events because no purchase
-- happened, so those NULLs are kept on purpose.
CREATE OR REPLACE TABLE clean_events AS
SELECT DISTINCT *
FROM raw_events;

SELECT
    (SELECT COUNT(*) FROM raw_events)   AS raw_rows,    -- expect 2,756,101
    (SELECT COUNT(*) FROM clean_events) AS clean_rows,  -- expect 2,755,641
    (SELECT COUNT(*) FROM clean_events
     WHERE event = 'transaction' AND transactionid IS NULL) AS bad_transactions;