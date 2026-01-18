from kiteconnect import KiteConnect

api_key = "4yd9ye10xxxxxxxxx" #censoring the api details for security reasons

access_token = "AhIVCGRIwCWUxccwZ1PzDYxxxxxxxxx"#censoring the api details for security reasons

kite = KiteConnect(api_key=api_key)

kite.set_access_token(access_token)


profile = kite.profile()

print("Profile information:\n")

for key, value in profile.items():
    print(f"{key}: {value}")