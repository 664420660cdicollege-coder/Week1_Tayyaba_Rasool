# AI Assistance Declaration
# AI Tool: ChatGPT (GPT-6.2)
# Date: December 10-11, 2026
# Purpose: API connectivity, JSON interpretation,
# Python code generation, troubleshooting and CSV export.
# AI provided code examples and implementation guidance.
# I manually executed and verified the API response,
# retrieved 100 trading records and confirmed CSV creation.
# Prompts: Refer to AI_Log.txt.

import requests
from getpass import getpass
api_key = getpass("Enter your Alpha Vantage API key: ")
url = "https://www.alphavantage.co/query"
params = {
    "function": "TIME_SERIES_DAILY",
    "symbol": "AAPL",
    "apikey": api_key,
    "outputsize": "compact",
    "datatype": "json"
}
response = requests.get(url, params=params, timeout=30)
response.raise_for_status()
data = response.json()

print("HTTP Status Code:", response.status_code)
print("Response fields:", list(data.keys()))
daily_data = data["Time Series (Daily)"]

print("Total trading days:", len(daily_data))

latest_date = max(daily_data)

print("Latest trading date:", latest_date)
print("Latest stock data:", daily_data[latest_date])
import pandas as pd

df = pd.DataFrame.from_dict(daily_data, orient="index")

df.columns = ["Open", "High", "Low", "Close", "Volume"]
df.index.name = "Date"

df = df.apply(pd.to_numeric)
df = df.sort_index()

print(df.head())
df.to_csv("data/raw/aapl_sample.csv")

print("CSV file saved successfully!")
print("Dataset shape:", df.shape)
