
import streamlit as st
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.append(str(ROOT / "src"))

from components.ui import hero
from analytics import get_data, business_insights

def show():
    hero("Business Insights", "Automatically generated business insights from cleaned customer transaction data.")
    df, customers = get_data()
    insights = business_insights(df, customers)

    st.markdown("<div class='content-card'><h3>Generated Insights</h3>", unsafe_allow_html=True)
    for i, insight in enumerate(insights, 1):
        st.success(f"{i}. {insight}")
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("### Top 10 Customers")
    st.dataframe(customers.sort_values("TotalRevenue", ascending=False).head(10), use_container_width=True, hide_index=True)
