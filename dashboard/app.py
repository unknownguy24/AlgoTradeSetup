from pathlib import Path
import sys

import plotly.graph_objects as go
import streamlit as st

# Streamlit executes this file from the dashboard/ folder. Add the project root
# so imports like backtests.runner work from both VS Code and the terminal.
PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from backtests.runner import run_supertrend_ema_research
from config.settings import COMMISSION, DATA_FILE, INITIAL_CASH


st.set_page_config(page_title="Backtest Dashboard", layout="wide")


def format_percent(value) -> str:
    """Format numeric percentage values from backtesting.py stats."""
    if value is None:
        return "N/A"
    return f"{value:.2f}%"


def format_number(value) -> str:
    """Format numeric values for compact dashboard cards."""
    if value is None:
        return "N/A"
    return f"{value:,.2f}"


def format_date(value) -> str:
    """Format pandas timestamps and datetime-like values for Streamlit metrics."""
    if value is None:
        return "N/A"
    return value.strftime("%Y-%m-%d") if hasattr(value, "strftime") else str(value)


@st.cache_data(show_spinner=False)
def load_backtest_results(
    csv_path: str,
    initial_cash: float,
    commission: float,
    ema_window: int,
    supertrend_period: int,
    supertrend_multiplier: float,
):
    """Run the backtest once per unique set of dashboard inputs."""
    return run_supertrend_ema_research(
        csv_path=Path(csv_path),
        initial_cash=initial_cash,
        commission=commission,
        ema_window=ema_window,
        supertrend_period=supertrend_period,
        supertrend_multiplier=supertrend_multiplier,
    )


def metric_cards(stats) -> None:
    """Render the main performance metrics."""
    cards = [
        ("Start date", format_date(stats.get("Start"))),
        ("End date", format_date(stats.get("End"))),
        ("Total return", format_percent(stats.get("Return [%]"))),
        ("Buy & hold", format_percent(stats.get("Buy & Hold Return [%]"))),
        ("CAGR", format_percent(stats.get("CAGR [%]"))),
        ("Sharpe ratio", format_number(stats.get("Sharpe Ratio"))),
        ("Max drawdown", format_percent(stats.get("Max. Drawdown [%]"))),
        ("Win rate", format_percent(stats.get("Win Rate [%]"))),
        ("Profit factor", format_number(stats.get("Profit Factor"))),
        ("Trades", stats.get("# Trades")),
        ("Exposure", format_percent(stats.get("Exposure Time [%]"))),
    ]

    columns = st.columns(4)
    for index, (label, value) in enumerate(cards):
        columns[index % 4].metric(label, value)


def equity_curve_chart(equity_curve) -> go.Figure:
    """Build the account equity chart."""
    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=equity_curve.index,
            y=equity_curve["Equity"],
            mode="lines",
            name="Equity",
        )
    )
    fig.update_layout(title="Equity Curve", xaxis_title="Date", yaxis_title="Equity")
    return fig


def drawdown_chart(equity_curve) -> go.Figure:
    """Build the drawdown chart from the equity curve."""
    drawdown_column = "DrawdownPct" if "DrawdownPct" in equity_curve.columns else "Drawdown [%]"
    drawdown = equity_curve[drawdown_column]

    # Backtesting.py stores drawdown as a decimal in DrawdownPct.
    if drawdown_column == "DrawdownPct":
        drawdown = drawdown * 100

    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=equity_curve.index,
            y=-drawdown,
            mode="lines",
            fill="tozeroy",
            name="Drawdown",
        )
    )
    fig.update_layout(title="Drawdown Curve", xaxis_title="Date", yaxis_title="Drawdown [%]")
    return fig


def price_trade_chart(data, trades) -> go.Figure:
    """Build a close-price chart with buy and sell markers."""
    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=data.index,
            y=data["Close"],
            mode="lines",
            name="Close",
        )
    )

    if not trades.empty:
        fig.add_trace(
            go.Scatter(
                x=trades["EntryTime"],
                y=trades["EntryPrice"],
                mode="markers",
                marker={"symbol": "triangle-up", "size": 9, "color": "green"},
                name="Buy",
            )
        )
        fig.add_trace(
            go.Scatter(
                x=trades["ExitTime"],
                y=trades["ExitPrice"],
                mode="markers",
                marker={"symbol": "triangle-down", "size": 9, "color": "red"},
                name="Sell",
            )
        )

    fig.update_layout(title="Close Price With Trades", xaxis_title="Date", yaxis_title="Price")
    return fig


def main() -> None:
    st.title("Supertrend + EMA Backtest Dashboard")

    st.sidebar.header("Backtest Controls")
    csv_path = st.sidebar.text_input("CSV file path", value=str(DATA_FILE))
    initial_cash = st.sidebar.number_input("Initial capital", min_value=1_000.0, value=float(INITIAL_CASH), step=10_000.0)
    commission = st.sidebar.number_input("Commission", min_value=0.0, value=float(COMMISSION), step=0.0001, format="%.5f")
    ema_window = st.sidebar.number_input("EMA length", min_value=2, value=50, step=1)
    supertrend_period = st.sidebar.number_input("Supertrend ATR period", min_value=2, value=10, step=1)
    supertrend_multiplier = st.sidebar.number_input("Supertrend multiplier", min_value=0.1, value=3.0, step=0.1)

    if not Path(csv_path).exists():
        st.error(f"CSV file not found: {csv_path}")
        st.stop()

    with st.spinner("Running backtest..."):
        results = load_backtest_results(
            csv_path=csv_path,
            initial_cash=initial_cash,
            commission=commission,
            ema_window=int(ema_window),
            supertrend_period=int(supertrend_period),
            supertrend_multiplier=float(supertrend_multiplier),
        )

    stats = results["stats"]
    data = results["data"]
    equity_curve = results["equity_curve"]
    trades = results["trades"]

    metric_cards(stats)

    st.plotly_chart(equity_curve_chart(equity_curve), use_container_width=True)
    st.plotly_chart(drawdown_chart(equity_curve), use_container_width=True)
    st.plotly_chart(price_trade_chart(data, trades), use_container_width=True)

    st.subheader("Trade Log")
    st.dataframe(trades, use_container_width=True)


if __name__ == "__main__":
    main()
