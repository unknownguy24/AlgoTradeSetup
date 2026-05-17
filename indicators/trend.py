import pandas as pd
from ta.trend import EMAIndicator


def ema(close: pd.Series, window: int) -> pd.Series:
    """Calculate an Exponential Moving Average."""
    return EMAIndicator(close=close, window=window).ema_indicator()


def supertrend(
    high: pd.Series,
    low: pd.Series,
    close: pd.Series,
    period: int = 10,
    multiplier: float = 3.0,
) -> pd.DataFrame:
    """Calculate Supertrend values and trend direction.

    Returns a DataFrame with:
    - supertrend: the active Supertrend line
    - direction: 1 for bullish trend, -1 for bearish trend
    """
    price = pd.DataFrame({"high": high, "low": low, "close": close})
    previous_close = price["close"].shift(1)

    high_low = price["high"] - price["low"]
    high_close = (price["high"] - previous_close).abs()
    low_close = (price["low"] - previous_close).abs()
    true_range = pd.concat([high_low, high_close, low_close], axis=1).max(axis=1)
    atr = true_range.ewm(alpha=1 / period, adjust=False).mean()

    hl2 = (price["high"] + price["low"]) / 2
    upper_band = hl2 + multiplier * atr
    lower_band = hl2 - multiplier * atr

    close_values = price["close"].to_numpy()
    upper_values = upper_band.to_numpy()
    lower_values = lower_band.to_numpy()

    final_upper = upper_values.copy()
    final_lower = lower_values.copy()
    direction = [1] * len(price)
    supertrend_line = [float("nan")] * len(price)

    for i in range(1, len(price)):
        if upper_values[i] < final_upper[i - 1] or close_values[i - 1] > final_upper[i - 1]:
            final_upper[i] = upper_values[i]
        else:
            final_upper[i] = final_upper[i - 1]

        if lower_values[i] > final_lower[i - 1] or close_values[i - 1] < final_lower[i - 1]:
            final_lower[i] = lower_values[i]
        else:
            final_lower[i] = final_lower[i - 1]

        if direction[i - 1] == -1 and close_values[i] > final_upper[i - 1]:
            direction[i] = 1
        elif direction[i - 1] == 1 and close_values[i] < final_lower[i - 1]:
            direction[i] = -1
        else:
            direction[i] = direction[i - 1]

        supertrend_line[i] = final_lower[i] if direction[i] == 1 else final_upper[i]

    return pd.DataFrame(
        {"supertrend": supertrend_line, "direction": direction},
        index=price.index,
    )
