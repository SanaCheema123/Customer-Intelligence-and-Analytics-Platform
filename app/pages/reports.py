
import streamlit as st
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.append(str(ROOT / "src"))

from components.ui import hero
from analytics import get_data, kpis, business_insights
from report_generator import generate_pdf_report

def show():
    hero("Reports", "Export cleaned data, customer features, business insights, and PDF report.")
    df, customers = get_data()
    stats = kpis(df)
    insights = business_insights(df, customers)

    st.download_button("Download Cleaned Transactions CSV", df.to_csv(index=False), "cleaned_customer_data.csv", "text/csv")
    st.download_button("Download Customer Features CSV", customers.to_csv(index=False), "customer_features.csv", "text/csv")

    if st.button("Generate PDF Report"):
        pdf_path = generate_pdf_report("customer_intelligence_report.pdf", stats, insights)
        st.success("PDF report generated.")
        st.download_button("Download PDF Report", pdf_path.read_bytes(), "customer_intelligence_report.pdf", "application/pdf")
