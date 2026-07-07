
import streamlit as st
import plotly.express as px
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.append(str(ROOT / "src"))

from components.ui import hero
from analytics import get_data

def show():
    hero("Sales Analytics", "Analyze sales revenue, order volume, and time-based buying patterns.")
    df, customers = get_data()

    daily = df.groupby(df["InvoiceDate"].dt.date, as_index=False)["Revenue"].sum()
    daily.columns = ["Date", "Revenue"]

    c1, c2 = st.columns(2)
    with c1:
        fig = px.line(daily, x="Date", y="Revenue", title="Daily Revenue Trend")
        fig.update_layout(height=420)
        st.plotly_chart(fig, use_container_width=True)
    with c2:
        hourly = df.groupby("Hour", as_index=False)["Revenue"].sum()
        fig = px.bar(hourly, x="Hour", y="Revenue", title="Revenue by Hour")
        fig.update_layout(height=420)
        st.plotly_chart(fig, use_container_width=True)

    weekday = df.groupby("Weekday", as_index=False)["Revenue"].sum()
    st.plotly_chart(px.bar(weekday, x="Weekday", y="Revenue", title="Revenue by Weekday"), use_container_width=True)
