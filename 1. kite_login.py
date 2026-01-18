from kiteconnect import KiteConnect

api_key = "4yd9ye10xxxxxxxxxx"#censoring the api details for security reasons
api_secret = "s8u91b7c2yhfvoyxxs8pudxxxxxxxxxx"#censoring the api details for security reasons

kite = KiteConnect(api_key=api_key)

# Paste request_token you copied
request_token = "xv3x8tHZ75bdQb05o9snYxxxxxxxxx"#censoring the api details for security reasons

# Generate session
data = kite.generate_session(request_token, api_secret=api_secret)

# Set access token
kite.set_access_token(data["access_token"])

print("Login successful")
print("Access Token:", data["access_token"])

