import streamlit as st
import pandas as pd
import yfinance as yf

# Page configuration
st.set_page_config(page_title="Financial Market Analysis Dashboard")

# Title
st.title("Financial Market Trends Dashboard")
st.write("Data-driven analysis using live market data")

# Sidebar controls
st.sidebar.header("Select Parameters")

start_date = st.sidebar.date_input("Start Date", pd.to_datetime("2020-01-01"))
end_date = st.sidebar.date_input("End Date", pd.to_datetime("today"))

# Yahoo Finance tickers
tickers = {
    "NIFTY 50 Index": "^NSEI",
    "Banking Index": "^NSEBANK",
    "India Bond ETF (Proxy)": "INDA"
}

selected_market = st.sidebar.selectbox(
    "Select Market Indicator",
    list(tickers.keys())
)

# Download data
@st.cache_data
def load_data(ticker, start, end):
    data = yf.download(ticker, start=start, end=end)
    return data

data = load_data(tickers[selected_market], start_date, end_date)

# Check if data is empty
if data.empty:
    st.error("No data available for the selected period.")
else:
    st.subheader(f"{selected_market} – Closing Price Trend")

    # Display data
    st.dataframe(data[["Close"]].tail())

    # Plot using Streamlit native chart
    st.line_chart(data["Close"])

    # Insights
    st.subheader("Analytical Insights")
    st.write(
        "• The chart shows time-series movement of market prices\n"
        "• Trends indicate investor sentiment and macroeconomic impact\n"
        "• Sudden changes may reflect policy actions or global events"
    )

# Comparative Analysis Section
st.subheader("Comparative Market Overview")

comparison_data = pd.DataFrame()

for name, ticker in tickers.items():
    temp = yf.download(ticker, start=start_date, end=end_date)
    if not temp.empty:
        comparison_data[name] = temp["Close"]

if not comparison_data.empty:
    st.line_chart(comparison_data)
    st.write(
        "This comparison highlights relative performance across different "
        "segments of the financial market."
    )

# Footer
st.caption("Market Data Source: Yahoo Finance")
