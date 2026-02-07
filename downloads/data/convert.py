import duckdb

input_csv = "data/lds-scriptures.csv"
output_parquet = "data/lds-scriptures.parquet"

con = duckdb.connect()

con.execute(f"""
COPY (
  SELECT * FROM read_csv_auto('{input_csv}', header=true)
)
TO '{output_parquet}'
(FORMAT PARQUET, COMPRESSION ZSTD, ROW_GROUP_SIZE 100000, PARQUET_VERSION 'V2');
""")

con.close()

print(f"Wrote: {output_parquet}")
