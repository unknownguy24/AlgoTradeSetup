from pathlib import Path


# PROJECT_ROOT points to the main project folder, no matter where Python is run from.
PROJECT_ROOT = Path(__file__).resolve().parents[1]

# Keep raw CSV data under data/. This file is ignored by git to avoid committing market data.
DATA_FILE = PROJECT_ROOT / "data" / "reliance_1min_2022_2024.csv"

# Backtesting.py uses cash as the starting account balance.
INITIAL_CASH = 100_000
COMMISSION = 0.0003

