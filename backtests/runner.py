from pathlib import Path
from typing import Dict, Union

from backtesting import Backtest

from config.settings import COMMISSION, INITIAL_CASH
from strategies.supertrend_ema import SupertrendEmaStrategy
from utils.data_loader import load_csv
from utils.preprocessing import prepare_ohlcv_data


def build_supertrend_ema_backtest(
    csv_path: Union[str, Path],
    initial_cash: float = INITIAL_CASH,
    commission: float = COMMISSION,
):
    """Create a reusable Backtest object and prepared data from a CSV file."""
    raw_data = load_csv(csv_path)
    prepared_data = prepare_ohlcv_data(raw_data)

    backtest = Backtest(
        prepared_data,
        SupertrendEmaStrategy,
        cash=initial_cash,
        commission=commission,
        exclusive_orders=True,
    )

    return backtest, prepared_data


def run_supertrend_ema_backtest(
    csv_path: Union[str, Path],
    initial_cash: float = INITIAL_CASH,
    commission: float = COMMISSION,
    ema_window: int = 50,
    supertrend_period: int = 10,
    supertrend_multiplier: float = 3.0,
    verbose: bool = True,
):
    """Load data, run the starter strategy, and return the result statistics."""
    if verbose:
        print("Loading CSV...")

    raw_data = load_csv(csv_path)

    if verbose:
        print(f"Loaded {len(raw_data):,} rows. Preprocessing OHLCV data...")

    prepared_data = prepare_ohlcv_data(raw_data)

    if verbose:
        print(f"Prepared {len(prepared_data):,} usable rows. Running backtest...")

    backtest = Backtest(
        prepared_data,
        SupertrendEmaStrategy,
        cash=initial_cash,
        commission=commission,
        exclusive_orders=True,
    )

    strategy_params: Dict[str, Union[int, float]] = {
        "ema_window": ema_window,
        "supertrend_period": supertrend_period,
        "supertrend_multiplier": supertrend_multiplier,
    }
    stats = backtest.run(**strategy_params)

    if verbose:
        print("Backtest complete.")

    return stats


def run_supertrend_ema_research(
    csv_path: Union[str, Path],
    initial_cash: float = INITIAL_CASH,
    commission: float = COMMISSION,
    ema_window: int = 50,
    supertrend_period: int = 10,
    supertrend_multiplier: float = 3.0,
):
    """Return stats, prepared data, equity curve, and trade log for dashboards."""
    backtest, prepared_data = build_supertrend_ema_backtest(csv_path, initial_cash, commission)
    stats = backtest.run(
        ema_window=ema_window,
        supertrend_period=supertrend_period,
        supertrend_multiplier=supertrend_multiplier,
    )

    return {
        "stats": stats,
        "data": prepared_data,
        "equity_curve": stats["_equity_curve"],
        "trades": stats["_trades"],
    }
    print("Backtest complete.")
    return stats
