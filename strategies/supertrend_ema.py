from backtesting import Strategy

from indicators.trend import ema, supertrend


class SupertrendEmaStrategy(Strategy):
    """Long-only Supertrend + EMA strategy for research.

    Entry:
    - Supertrend is bullish
    - Close is above the EMA filter

    Exit:
    - Supertrend turns bearish, or
    - Close falls below the EMA filter
    """

    ema_window = 50
    supertrend_period = 10
    supertrend_multiplier = 3.0

    def init(self) -> None:
        close = self.data.Close.s
        high = self.data.High.s
        low = self.data.Low.s

        self.ema_filter = self.I(ema, close, self.ema_window)

        st = supertrend(high, low, close, self.supertrend_period, self.supertrend_multiplier)
        self.supertrend_direction = self.I(lambda: st["direction"])

    def next(self) -> None:
        bullish_trend = self.supertrend_direction[-1] == 1
        price_above_ema = self.data.Close[-1] > self.ema_filter[-1]

        bearish_trend = self.supertrend_direction[-1] == -1
        price_below_ema = self.data.Close[-1] < self.ema_filter[-1]

        if not self.position and bullish_trend and price_above_ema:
            self.buy()

        if self.position and (bearish_trend or price_below_ema):
            self.position.close()
