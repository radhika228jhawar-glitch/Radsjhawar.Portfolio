import streamlit as st
import pandas as pd
import os
from datetime import datetime

st.set_page_config(page_title="Quant Portfolio", layout="wide")
st.title("Quantitative Portfolio Tracker")

# ==================== PORTFOLIO ====================
if os.path.exists("portfolio.csv"):
    portfolio = pd.read_csv("portfolio.csv")
    st.subheader("Current Holdings")
    st.dataframe(portfolio, use_container_width=True)
    
    # Sector breakdown
    if 'Sector' in portfolio.columns:
        st.subheader("Sector Allocation")
        sector_counts = portfolio['Sector'].value_counts()
        st.bar_chart(sector_counts)
else:
    st.warning("No portfolio.csv found. Run the main script first.")
    st.stop()

# ==================== DAILY TRACKER ====================
st.subheader("Performance Tracker")

if os.path.exists("daily_tracker.csv"):
    tracker = pd.read_csv("daily_tracker.csv")
    tracker['Date'] = pd.to_datetime(tracker['Date'])
    tracker = tracker.sort_values('Date').reset_index(drop=True)
    
    # Show latest day
    if not tracker.empty:
        latest = tracker.iloc[-1]
        col1, col2, col3 = st.columns(3)
        col1.metric("Latest Portfolio Return", f"{latest['Portfolio_Return']:.2%}")
        col2.metric("Latest S&P 500 Return", f"{latest['SPY_Return']:.2%}")
        col3.metric("Outperformance", f"{latest['Outperformance']:.2%}")
    
    # Cumulative chart
    tracker['Port_Cum'] = (1 + tracker['Portfolio_Return']).cumprod() - 1
    tracker['SPY_Cum'] = (1 + tracker['SPY_Return']).cumprod() - 1
    
    st.subheader("Cumulative Performance")
    chart_data = tracker.set_index('Date')[['Port_Cum', 'SPY_Cum']]
    st.line_chart(chart_data)
    
    # Full table
    st.subheader("Daily Log")
    st.dataframe(tracker[['Date', 'Portfolio_Return', 'SPY_Return', 'Outperformance']], use_container_width=True)
else:
    st.info("No daily_tracker.csv found yet. Run the main script to start logging.")

# ==================== REFRESH NOTE ====================
st.caption(f"Last refreshed: {datetime.now().strftime('%Y-%m-%d %H:%M')}")