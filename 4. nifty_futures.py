from kiteconnect import KiteConnect
from datetime import datetime, timedelta
import pandas as pd

api_key="4yd9ye1008xxxxxxxxx"#censoring the api details for security reasons
access_token="lz2HNYwZXAbQ46GVNFRkQPxxxxxxxxxx"#censoring the api details for security reasons

kite = KiteConnect(api_key=api_key)
kite.set_access_token(access_token)

#defining data range for future contracts
END_DATE = datetime.now().date()          # date object
START_DATE = END_DATE - timedelta(days=100)

INTERVAL = "5minute"

#fetching nifty future contracts
print("Fetching instruments from Zerodha...")
instruments = kite.instruments("NFO")
inst_df = pd.DataFrame(instruments)

#sort by expiry
nifty_futures = inst_df[
    (inst_df["name"] == "NIFTY") &
    (inst_df["instrument_type"] == "FUT")
].sort_values("expiry")


all_data = []

for _, row in nifty_futures.iterrows():
    instrument_token = row["instrument_token"]
    expiry = row["expiry"]      

    # Skip contracts outside date range
    if expiry < START_DATE:
        continue

    if expiry > END_DATE + timedelta(days=30):
        break

    print(f"Fetching data for NIFTY FUT expiry: {expiry}")

    # Zerodha allows max 60 days per intraday request
    request_start_date = max(START_DATE, expiry - timedelta(days=60))
    request_end_date = min(END_DATE, expiry)

    from_date = datetime.combine(request_start_date, datetime.min.time())
    to_date = datetime.combine(request_end_date, datetime.max.time())

    try:
        data = kite.historical_data(
            instrument_token=instrument_token,
            from_date=from_date,
            to_date=to_date,
            interval=INTERVAL,
            oi=True
        )

        if data:
            df = pd.DataFrame(data)
            df["contract_expiry"] = expiry
            all_data.append(df)

    except Exception as e:
        print(f"Error fetching data for expiry {expiry}: {e}")

#saving to csv
if all_data:
    final_df = pd.concat(all_data, ignore_index=True)
    final_df.sort_values("date", inplace=True)

    final_df.to_csv(
        "nifty_futures_5min.csv",
        index=False
    )

    print("Data saved successfully")
else:
    print("No data fetched")