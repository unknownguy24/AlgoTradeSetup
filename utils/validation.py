import pandas as pd


REQUIRED_COLUMNS = ["Date", "Open", "High", "Low", "Close", "Adj Close", "Volume"]


def validate_ohlcv_columns(df: pd.DataFrame) -> None:
    """Raise a clear error if the CSV is missing required columns."""
    missing = [column for column in REQUIRED_COLUMNS if column not in df.columns]

    if missing:
        raise ValueError(f"CSV is missing required columns: {missing}")


def validate_no_empty_data(df: pd.DataFrame) -> None:
    """Make sure the CSV actually contains rows."""
    if df.empty:
        raise ValueError("CSV loaded successfully but contains no rows.")

