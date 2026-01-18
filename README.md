# klypto-project

This file contains all the files of a machine learning project of klypto where i have used zerodha kite paid api for extracting historical data and done data clening procedure.

kitelogin.py and test_kite.py are 2 files where i have logged into the kite account using api key and request key and generated access token for working on the api.
nifty_50_spot and nifty_futures are 2 files used to extract the past data in a csv file the data is of past 100 days as there is a limitation of 100 days in the kite api.

then that data is cleaned of missing values and outliers using iqr and dropna.

then the files are merged into 1 csv based on timestamps.
