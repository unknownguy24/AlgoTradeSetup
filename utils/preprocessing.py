import pandas as pd

from utils.validation import validate_no_empty_data, validate_ohlcv_columns


def prepare_ohlcv_data(df: pd.DataFrame) -> pd.DataFrame:
    """Clean raw CSV data into the format required by backtesting.py."""
    validate_no_empty_data(df)
    validate_ohlcv_columns(df)

    cleaned = df.copy()

    # Convert Date into a real datetime index so the backtest understands time order.
    cleaned["Date"] = pd.to_datetime(cleaned["Date"])
    cleaned = cleaned.sort_values("Date").set_index("Date")

    # Backtesting.py expects these exact capitalized OHLCV column names.
    cleaned = cleaned[["Open", "High", "Low", "Close", "Volume"]]

    # Convert price/volume columns to numbers and remove rows that cannot be used.
    for column in cleaned.columns:
        cleaned[column] = pd.to_numeric(cleaned[column], errors="coerce")

    cleaned = cleaned.dropna()

    if cleaned.empty:
        raise ValueError("No usable rows remain after preprocessing.")

    return cleaned

