import pandas as pd


def summarize_backtest(stats: pd.Series) -> dict:
    """Return a compact dictionary of the most useful backtest metrics."""
    keys = [
        "Start",
        "End",
        "Duration",
        "Return [%]",
        "Buy & Hold Return [%]",
        "Max. Drawdown [%]",
        "# Trades",
        "Win Rate [%]",
        "Sharpe Ratio",
    ]

    return {key: stats.get(key) for key in keys}

