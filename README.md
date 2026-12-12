# Financial Data Analytics Capstone Project

**Student:** Tayyaba Rasool  
**Course:** Data Analytics with Capstone Project  
**Project 1:** Environment, APIs, Git, and Data Sourcing

## AI Assistance Declaration

I used ChatGPT (GPT-6.2) on December 10–11, 2026, for environment troubleshooting, API code assistance, project organization, Git configuration, and documentation assistance.

Prompts used: See AI_Log.txt for the interaction record.

Verification: I manually installed the software, executed the Python scripts, tested API connectivity, verified CSV generation, and checked the Git repository configuration.

## Project Overview

This project establishes a development environment and financial data collection pipeline for stock market analysis using Python, financial APIs, and GitHub.

## Project Objectives

- Configure a Python development environment.
- Establish connectivity with financial data providers.
- Retrieve historical stock market data.
- Organize project files using Git and GitHub.
- Compare financial data providers.
- Perform data quality and integrity checks.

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

## Data Sources

Alpha Vantage is used for initial API connectivity and historical stock data retrieval. Yahoo Finance is used as an alternative financial data source.

## Project Structure

- data/raw/ — Locally stored financial datasets.
- scripts/ — Python scripts for API connectivity, data collection and validation.
- notebooks/ — Jupyter notebooks for environment testing and analysis.
- outputs/ — Generated analysis results.
- docs/ — Project documentation and reports.
- README.md — Project overview and instructions.
- .gitignore — Excludes sensitive information and unnecessary files.

## Current Results

- Successfully configured and verified the development environment.
- Retrieved 100 daily AAPL trading records using Alpha Vantage.
- Generated aapl_sample.csv.
- Successfully retrieved 127 AAPL trading records using Yahoo Finance.
- Initialized a local Git repository and configured the GitHub remote.

## Security and Data Management

API keys are entered securely at runtime and are not stored in Python scripts. Financial CSV files are retained locally pending confirmation of redistribution permissions.

## AI-Assisted Project Improvements

AI assistance recommended separating scripts, notebooks, raw datasets, documentation and outputs into dedicated folders. It also recommended excluding credentials, temporary files and local configuration files through .gitignore.

These recommendations were implemented and checked using Git status.

## Project Status

Environment setup and API connectivity are complete. Financial data source comparison, multi-ticker data collection, data validation and final documentation are in progress.