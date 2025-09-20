import streamlit as st
import pandas as pd

st.set_page_config(page_title="Tourism Forecaster", layout="wide")
st.title("Tourism Demand Forecaster")

@st.cache_data
def load_data():
    hist = pd.read_csv("data/history_clean.csv")
    fcst = pd.read_csv("data/forecasts_next_8_quarters.csv")
    # Normalize quarter strings (sorted)
    hist["quarter"] = pd.PeriodIndex(hist["quarter"], freq="Q").astype(str)
    fcst["quarter"] = pd.PeriodIndex(fcst["quarter"], freq="Q").astype(str)
    return hist, fcst

hist, fcst = load_data()
countries = sorted(hist["geo"].unique().tolist())
country = st.selectbox("Country code", countries, index=0)

h = hist[hist["geo"]==country].sort_values("quarter")
f = fcst[fcst["geo"]==country].sort_values("quarter")

col1, col2 = st.columns(2)
with col1:
    st.subheader("History (last 12 rows)")
    st.dataframe(h.tail(12), use_container_width=True)
with col2:
    st.subheader("Forecast (next 8 quarters)")
    st.dataframe(f, use_container_width=True)

st.subheader("History + Forecast Chart")
plot_df = pd.concat([
    h[["quarter","value"]].rename(columns={"value":"Trips"}).assign(type="History"),
    f[["quarter","yhat"]].rename(columns={"yhat":"Trips"}).assign(type="Forecast")
], ignore_index=True)

# Simple chart without extra libs
chart_df = plot_df.pivot_table(index="quarter", columns="type", values="Trips", aggfunc="first")
st.line_chart(chart_df)

st.caption("Slice used: dest=TOTAL, tinfo=TOTAL, purpose=TOTAL, duration=N_GE1")
