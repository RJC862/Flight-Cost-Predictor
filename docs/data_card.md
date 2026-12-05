# Kaggle Dataset Source

<a href="https://www.kaggle.com/datasets/pooyanayebi/airfare-time-machine-us-flight-prices" target="_blank" rel="noopener noreferrer">Airfaire Time Machine (Kaggle)</a>

# About the Dataset

The dataset source page has much information about the data itself, such as obtainment methods, data scope, a rough summary/analysis, etc.

The most important fact was the pure size of the dataset, with ~38.5 million rows of data across a year of flight data. The columns were also essential, including observation dates, departure dates, itinerary IDs, airlines, routes, and exact prices in USD. Other datasets, including more popular ones, were often lacking in the precision I desired. Although this dataset may be less popular than others, I found it to be organized and professional with exactly the data I needed.

# Sampling the data

Instead of using all 38 million rows of data, I chose 7 routes with a wide range of attributes. These attributes include popularity, distance, airline, location, price, and turnover flights. I manually chose these routes simply by looking through the [routes.csv](../data/raw/flights.csv) file. The variability in attributes offers a better representation of the relationship between ticket prices and various attributes.

Sampling code:

```python
routes = ["MSP-ORD", "LAS-LAX", "LAX-IAH", "LAX-ATL", "EWR-SFO", "SEA-LAX", "BOS-LAX"]

duckdb.sql(f"""COPY (
SELECT \*
FROM 'dataset/flight_prices.parquet'
WHERE route IN ({", ".join(repr(r) for r in routes)})
) TO 'training-data/sample_flights.parquet' (FORMAT parquet)
""")
```

This produced ~500k rows of useable data.

# Schema

The most important identifying information was chosen for the purpose of plotting relationships between price and attribute. A bullet point list is provided below:

- "observed_date"
- "departure_date"
- "departure_time"
- "route"
- "price"
- "airline"
- "stops"
- "duration_min"
- "origin"
- "dest"
- "itinerary_id"
- "days_before_departure"
- "dep_month"
- "dep_dow"
- "dep_hour"

The Pandas dataframe was created from the previous flight samples according to this schema.
Later, the 500k row sample was sampled into 50k rows, which made plotting relationships and distributions faster while preserving accuracy.

# Data Validation Results

The dataset was precleaned by the authors, but I double checked anyway and found no significant bad data points or errors.
