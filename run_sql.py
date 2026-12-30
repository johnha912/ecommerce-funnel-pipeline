import sys
import duckdb

sql_file = sys.argv[1]
con = duckdb.connect("data/funnel.duckdb")

with open(sql_file) as f:
    query = f.read()

result = con.sql(query)
if result is not None:
    result.show()

con.close()