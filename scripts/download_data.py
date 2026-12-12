# AI Assistance Declaration
# Tool: ChatGPT (GPT-6.2)
# Date: December 11-12, 2026
# Purpose: AI-assisted code development, ticker download
# logic, CSV export and indentation debugging.
# Manual verification: Executed the script locally and
# confirmed five CSV files containing 127 records each.
# AI prompts and responses: See AI_Log.txt.

import yfinance as yf
import pandas as pd
from pathlib import Path
tickers = ["AAPL", "MSFT", "TSLA", "AMZN", "GOOG"]

output_dir = Path(__file__).resolve().parent.parent / "data" / "raw"
output_dir.mkdir(parents=True, exist_ok=True)
for ticker in tickers:
    print(f"Downloading {ticker}...")

    df = yf.download(
        ticker,
        period="6mo",
        interval="1d",
        auto_adjust=False,
        multi_level_index=False
    )
    if df.empty:
        print(f"No data found for {ticker}")
        continue

    file_path = output_dir / f"{ticker}.csv"
    df.to_csv(file_path)
    print(f"{ticker}: {len(df)} rows saved")
