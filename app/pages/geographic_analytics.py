
import streamlit as st
import plotly.express as px
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.append(str(ROOT / "src"))

from components.ui import hero
from analytics import get_data

def show():
    hero("Geographic Analytics", "Analyze revenue and customers by country.")
    df, customers = get_data()

    country = df.groupby("Country", as_index=False).agg(
        Revenue=("Revenue", "sum"),
        Customers=("CustomerID", "nunique"),
        Orders=("InvoiceNo", "nunique")
    ).sort_values("Revenue", ascending=False)

    st.dataframe(country, use_container_width=True, hide_index=True)

    c1, c2 = st.columns(2)
    with c1:
        fig = px.bar(country, x="Country", y="Revenue", title="Revenue by Country")
        fig.update_layout(height=420)
        st.plotly_chart(fig, use_container_width=True)
    with c2:
        fig = px.pie(country, names="Country", values="Customers", title="Customer Share by Country")
        fig.update_layout(height=420)
        st.plotly_chart(fig, use_container_width=True)
