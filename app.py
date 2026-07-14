#imports

import streamlit as st
import yfinance as yf
import plotly.express as px

#page configuration

st.set_page_config(
    page_title="Real-Time Stock Dashboard", 
    page_icon="📈", 
    layout="wide"
    )
st.title("Real-Time Stock Dashboard")
st.success("Live stock data fetched Successfully!")
st.caption("Live stock market dashboard built using Python, Streamlit and Yahoo Finance.")

st.header("🎛️ Dashboard Controls")

#User input

company_options = {
    "Apple": "AAPL",
    "Microsoft": "MSFT",
    "Tesla": "TSLA",
    "Google": "GOOGL",
    "Tata Consultancy Services": "TCS.NS",
    "Reliance Industries": "RELIANCE.NS"
}
selected_company = st.selectbox(
    "Select a company",
    list(company_options.keys())
)
company = company_options[selected_company]
period_options = {
    "5 Days": "5d",
    "1 Month": "1mo",
    "3 Months": "3mo",
    "6 Months": "6mo",
    "1 Year": "1y",
    "5 Years": "5y"
}
selected_period = st.selectbox(
    "Select time period",
    list(period_options.keys()),

)
period = period_options[selected_period]

#fetch data

stock = yf.Ticker(company) 
info = stock.info
history = stock.history(period = period)
st.header("📊 Company Overview")

#metrics

metrics = [
    ("Current Price:", info.get("currentPrice", "N/A")),
    ("Day High:", info.get("dayHigh", "N/A")),
    ("Day Low:", info.get("dayLow", "N/A")),
    ("Currency:", info.get("currency", "N/A")),
]

cols = st.columns(4)
for i, (label, value) in enumerate(metrics):
    with cols[i]:
        st.metric(label, value)

extra_metrics = [
    ("Market Cap:", info.get("marketCap", "N/A")),
    ("Sector:", info.get("sector", "N/A")),
]
extra_cols = st.columns(2)
for i, (label, value) in enumerate(extra_metrics):
    with extra_cols[i]:
        st.metric(label, value)


#company details

st.header("🏢 Company Details")
st.write(f"**Company Name:** {info.get('longName', 'N/A')}")
st.write(f"**Sector:** {info.get('sector', 'N/A')}")
st.write(f"**Country:** {info.get('country', 'N/A')}")
st.write(f"**Currency:** {info.get('currency', 'N/A')}")
st.write(f"**Exchange:** {info.get('exchange', 'N/A')}")

#Graph

st.header("📈 Stock Price Trend")
st.subheader("Historical Data")
fig = px.line(
    history,
    x=history.index,
    y="Close",
    title=f"{selected_company} Closing Price"
)
fig.update_layout(
    xaxis_title="Date",
    yaxis_title="Closing Price"  
)
st.plotly_chart(fig)

