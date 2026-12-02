import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Sales demo", layout="wide")

st.title("Monthly sales by region, updated from Git")
st.caption("Invented data, for demonstration only.")

rng = np.random.default_rng(7)
months = pd.date_range("2026-01-01", periods=12, freq="MS")
regions = ["North", "South", "East", "West"]
rows = [
    {"month": m, "region": r, "sales": int(rng.integers(8_000, 20_000))}
    for m in months
    for r in regions
]
df = pd.DataFrame(rows)

region = st.multiselect("Regions", regions, default=regions)
shown = df[df["region"].isin(region)]

st.bar_chart(shown, x="month", y="sales", color="region")
st.metric("Total sales", f"${shown['sales'].sum():,}")
st.dataframe(shown.pivot(index="month", columns="region", values="sales"))