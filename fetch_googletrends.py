from pytrends.request import TrendReq

pytrends = TrendReq(hl="en-US", tz=300)

pytrends.build_payload(
    ["machine learning", "artificial intelligence", "neural network"],
    timeframe="2014-01-01 2026-10-01",
    geo="US",
)

df = pytrends.interest_over_time().reset_index()

df.to_csv("google_trends_raw.csv", index=False)
print("Saved google_trends_raw.csv!")
