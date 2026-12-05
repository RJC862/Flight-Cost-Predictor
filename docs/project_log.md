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
| Airline | Alaska Airlines | American Airlines | Delta Airlines |
| --- | --- | --- | --- |
| Route |  
| BOS-LAX | 189.0 | 219.0 | 274.0 |  
| EWR-SFO | 215.0 | 219.0 | 225.0 |
| LAS-LAX | 166.0 | 129.0 | 121.0 |
| LAX-ATL | 181.0 | 279.0 | 329.0 |
| LAX-IAH | 197.0 | 209.0 | 199.0 |
| MSP-ORD | 417.0 | 158.0 | 171.0 |
| SEA-LAX | 179.0 | 199.0 | 179.0 |

airline Southwest Airlines United Airlines  
route  
BOS-LAX 175.0 189.0  
EWR-SFO NaN 324.0  
LAS-LAX 116.0 116.0  
LAX-ATL 215.0 217.0  
LAX-IAH NaN 198.0  
MSP-ORD 99.0 158.0  
SEA-LAX 153.0 164.0

### Price by Stops

The number of stops does not affect the median, but greatly affects the price spread. You can generally expect flights to be priced similarly for more stops. The less stops there are, the more variability in pricing.

![Price by Stops](../images/price-by-stops.png)
