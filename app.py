import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import requests
from datetime import datetime

st.title("Stock Tracker")

# categorized list
ASSETS = {
    "Stocks": {"AAPL": "Apple", "TSLA": "Tesla", "GOOGL": "Google"},
    "Commodities": {"GC=F": "Gold", "CL=F": "Crude Oil", "SI=F": "Silver"},
    "Currency Pairs": {"EURUSD=X": "EUR/USD", "GBPUSD=X": "GBP/USD", "USDJPY=X": "USD/JPY"}
}

left, right = st.columns([1, 3])

with left:
    st.subheader("Assets")
    options = []
    labels  = []
    for category, items in ASSETS.items():
        st.caption(category)
        for symbol, name in items.items():
            options.append(symbol)
            labels.append(name)
    selected = st.radio("", options, format_func=lambda x: labels[options.index(x)])

period = right.selectbox("Time Period", ["1mo", "3mo", "6mo", "1y"])

# fetch data
def get_data(symbol, period):
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{symbol}"
    params = {"range": period, "interval": "1d"}
    headers = {"User-Agent": "Mozilla/5.0"}
    try:
        res = requests.get(url, params=params, headers=headers, timeout=10)
        result = res.json()["chart"]["result"][0]
        dates = [datetime.fromtimestamp(t) for t in result["timestamp"]]
        quote = result["indicators"]["quote"][0]
        df = pd.DataFrame({
            "Date": dates,
            "Open": quote["open"],
            "High": quote["high"],
            "Low": quote["low"],
            "Close": quote["close"]
        }).dropna()
        meta = result["meta"]
        return df, meta
    except:
        return None, None

df, meta = get_data(selected, period)

with right:
    name = labels[options.index(selected)]
    st.subheader(name)

    if df is None or df.empty:
        st.error("Could not load data.")
    else:
        price  = meta.get("regularMarketPrice", df["Close"].iloc[-1])
        prev   = meta.get("chartPreviousClose", df["Close"].iloc[0])
        change = price - prev
        pct    = (change / prev) * 100

        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Price",  f"${price:.2f}")
        col2.metric("Change", f"${change:.2f}", f"{pct:.2f}%")
        col3.metric("High",   f"${df['High'].max():.2f}")
        col4.metric("Low",    f"${df['Low'].min():.2f}")

        st.subheader("Price Chart")
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=df["Date"], y=df["Close"], name="Close"))
        fig.update_layout(height=350, margin=dict(l=10, r=10, t=10, b=10))
        st.plotly_chart(fig, use_container_width=True)

        df["MA20"] = df["Close"].rolling(20).mean()
        st.subheader("Moving Average (20 days)")
        fig2 = go.Figure()
        fig2.add_trace(go.Scatter(x=df["Date"], y=df["Close"], name="Close", line=dict(color="blue")))
        fig2.add_trace(go.Scatter(x=df["Date"], y=df["MA20"],  name="MA20",  line=dict(color="orange", dash="dash")))
        fig2.update_layout(height=300, margin=dict(l=10, r=10, t=10, b=10))
        st.plotly_chart(fig2, use_container_width=True)

        st.subheader("Recent Data")
        st.dataframe(df.tail(10).reset_index(drop=True))
