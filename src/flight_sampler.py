import pandas as pd
import duckdb

flight_prices = pd.read_parquet("data/raw/flight_prices.parquet")

print("Data loaded successfully.")

# Data format check

flight_prices.sample(5)

# choose 7 routes with varying features such as distance, competition, stops, etc.


routes = ["MSP-ORD", "LAS-LAX", "LAX-IAH", "LAX-ATL", "EWR-SFO", "SEA-LAX", "BOS-LAX"]

duckdb.sql(f"""COPY (
            SELECT * 
            FROM 'data/raw/flight_prices.parquet' 
            WHERE route IN ({", ".join(repr(r) for r in routes)})
            ) TO 'data/sample/sample_flights.parquet' (FORMAT parquet)
            """)