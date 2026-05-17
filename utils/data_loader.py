from pathlib import Path
from typing import Union

import pandas as pd


def load_csv(path: Union[str, Path]) -> pd.DataFrame:
    """Load OHLCV market data from CSV.

    The CSV is expected to contain a Date column and standard OHLCV columns.
    """
    csv_path = Path(path)
    return pd.read_csv(csv_path)
