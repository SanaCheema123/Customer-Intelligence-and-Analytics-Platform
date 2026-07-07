
import streamlit as st
import plotly.express as px
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.append(str(ROOT / "src"))

from components.ui import hero
from analytics import get_data

def show():
    hero("Customer Analytics", "Understand customer value, purchase frequency, recency, and segmentation.")
    df, customers = get_data()

    st.markdown("<div class='content-card'><h3>Customer Feature Table</h3>", unsafe_allow_html=True)
    st.dataframe(customers.head(30), use_container_width=True, hide_index=True)
    st.markdown("</div>", unsafe_allow_html=True)

    c1, c2 = st.columns(2)
    with c1:
        fig = px.histogram(customers, x="TotalRevenue", color="CustomerSegment", title="Customer Revenue Distribution")
        fig.update_layout(height=420)
        st.plotly_chart(fig, use_container_width=True)
    with c2:
        fig = px.scatter(customers, x="RecencyDays", y="TotalRevenue", color="CustomerSegment", size="TotalOrders", title="Recency vs Revenue")
        fig.update_layout(height=420)
        st.plotly_chart(fig, use_container_width=True)
