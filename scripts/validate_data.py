# AI Assistance Declaration
# Tool: ChatGPT (GPT-6.2)
# Date: December 11-12, 2026
# Purpose: AI-assisted validation code development,
# debugging, OHLC checks and trading calendar checks.
# Manual verification: Executed the script locally
# and reviewed the terminal validation results.
# AI prompts and responses: See AI_Log.txt.

import pandas as pd
import pandas_market_calendars as mcal
from pathlib import Path

tickers = ["AAPL", "MSFT", "TSLA", "AMZN", "GOOG"]

data_dir = Path(__file__).resolve().parent.parent / "data" / "raw"

for ticker in tickers:
    file_path = data_dir / f"{ticker}.csv"
    df = pd.read_csv(file_path)

    print(f"\nValidation Report: {ticker}")
    print(f"Total rows: {len(df)}")
    print(f"Total columns: {len(df.columns)}")
    print(f"Missing values: {df.isnull().sum().sum()}")
    print(f"Duplicate rows: {df.duplicated().sum()}")
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

    print(f"Start date: {df['Date'].min()}")
    print(f"End date: {df['Date'].max()}")
    print(f"Invalid dates: {df['Date'].isna().sum()}")
    print(f"Duplicate dates: {df['Date'].duplicated().sum()}")
    print(f"Dates sorted: {df['Date'].is_monotonic_increasing}")

    price_cols = ["Open", "High", "Low", "Close", "Adj Close"]

    print(f"Non-positive prices: {(df[price_cols] <= 0).sum().sum()}")
    print(f"Negative volume: {(df['Volume'] < 0).sum()}")

    invalid_ohlc = (
        (df["High"] < df["Low"]) |
        (df["High"] < df["Open"]) |
        (df["High"] < df["Close"]) |
        (df["Low"] > df["Open"]) |
        (df["Low"] > df["Close"])
    )

    print(f"Invalid OHLC records: {invalid_ohlc.sum()}")
    print("-" * 45)
    calendar = mcal.get_calendar("NASDAQ")

    schedule = calendar.schedule(
        start_date="2026-06-12",
        end_date="2026-12-11"
    )

    expected_dates = schedule.index
    actual_dates = pd.DatetimeIndex(df["Date"])

    missing_dates = expected_dates.difference(actual_dates)

    print(f"Expected trading days: {len(expected_dates)}")
    print(f"Missing trading days: {len(missing_dates)}")
    print(f"Missing dates: {missing_dates.tolist()}")

    numeric_cols = ["Open", "High", "Low", "Close", "Adj Close", "Volume"]

    print(f"Numeric data types valid: {all(pd.api.types.is_numeric_dtype(df[col]) for col in numeric_cols)}")

    print("-" * 45)
