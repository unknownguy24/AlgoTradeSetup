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

Activate the virtual environment:

```bash
source .venv/bin/activate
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
