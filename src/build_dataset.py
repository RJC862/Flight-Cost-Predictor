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

df = (df.sort_values(FLIGHT_KEY + ["observed_date", "price"]))

g = df.groupby(FLIGHT_KEY, sort=False)

# calculate targets
# The mean percentage change over the next seven days
future = pd.concat([g["price"].shift(-k) for k in range(1, N + 1)], axis=1)
df["future_mean"] = future.mean(axis=1, skipna=False)

df["target"] = df["future_mean"] - df["price"]

counts = df.groupby(FLIGHT_KEY, observed=True).size()
key = counts[counts >= 15].index[0]

# seven days are dropped from the training and validation splits so target calculations don't
# reach into other splits
train_df = df[df["observed_date"] < "2026-07-25"] # March 17 - July 31
val_df = df["2026-08-01" <= df["observed_date"] < "2026-08-25"] # August
test_df = df["2026-09-01" <= df["observed_date"] <= "2026-09-30"] # September


train_inputs = ["days_before_departure", "dep_month", "route", "airline", "price",
                   "stops", "duration_min", "dep_hour"]

X = df[train_inputs]
Y = df["target"]
