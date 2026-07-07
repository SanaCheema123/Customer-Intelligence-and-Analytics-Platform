
import streamlit as st
from pathlib import Path
from pages import dashboard, customer_analytics, sales_analytics, product_analytics, geographic_analytics, insights, reports, about

st.set_page_config(
    page_title="Customer Intelligence Platform",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

css_path = Path(__file__).parent / "assets" / "style.css"
with open(css_path, "r", encoding="utf-8") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

PAGES = {
    "Dashboard": dashboard.show,
    "Customer Analytics": customer_analytics.show,
    "Sales Analytics": sales_analytics.show,
    "Product Analytics": product_analytics.show,
    "Geographic Analytics": geographic_analytics.show,
    "Business Insights": insights.show,
    "Reports": reports.show,
    "About Project": about.show,
}

with st.sidebar:
    st.markdown("""
    <div class="sidebar-brand">
        <h2>📊 CustomerIQ</h2>
        <p>Customer Intelligence and Analytics Platform</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<div class='nav-title'>Navigation</div>", unsafe_allow_html=True)
    selected = st.radio("", list(PAGES.keys()), label_visibility="collapsed")

    st.markdown("""
    <div class="sidebar-tip">
        Analyze customers, revenue, products, countries, and business insights using Pandas, NumPy, Plotly, and Streamlit.
    </div>
    """, unsafe_allow_html=True)

PAGES[selected]()
