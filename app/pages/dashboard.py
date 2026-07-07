
import streamlit as st
import plotly.express as px
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.append(str(ROOT / "src"))

from components.ui import hero, metric_card
from analytics import get_data, kpis

def show():
    hero("Customer Intelligence Dashboard", "Interactive customer analytics platform for revenue, behavior, product, and geographic insights.")
    df, customers = get_data()
    stats = kpis(df)

    c1, c2, c3, c4, c5 = st.columns(5)
    with c1: metric_card("Total Revenue", f"${stats['total_revenue']:,.0f}", "💰")
    with c2: metric_card("Customers", stats["total_customers"], "👥")
    with c3: metric_card("Orders", stats["total_orders"], "🧾")
    with c4: metric_card("Avg Order Value", f"${stats['avg_order_value']:,.0f}", "🛒")
    with c5: metric_card("Products", stats["total_products"], "📦")

    left, right = st.columns([1.2, 1])
    with left:
        st.markdown("<div class='content-card'><h3>Monthly Revenue Trend</h3>", unsafe_allow_html=True)
        monthly = df.groupby(["Year", "Month", "MonthName"], as_index=False)["Revenue"].sum().sort_values(["Year", "Month"])
        fig = px.line(monthly, x="MonthName", y="Revenue", markers=True)
        fig.update_layout(height=420, margin=dict(l=20, r=20, t=20, b=20))
        st.plotly_chart(fig, use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)

    with right:
        st.markdown("<div class='content-card'><h3>Customer Segments</h3>", unsafe_allow_html=True)
        fig = px.pie(customers, names="CustomerSegment", hole=0.45)
        fig.update_layout(height=420)
        st.plotly_chart(fig, use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("""
    <div class="info-strip">
        <h4>Week 1 Project Workflow</h4>
        <p>Data Collection → Cleaning → Exploratory Analysis → Feature Engineering → Insight Generation → Streamlit Deployment.</p>
    </div>
    """, unsafe_allow_html=True)
