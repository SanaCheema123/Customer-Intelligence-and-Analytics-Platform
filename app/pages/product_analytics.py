
import streamlit as st
import plotly.express as px
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.append(str(ROOT / "src"))

from components.ui import hero
from analytics import get_data

def show():
    hero("Product Analytics", "Identify best-selling products and revenue-driving items.")
    df, customers = get_data()

    product = df.groupby("Product", as_index=False).agg(
        Revenue=("Revenue", "sum"),
        Quantity=("Quantity", "sum"),
        Orders=("InvoiceNo", "nunique")
    ).sort_values("Revenue", ascending=False)

    st.markdown("<div class='content-card'><h3>Product Performance Table</h3>", unsafe_allow_html=True)
    st.dataframe(product, use_container_width=True, hide_index=True)
    st.markdown("</div>", unsafe_allow_html=True)

    fig = px.bar(product.head(10), x="Product", y="Revenue", title="Top 10 Products by Revenue")
    fig.update_layout(height=450)
    st.plotly_chart(fig, use_container_width=True)

    fig2 = px.treemap(product, path=["Product"], values="Revenue", title="Product Revenue Treemap")
    st.plotly_chart(fig2, use_container_width=True)
