# Kaggle Dataset Source

<a href="https://www.kaggle.com/datasets/pooyanayebi/airfare-time-machine-us-flight-prices" target="_blank" rel="noopener noreferrer">Airfair Time Machine (Kaggle)</a>

# About the Dataset

The dataset source page has much information about the data itself, such as obtainment methods, data scope, a rough summary/analysis, etc.

The most important fact was the pure size of the dataset, with ~38.5 million rows of data across a year of flight data. The columns were also essential, including observation dates, departure dates, itinerary IDs, airlines, routes, and exact prices in USD. Other datasets, including more popular ones, were often lacking in the precision I desired. Although this dataset may be less popular than others, I found it to be organized and professional with exactly the data I needed.

# Sampling the data

Instead of using all 38 million rows of data, I chose 7 routes with a wide range of attributes. These attributes include popularity, distance, airline, location, price, and turnover flights. I manually chose these routes simply by looking through the [routes.csv](../data/raw/flights.csv) file. The variability in attributes offers a better representation of the relationship between ticket prices and various attributes.

Sampling code:

```python
routes = ["MSP-ORD", "LAS-LAX", "LAX-IAH", "LAX-ATL", "EWR-SFO", "SEA-LAX", "BOS-LAX"]

duckdb.sql(f"""COPY (
            SELECT *
            FROM 'data/raw/flight_prices.parquet'
            WHERE route IN ({", ".join(repr(r) for r in routes)})
            ) TO 'data/sample/sample_flights.parquet' (FORMAT parquet)
            """)
```

This produced ~ 5 million rows of useable data.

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

# EDA results

## Price distribution

Price follows a mostly log normal distribution, even when plotting price by route. The distribution is also very dense around the mean, which may be attributed to the fact that only 7 routes are used, and larger airlines cover many routes, which may influence the distribution to overrepresent ticket prices. This effect is exacerbated for less popular routes such as MSP-ORD, where there is a noticeable spike at the mean.
![Price distributions](../images/price-distribution-overall.png)
![](../images/route-price-distribution.png)

## Price vs Attribute and Price by Attribute - Relational plots

### Price vs Days before Departure

The overall relationship is quite clear: The closer we get to the departure date, the more precipitous the price growth. However, this description does not tell the whole story.

Observe that in some cases, the price may drop severely within the 2 month before departure range. In other cases, there are steep drops in price only for a few days. Some also have relatively steady increases in price.

For now, the cause is unclear. Some routes are popular with stable prices, others are not so popular but still with a steady increase in price. This is where the problem statement of this project lies.

Note: I did include a density view of the median price vs days before departure in the notebook but it's ugly and not really useful so I will pretend it does not exist.

![Price vs Days Before Departure](../images/price-vs-dbd.png)
![](../images/route-price-vs-dbd.png)

### Price by Airline

The top five airlines were used. We can see that there are a few notable outliers, which is why median is used when plotting relational data. Each airline also keeps their ticket prices within a clear range, with Southwest Airlines being the cheapest by median. This indicates generally how each airline prices their tickets relative to other airlines.

![Price by Airline](../images/price-by-airlines.png)

### Price by Route x Airline

Here we see the exact numbers that we can connect back to the box and whisker plot for price by airline. Perhaps the reason Southwest Airlines had the smallest median was because it doesn't cover 2 of the routes in the sample. Thus, Southwest Airlines is underrepresented in the sample data. However, for the routes that Southwest does cover, it by far beats all other airlines on price and affordability.

Looking at the data, United Airlines consistently offers the next lowest prices, which also lines up with my experience. Alaska, Delta, and American have competitive prices as well, but also have outliers and generally higher prices.

Median price by route x airline:
| | Airline | Alaska Airlines | American Airlines | Delta Airlines | Southwest Airlines | United Airlines |
| --- | --- | --- | --- | --- | --- | --- |
| Route |  
| BOS-LAX | | 189.0 | 219.0 | 274.0 | 175.0 | 189.0 |
| EWR-SFO | | 215.0 | 219.0 | 225.0 | NaN | 324.0 |
| LAS-LAX | | 166.0 | 129.0 | 121.0 | 116.0 | 116.0 |
| LAX-ATL | | 181.0 | 279.0 | 329.0 | 215.0 | 217.0 |
| LAX-IAH | | 197.0 | 209.0 | 199.0 | NaN | 198.0 |
| MSP-ORD | | 417.0 | 158.0 | 171.0 | 99.0 | 158.0 |
| SEA-LAX | | 179.0 | 199.0 | 179.0 | 153.0 | 164.0 |

### Price by Stops

The number of stops does not affect the median, but greatly affects the price spread. You can generally expect flights to be priced similarly for more stops. The less stops there are, the more variability in pricing.

![Price by Stops](../images/price-by-stops.png)

### Seasonality

![Price by departure day/month - Median](../images/price-by-dep-day.png)

![Price by departure day/month - Mean](../images/price-by-dep-day-mean.png)

Clearly, Sunday tends to be the most expensive departure day and Tuesday is the cheapest. This could be the price of convenience, giving travelers a whole business week to do whatever they are traveling for. This hypothesis is backed up by the fact that Monday and Friday are nearly tied for the second most expensive days for departure. Each of these choices gives travelers a full business week to attend to whatever requires their presence.

As for the months, the summer months are more expensive, with the following fall months being the cheapest. The most natural reasoning for this may be that the summer is prime time for travel. Higher demand leads to higher pricing etc. etc.
The fall months are cheaper because school is starting, meaning less traveling for families. The cost gradually rises, matching the summer months around Christmas time, another prime time for traveling.

I included both the median and mean distributions to show that the prices are quite evenly dispersed, with the mean and median sharing very similar shapes. This indicates that there are not many outliers or unexpected values present, meaning the relationship shown is reliable and generally correct.

### Price by Trajectory

![Price by Trajectory](../images/price-by-trajectory.png)

Trajectory or 'flight' is described by route, airline, departure date, departure time, and itinerary id. Seven individual flights were chosen.

Most of the prices fluctate heavily, with a couple exceptions. Clearly, the intial price distribution plot did not show the full picture. However, it's still generally true that prices increase dramatically around a month before the departure date. During this period of increase, though, there is still heavy fluctuation, as seen by the green and orange lines.

It could be possible that these fluctuations are caused by people canceling flights and the airline's supply of seats. As for the fluctation before the final month, I'm not entirely sure. It could be the airline adjusting prices to beat competition, or simply to match measured demand at that point in time. If many people are buying a ticket for that flight, it may be smarter to increase the price. Otherwise, making the flight cheaper will encourage people to book with that airline.
