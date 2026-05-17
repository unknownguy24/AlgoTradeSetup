# Algo Trading Research

A Python research and backtesting project for Indian market strategies.

## Phase 1 Scope

- Research and backtesting only
- No live trading
- No Zerodha execution code
- Starts with Reliance 1-minute data from 2022-2024

## Project Structure

```text
data/         CSV market data files
strategies/   Trading strategy definitions
indicators/   Technical indicator calculations
backtests/    Backtest runner and performance reporting
utils/        Data loading, validation, and preprocessing helpers
config/       Project configuration
logs/         Runtime logs
notebooks/    Jupyter notebooks for research
reports/      Backtest output reports and charts
```

## Setup

Create the virtual environment if it does not already exist:

```bash
python3 -m venv .venv
```

Activate the virtual environment:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the starter backtest after adding the CSV:

```bash
python main.py
```

Run the Streamlit dashboard:

```bash
streamlit run dashboard/app.py
```

The dashboard uses the same backtest pipeline as `main.py` and lets you adjust:

- CSV file path
- Initial capital
- Commission
- EMA length
- Supertrend ATR period
- Supertrend multiplier

## Data File

Place your Reliance 1-minute CSV here:

```text
data/reliance_1min_2022_2024.csv
```

Expected columns:

```text
Date, Open, High, Low, Close, Adj Close, Volume
```

Market data files are intentionally ignored by git. Keep large/private CSV files inside `data/`, but do not commit them to GitHub.

## Current Strategy

The starter strategy is a long-only Supertrend + EMA filter:

- Enter when Supertrend is bullish and price is above the EMA.
- Exit when Supertrend turns bearish or price closes below the EMA.

This is research code for learning and experimentation. It is not financial advice and is not production trading infrastructure.

## Dashboard Features

The Streamlit dashboard shows:

- Summary cards for return, CAGR, Sharpe ratio, drawdown, win rate, profit factor, trades, and exposure.
- Equity curve.
- Drawdown curve.
- Close price chart with buy/sell markers.
- Trade log table.

## GitHub Notes

This repository should contain source code, documentation, and lightweight folder placeholders only.

Do not push:

- `.venv/`
- CSV market data
- generated logs
- generated reports
- `.env` files or secrets

The `.gitignore` file is set up for this workflow.
