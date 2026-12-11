import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent   # src/ -> project root
SAMPLE_PATH = PROJECT_ROOT / "data" / "sample" / "sample_flights.parquet"

SCHEMA = {
    "observed_date": "datetime64[us]",
    "departure_date": "datetime64[us]",
    "departure_time": "datetime64[us]",
    "route": "string",
    "price": "float64",
    "airline":"category",
    "stops": "int8",
    "duration_min": "float32",
    "origin": "category",
    "dest": "category",
    "itinerary_id": "string",
    "days_before_departure": "int16",
    "dep_month": "int8",
    "dep_dow": "int8",
    "dep_hour": "int8"
}

COLUMN_MAP = {
    "search_date": "observed_date",
    "destination": "dest",
    "duration_minutes": "duration_min",
    "price_usd": "price"
}

# Loads a dataframe with only the necessary columns
def load_flights(path: str) -> pd.DataFrame:
    df = pd.read_parquet(path)
    df = df.rename(columns=COLUMN_MAP)

    df["departure_date"] = pd.to_datetime(df["departure_date"], format="%Y-%m-%d %H:%M:%S")
    df["observed_date"] = pd.to_datetime(df["observed_date"], format="%Y-%m-%d %H:%M:%S")
    df["departure_time"] = pd.to_datetime(df["departure_time"], format="%H:%M")

    df["dep_month"] = df["departure_date"].dt.month
    df["dep_dow"] = df["departure_date"].dt.day_of_week
    df["dep_hour"] = df["departure_time"].dt.hour

    df = df[list(SCHEMA)].astype(SCHEMA)

    return df


df = load_flights(SAMPLE_PATH)

N = 7
FLIGHT_KEY = ["route", "airline", "departure_date", "departure_time", "itinerary_id"]

# one row per flight per observed day, keeping all columns
df = (df.sort_values(FLIGHT_KEY + ["observed_date", "price"]))

g = df.groupby(FLIGHT_KEY, sort=False)

# mean of the next 7 observed prices, excluding today
future = pd.concat([g["price"].shift(-k) for k in range(1, N + 1)], axis=1)
df["future_mean"] = future.mean(axis=1, skipna=False)   # NaN if any day is missing

# make sure the window really spans all 7 days with no gaps
window_end = g["observed_date"].shift(-N)
valid = window_end == df["observed_date"] + pd.Timedelta(days=N)
df.loc[~valid, "future_mean"] = float("nan")

df["target"] = df["future_mean"] - df["price"]   # negative = waiting is cheaper
df = df.dropna(subset=["target"])

counts = df.groupby(FLIGHT_KEY, observed=True).size()
key = counts[counts >= 15].index[0]

# split the data at August 1, 2026
# The target looks ahead 7 days to calculate the mean price over the next week
# so, drop the 7 observation days before August.
train_df = df[df["observed_date"] < "2026-07-25"] # ~ 3.9 million rows
val_df = df[df["observed_date"] >= "2026-08-1"] # ~ 1.8 million rows


train_inputs = ["days_before_departure", "dep_month", "route", "airline", "price",
                   "stops", "duration_min", "dep_hour"]
