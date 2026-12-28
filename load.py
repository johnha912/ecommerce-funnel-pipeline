from pathlib import Path
import duckdb

# Anchor paths to the folder where load.py lives
BASE_DIR = Path(__file__).resolve().parent
db_path = BASE_DIR / "data" / "funnel.duckdb"
csv_path = BASE_DIR / "data" / "raw" / "events.csv"

con = duckdb.connect(str(db_path))

con.sql(f"""
    CREATE OR REPLACE TABLE raw_events AS
    SELECT * FROM read_csv('{csv_path.as_posix()}');
""")

# 1. Total row count
con.sql("SELECT COUNT(*) AS total_rows FROM raw_events").show()

# 2. Count per event
con.sql("""
    SELECT event, COUNT(*) AS event_count
    FROM raw_events
    GROUP BY event
    ORDER BY event_count DESC
""").show()

con.close()