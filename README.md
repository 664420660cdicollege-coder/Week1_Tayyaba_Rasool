# Financial Data Analytics Capstone Project

**Student:** Tayyaba Rasool
**Course:** Data Analytics with Capstone Project
**Week 1:** Environment, APIs, Git, and Data Sourcing

## AI Assistance Declaration

ChatGPT (GPT-6.2) was used on December 10–12, 2026, for environment setup, Python code generation, troubleshooting, API integration, Git configuration, data validation and documentation drafting.

Prompts and responses: See AI_Log.txt for the interaction record.

Manual Verification: Software was installed locally, Python scripts and notebooks were executed, CSV files were inspected, validation results were reviewed and GitHub connectivity was confirmed.

## Project Overview

This project establishes a Python development environment and financial data collection pipeline for historical stock market analysis using financial APIs, data validation techniques and GitHub.

## Project Objectives

- Configure and verify the Python environment.
- Establish financial API connectivity.
- Compare financial data providers.
- Retrieve historical data for five stock tickers.
- Perform data quality and integrity checks.
- Maintain project files using Git and GitHub.

## Tools and Technologies

- Python 3.10.11
- JupyterLab 4.6.7
- Visual Studio Code 1.150.0
- Git 2.56.1
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- Requests
- yfinance
- pandas_market_calendars 5.7.1

## Installation

Install the required Python libraries:

    python -m pip install pandas numpy matplotlib scikit-learn requests yfinance jupyterlab pandas_market_calendars

## Data Sources

Yahoo Finance is the primary source for historical stock market data. Alpha Vantage serves as a secondary source and fallback.

Four financial data providers were compared:

- Alpha Vantage
- Yahoo Finance
- Nasdaq Data Link
- FRED

The comparison is documented in docs/SSD.pdf.

## Project Structure

    Week1_Tayyaba_Rasool/
    |-- data/
    |   |-- raw/
    |       |-- aapl_sample.csv
    |       |-- AAPL.csv
    |       |-- MSFT.csv
    |       |-- TSLA.csv
    |       |-- AMZN.csv
    |       |-- GOOG.csv
    |-- scripts/
    |   |-- api_test.py
    |   |-- yahoo_test.py
    |   |-- download_data.py
    |   |-- validate_data.py
    |-- notebooks/
    |   |-- environment_test.ipynb
    |-- docs/
    |   |-- SSD.pdf
    |   |-- Data_Validation_Report.pdf
    |-- outputs/
    |-- .gitignore
    |-- AI_Log.txt
    |-- README.md

## Execution Instructions

Run the following commands from the project directory.

Alpha Vantage API test:

    python scripts/api_test.py

Yahoo Finance fallback test:

    python scripts/yahoo_test.py

Download five stock datasets:

    python scripts/download_data.py

Validate downloaded datasets:

    python scripts/validate_data.py

Launch JupyterLab:

    jupyter lab

## Data Collection Results

Historical period: June 12 to December 11, 2026.

| Ticker | Company | Records |
|---|---|---:|
| AAPL | Apple | 127 |
| MSFT | Microsoft | 127 |
| TSLA | Tesla | 127 |
| AMZN | Amazon | 127 |
| GOOG | Alphabet | 127 |
| Total | Five companies | 635 |

Each dataset contains seven columns:
Date, Open, High, Low, Close, Adjusted Close and Volume.

## Data Validation

All five datasets contained zero missing values and zero duplicate rows.

Additional validation checks included:

- Invalid and duplicate dates
- Chronological order
- Non-positive stock prices
- Negative trading volumes
- OHLC price consistency
- Numerical data types
- Missing NASDAQ trading sessions

The documented results are available in
docs/Data_Validation_Report.pdf.

## Security and Data Management

API credentials are entered securely at runtime and are not stored in Python scripts.

The .gitignore file excludes credentials, local configuration files, temporary files and raw CSV datasets.

Financial datasets are retained locally pending confirmation of redistribution permissions.

## AI-Assisted Project Improvements

AI assistance supported project organization, API integration, Python code development, debugging, documentation and data validation.

The recommendations were implemented and tested locally. AI assistance and manual verification are documented in AI_Log.txt.

## GitHub Repository

https://github.com/664420660cdicollege-coder/Week1_Tayyaba_Rasool

## Project Status

- Environment setup: Complete
- API connectivity: Complete
- GitHub repository setup: Complete
- Data source comparison: Prepared
- Five-ticker data collection: Complete
- Data validation: Executed
- Sourcing strategy report: Prepared
- Data validation report: Prepared
- Final AI prompt documentation: In progress
- Provider licensing verification: Pending
- Final submission packaging: Complete
