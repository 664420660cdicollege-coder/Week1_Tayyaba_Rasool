# AI Assistance Declaration
# AI Tool: ChatGPT (GPT-6.2)
# Date: December 11, 2026
# Purpose: Yahoo Finance alternative data source testing.
# AI provided code examples and parameter explanations.
# I manually executed the script and verified the
# successful retrieval of 127 trading records.
# Prompts: Refer to AI_Log.txt.

import yfinance as yf
import pandas as pd
df = yf.download("AAPL", period="6mo", interval="1d", auto_adjust=False)

print(df.head())
print("Dataset shape:", df.shape)
