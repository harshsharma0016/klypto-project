from kiteconnect import KiteConnect
from datetime import datetime, timedelta
import pandas as pd

api_key="4yd9ye100xxxxxxxxxx"#censoring the api details for security reasons
access_token="lz2HNYwZXAbQ46GVNFRkQxxxxxxxxxxx"#censoring the api details for security reasons

kite = KiteConnect(api_key=api_key)
kite.set_access_token(access_token)

NIFTY_TOKEN = 256265

# 4. Date range (last 30 days for safety)
to_date = datetime.now()
from_date = to_date - timedelta(days=100
)

# 5. Fetch historical data (5-minute candles)
data = kite.historical_data(
    NIFTY_TOKEN,
    from_date,
    to_date,
    interval="5minute"
)

df = pd.DataFrame(data)
df.to_csv("nifty_5min_data.csv", index=False)


print("✅ Data saved successfully as nifty_spot_5min.csv")
print(df.head())