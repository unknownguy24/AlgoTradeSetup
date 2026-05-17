from pathlib import Path

from backtests.runner import run_supertrend_ema_backtest
from config.settings import DATA_FILE


def main() -> None:
    """Run the first research backtest from the configured CSV file."""
    data_path = Path(DATA_FILE)

    if not data_path.exists():
        print(f"CSV file not found: {data_path}")
        print("Move your Reliance CSV to this exact location and run again:")
        print(data_path.resolve())
        return

    stats = run_supertrend_ema_backtest(data_path)
    print(stats)


if __name__ == "__main__":
    main()

